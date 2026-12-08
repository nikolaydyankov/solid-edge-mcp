"""Solid Edge MCP server (stdio).

Tools are grouped into tool sets. The core set is always loaded; SE_MCP_TOOLSETS (comma-separated: part, assembly,
drawing, all; default all) picks the others, so a client that loads every tool up front pays only for what it uses.
"""
from __future__ import annotations

import json
import logging
import os
from typing import Annotated, Any, Literal

from mcp.server.mcpserver import Image, MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp_types import TextContent, ToolAnnotations
from pydantic import Field

from solid_edge_mcp import __version__, api_docs, asm_ops, doc_ops, draft_ops, edit_ops, feature_ops
from solid_edge_mcp import inspect_ops as ops
from solid_edge_mcp import model_ops, phys_ops, shape_ops, sync_ops
from solid_edge_mcp.com_worker import error_text, get_worker

log = logging.getLogger("solid_edge_mcp")

TOOLSETS = ("part", "assembly", "drawing")


def enabled_toolsets(raw: str | None = None) -> set[str]:
    """Tool sets named in SE_MCP_TOOLSETS (default: all). Unknown names are ignored with a warning."""
    raw = os.environ.get("SE_MCP_TOOLSETS", "all") if raw is None else raw
    names = {n.strip().lower() for n in raw.split(",") if n.strip()}
    if not names or "all" in names:
        return set(TOOLSETS)
    unknown = names - set(TOOLSETS) - {"core"}
    if unknown:
        log.warning("SE_MCP_TOOLSETS: unknown tool set(s) %s (known: %s)", ", ".join(sorted(unknown)),
                    ", ".join(TOOLSETS))
    return names & set(TOOLSETS)


ENABLED = enabled_toolsets()

INSTRUCTIONS = """\
Drives Siemens Solid Edge (2026) on this Windows machine through its COM API, attached to the user's running session.

Conventions:
- Read tools report SI "database units" (meters, radians, kg) plus values in the document's display units.
  Modelling tools take lengths in `units` (default "mm") and angles in degrees. Collections are 1-based.
- `document` accepts a document name ("Part2", "bracket.par"), a full path or a 1-based index; omit it for the
  active document.
- Many tools take an `action` (list / add / set / delete, ...); each argument's description says which actions
  use it.
- se_help(topic) explains the workflows in detail: modelling, assembly, drawing, scripting, toolsets.
- Look up the COM API with se_api before exploring objects with se_inspect or writing se_run_python code.

Parts: se_extrude / se_revolve sketch closed shapes on a base plane or a body face ("face:+z", "face:<id>" from
se_list_faces) and build the feature in one atomic step; failures are rolled back and explained. Then se_hole,
se_pattern, se_mirror, se_edges (round, chamfer), se_face_feature (shell, draft), se_sketch_feature (loft, sweep,
rib, helix). se_features edits existing features of any part (info, edit, edit_sketch, rename, reorder, rollback,
mode). Sketched shapes get driving dimensions that se_variables can change later. Synchronous parts (se_document
new with mode "synchronous", or se_features action "mode") use the same feature tools; se_sync_edit changes their
3D dimensions and moves, rotates or deletes faces. Check results with se_screenshot and the returned volume /
bounding box.
Assemblies: se_occurrences places and moves parts, se_list_faces gives face ids, se_relations constrains them
(occurrence1 is the reference, occurrence2 moves; parts in subassemblies by path "sub.asm:1/plate.par:1").
Drafts: se_create_drawing, then se_drawing_view, se_list_view_geometry + se_dimension, se_parts_list,
se_hole_table. Sheet positions are paper mm from the sheet's lower-left corner.

Safety: the user's own open documents may hold unsaved work. Create new documents for experiments
(se_document action "new"), and only modify, save or close the user's documents when they ask for it.
"""

HELP = {
    "modelling": """\
Part modelling (ordered features):
- Sketches are drawn in a plane's 2D (u, v) coordinates: top/xy -> (X, Y), front/xz -> (X, Z), right/yz -> (Y, Z).
  Plane normals ("normal" direction): top +Z, front -Y, right +X. `offset` sketches on a parallel plane at that
  distance along the normal.
- To build on the existing body, sketch on a planar face: plane "face:+z" (the outermost face pointing +Z; also -z,
  +x, -x, +y, -y) or "face:<id>" from se_list_faces. On a face parallel to a base plane the coordinates stay model
  coordinates (top/bottom [x, y], front/back [x, z], left/right [y, z]); the face normal points out of the body; the
  sketch is attached to the face and follows later model changes.
- Each feature tool sketches and builds its feature in one step; a failed feature is deleted again and explained.
- Rectangles, circles and slots get driving dimensions (returned as sketch_dimensions). Give a shape a "name" for
  readable variables (plate_width, plate_x, ...) and resize it later with se_variables action "set".
- se_hole, se_pattern and se_mirror reference features by name (se_features lists them).
- se_face_feature: shell (thickness, open faces) and draft (faces, angle, neutral plane). se_sketch_feature: loft
  through sections, sweep a section along a path, rib along an open path.
- se_sketch_feature kind "helix": a coil or thread from one closed section and an axis line on a plane through
  the axis (pitch, turns, height: give two); operation "cut" cuts a thread groove. Loft "guides" are open paths
  from section to section that steer the blend; a sweep takes several sections along its path.
- se_extrude thin_wall: a tube-like wall of that thickness inside the sketched outline instead of a solid.
- Existing parts: se_features action "info" shows a feature's extent, parameters and dimensions (variable names);
  "edit" changes extents and sizes and pattern counts / spacing (undone if features fail); "edit_sketch" redraws
  an extrude's or cut's sketch with new shapes (restored if features fail); "reorder", "rename"; "rollback" to a
  feature inserts new features after it ("rollback" without a name rolls forward). External threads on cylinders
  aren't available through the API.
- Synchronous modelling: see se_help("synchronous").
- se_edges action "list" shows edge ids; "round" / "chamfer" take edge_ids and/or filters (feature, geometry,
  parallel_to, within_box, edge_radius). edge_radius keeps circles and arcs of that radius, so both end rims of
  a shaft go into one feature.
- "face:+x" needs a planar face whose normal is exactly +X. After a face was tilted or rotated, pick it by id
  ("face:<id>", se_list_faces); the error names the planar faces leaning that way.
- An offset is along the plane's normal: top +Z, front -Y, right +X. A plane at y = 60 is plane "front", offset
  -60 (se_mirror about y = 40: plane "front", offset -40). se_mirror returns the plane it used as mirror_plane.
- se_features "rollback" returns rolled_back (the features now rolled back) and rolled_forward (the ones a roll
  forward brought back).
- se_physical_properties sets a part's material (or density) and reports mass, centre of mass and inertia.
  list_materials lists library materials whose name contains the text: the exact name first, then names that
  start with it; `limit` (default 100) cuts the list and the result says how many matched.
- Field names: a length, area or volume carries its unit (range_min_mm, volume_mm3; with units "cm": _cm); the
  same value in SI is next to it where a tool has both (volume_m3, range_min_m, position_m, rotation_rad).
  Bounding boxes are exact (also on spline faces). A body has volume_m3 and volume_mm3 in every tool; a part and
  an assembly both report center_of_mass and principal_moments_about_com_kg_m2.
- se_features action "info" on a hole gives its kind and sizes (counterbore, countersink, drill point, thread);
  "dimensions" are the names se_variables takes (Hole_1_Diameter, ...), and "edit" lists only the arguments that
  apply (a depth for a blind hole; counts and spacings by pattern type).""",
    "synchronous": """\
Synchronous modelling (parts):
- A part is in ordered or synchronous mode (se_features action "mode" shows and switches it; se_document new takes
  mode). New features follow the mode; a part can hold both kinds (synchronous ones come first in PathFinder).
- The feature tools work the same in synchronous mode (extrude, cut, revolve, hole, round, chamfer, pattern, mirror,
  shell, draft, rib, loft, sweep, helix); thin-wall extrudes are ordered-only. A synchronous feature consumes its
  sketch: the sketch's dimensions become 3D dimensions on the body, returned as "dimensions". Named shapes keep
  their names (plate_width); unnamed ones get names like Linear_3.
- se_sync_edit action "dimensions" lists the 3D dimensions (status, locked, value); "set_dimension" changes one
  (move picks the end that moves: measure, the default, keeps the origin side where it is; origin keeps the
  measured-to side; symmetric moves both. lock keeps it locked afterwards). se_variables "set" also works on
  them. Dimensions to the base planes are "not drivable".
- Faces: "move" (distance along the first face's normal, or direction [x, y, z]; negative = the other way),
  "rotate" (angle_deg about axis [[x,y,z],[x,y,z]]), "radius" (grow / shrink cylinders, cones, spheres by
  distance), "delete" (remove faces such as holes or rounds and heal the body). Live rules keep connected faces
  attached; connected "tip"/"lift" change how neighbours follow.
- Synchronous features have no extent, sketch or order: se_features "edit", "edit_sketch", "reorder" and
  "rollback" refuse them. New 3D dimensions can't be added through the API.""",
    "assembly": """\
Assemblies:
- se_occurrences action "place" adds a part/subassembly file (the first one is grounded); "move" sets a position /
  rotation or translates; "ground" (grounded=false ungrounds); "delete" removes it; "list" shows the tree.
  Rotations are degrees about the fixed assembly X, then Y, then Z axes.
- se_list_faces with occurrence gives face ids with normals/axes in assembly coordinates.
- se_relations action "add": mate / align planar faces or reference planes, axial (cylinder axes), angle, tangent,
  gear, center_plane, rigid_set. occurrence1 is the reference, occurrence2 moves (its ground is removed
  automatically). Parts inside subassemblies are addressed by path "sub.asm:1/plate.par:1". "list" shows relations
  with their solve status and the occurrences they hold: occurrence1 / occurrence2, `occurrence` for a ground,
  `members` for a rigid set, `ratio` for a gear; "delete" removes one by index.
- se_occurrences "list" gives position_mm and rotation_deg, as "place" and "move" return them, plus the same in
  SI (position_m, rotation_rad).
- Offsets: a mate offset is the gap between the two faces. An align offset moves occurrence2's face along the
  outward normal of occurrence1's face: +20 is 20 further out, -20 is 20 "in" (below a top face).
- se_check_interference finds parts sharing space (pairs, volumes); se_measure gives the clearance between
  occurrences or faces; se_assembly_pattern copies occurrences along a part's feature pattern, onto other
  occurrences of a part, or along a curve of lines and arcs.
- se_physical_properties sums the parts' mass properties. Solid Edge stores them in the assembly: values that
  are up to date are read as stored; out-of-date ones are updated first, which leaves the assembly with unsaved
  changes (the result says so).""",
    "drawing": """\
Drafts (drawings):
- se_create_drawing makes a new draft of a saved part/assembly with standard views laid out and scaled to fit the
  sheet (the projection angle follows the template).
- Positions on a sheet are paper millimetres from the sheet's lower-left corner; lengths and radii are model units.
- se_drawing_info lists sheets, views (names, boxes), dimensions, parts lists and hole tables.
- se_drawing_view action "add": base, projected, detail and section views (parent + section_line in paper mm);
  "edit": move, rescale, caption, broken-out sections; "delete"; "update" after model changes (it refreshes
  every view and names the ones that changed; up_to_date in se_drawing_info can stay true for a model changed in
  this session).
- "edit" returns the edited view. Aligned views follow a move and projected children a rescale (a section view
  moved sideways takes its parent and the parent's parent along): also_changed names them, with where they are
  now. se_drawing_info lists every view.
- A base view added without position goes into free space on the sheet; the first view of a sheet gets 1:1 or
  the largest standard scale that fits. `warnings` say when there is no room (with a scale that would fit), when
  a view overlaps another one or runs off the sheet (also after an edit).
- se_list_view_geometry gives element ids ("line:3", "circle:1") for se_dimension action "add" (kind "overall" =
  outline width and height; "centerlines" = centre marks/lines; "hole_callout"; "model" = the model's own
  dimensions). Horizontal dimensions take side above/below, vertical ones left/right; the dimension line goes
  `offset` mm outside the view's outline on that side, whatever the direction of the lines. A side that does not
  fit the dimension's direction is ignored (kind "overall" with side "below": width below, height on the left).
- se_drawing_info counts item balloons, callouts (hole callouts are callouts) and the tags of hole tables
  apart. A section view's model_size is that of its geometry, without the caption; its orientation and
  view_vector come from the arrows of its cutting plane (a principal name, or "section").
- fold puts the new view on that side of its parent; which side of the model it shows depends on the projection
  angle of the drawing (first angle: the view on the right shows the left side). The result's note says which.
- The parts list is in assembly order (the order the parts were placed in), and edits keep the rows and item
  numbers in place. A view has one set of item balloons: a second parts list on it adds none (the result's note
  says so), and the balloons show the item numbers of the parts list that was added or renumbered last.
- Balloons go around their view: inside the sheet border, clear of the other views, the tables, the title block
  and each other. A balloon's range_mm is its circle, points_at_mm where its leader ends. `warnings` name the
  number of balloons that found no free place; those stay where Solid Edge put them.
- se_parts_list adds the parts list and balloons; se_hole_table a hole table (X/Y from the view's lower-left
  corner; with a rounded corner from the nearest line end, origin_offset_mm away); se_sheet adds/resizes sheets.
- Title-block fields come from file properties (se_properties action "set": Title, Author, Document Number,
  Revision, ...). Check with se_screenshot and export with se_document action "export" (.pdf / .dxf / .dwg).
- Reading a saved draft leaves it unchanged, with one exception that is Solid Edge's own: writing a PDF marks the
  active draft as changed, and screenshots and image exports of a draft are made from a PDF. The result has a
  note when that happened; nothing in the drawing changed.""",
    "scripting": """\
Scripting and the COM API:
- se_api action "search" finds types, members and enum values ("extrude finite", "occurrence transform");
  action "describe" gives a signature, enum values and the SDK remarks/example.
- se_api "describe" of one enum value gives its value and the nearest values of its enum (all of them for a
  small enum); describe the enum type for the full list.
- se_inspect evaluates a read-only dotted path from the Application object
  ("ActiveDocument.Models.Item(1).Body.GetRange()"). Documents.Item("gear.par") finds an open document by name,
  so a path need not depend on which document is active. An error names the step that failed and the object
  the path had reached.
- se_run_python runs Python (pywin32 late binding) on the server's COM thread with app/doc bound, for anything the
  tools don't cover. Values are SI; collections are 1-based. Never call makepy/gencache. `result` comes back as
  JSON (dicts, lists, numbers, strings; COM objects as their type and name). An exception in the code is a tool
  error with the script's traceback and what it printed before. Find a document by name:
  next(d for d in app.Documents if d.Name == "gear.par").""",
    "toolsets": """\
Tool sets: the core tools (status, documents, properties, variables, faces, physical properties, screenshot,
API lookup, inspect, Python, help) are always loaded. Set the environment variable SE_MCP_TOOLSETS in the MCP
client's server config to a comma-separated list of part, assembly, drawing (default: all) to load only those
groups' tools, e.g. "part,drawing".""",
}

mcp = MCPServer("solid-edge", instructions=INSTRUCTIONS, version=__version__)
WRITE = ToolAnnotations(read_only_hint=False, destructive_hint=False, idempotent_hint=False, open_world_hint=False)
DESTRUCTIVE = ToolAnnotations(read_only_hint=False, destructive_hint=True, idempotent_hint=False,
                              open_world_hint=False)
RO = ToolAnnotations(read_only_hint=True, destructive_hint=False, idempotent_hint=True, open_world_hint=False)


def tool(*groups: str, annotations: ToolAnnotations):
    """Register a tool when it is in the core set (no groups) or in an enabled tool set."""
    def deco(fn):
        if not groups or ENABLED.intersection(groups):
            return mcp.tool(annotations=annotations)(fn)
        return fn
    return deco


def _call(fn) -> Any:
    # Local single-user server: report every failure's reason to the model as a ToolError
    # (MCPServer hides the text of any other exception type).
    try:
        return get_worker().call(fn)
    except Exception as e:  # noqa: BLE001
        log.debug("tool failed", exc_info=True)
        raise ToolError(error_text(e)) from e


def _need(action: str, _what: str = "action", **values: Any) -> None:
    missing = [k for k, v in values.items() if v is None]
    if missing:
        raise ToolError(f"{_what} {action!r} needs {', '.join(missing)}")


# ================================================================ core
Units = Literal["mm", "cm", "m", "in"]
SheetRef = Annotated[str | None, Field(description="Sheet name or 1-based index; default the active sheet")]
Vec3 = Annotated[list[float] | None, Field(description="[x, y, z]")]
OccPath = Annotated[str, Field(description='occurrence name ("pin.par:2"), file name ("pin" = its first '
                                           'occurrence) or 1-based index; in a subassembly a path '
                                           '"sub.asm:1/plate.par:1"')]


@tool(annotations=ToolAnnotations(read_only_hint=False, destructive_hint=False, idempotent_hint=True,
                                  open_world_hint=False))
def se_status(start: bool = False, selection: bool = False) -> dict[str, Any]:
    """Solid Edge version, active environment and the open documents (name, path, type, dirty flag); connects to
    the running Solid Edge. start=true launches Solid Edge if it is not running. selection=true adds the objects
    selected in the active window."""
    if start:
        try:
            get_worker().connect(start_if_needed=True)
        except Exception as e:  # noqa: BLE001
            raise ToolError(error_text(e)) from e
    result = _call(ops.status)
    if selection:
        result["selection"] = _call(ops.selection)
    return result


@tool(annotations=DESTRUCTIVE)
def se_document(action: Literal["new", "open", "activate", "save", "close", "export"],
                document: str | None = None,
                path: Annotated[str | None, Field(
                    description="open: file to open; save: Save As target (native format); export: target file "
                                "(absolute paths)")] = None,
                kind: Annotated[Literal["part", "sheet_metal", "assembly", "draft"], Field(
                    description="new: document type")] = "part",
                template: Annotated[str | None, Field(description="new: template path")] = None,
                mode: Annotated[Literal["ordered", "synchronous"] | None, Field(
                    description="new part: modelling mode (default the template's, normally ordered)")] = None,
                overwrite: Annotated[bool, Field(description="save/export: replace an existing file")] = False,
                save: Annotated[bool, Field(description="close: save first")] = False,
                discard_changes: Annotated[bool, Field(description="close: drop unsaved changes")] = False
                ) -> dict[str, Any]:
    """Document lifecycle. new: create a document (default template) and make it active. open: open a .par .psm
    .asm .dft .pwd file. activate: bring a document's window to the front. save: in place (it must have been saved
    before), or Save As to path. close: refuses unsaved changes unless save or discard_changes. export: write a copy
    in the format of path's extension (.stp/.step .igs .x_t .x_b .jt .stl .sat .3mf .obj for models; .pdf (all
    sheets) .dxf .dwg for drafts; .png .jpg .bmp .tif); the document is unchanged."""
    if action == "new":
        return _call(lambda app: doc_ops.new_document(app, kind, template, mode))
    if action == "open":
        _need(action, path=path)
        return _call(lambda app: doc_ops.open_document(app, path))
    if action == "activate":
        _need(action, document=document)
        return _call(lambda app: doc_ops.activate_document(app, document))
    if action == "save":
        return _call(lambda app: doc_ops.save_document(app, document, path, overwrite))
    if action == "close":
        return _call(lambda app: doc_ops.close_document(app, document, save, discard_changes))
    _need(action, path=path)
    return _call(lambda app: doc_ops.export_document(app, document, path, overwrite))


@tool(annotations=RO)
def se_document_info(document: str | None = None) -> dict[str, Any]:
    """Summary of a document: type, folder, dirty/read-only, and type-specific counts (features, volume for parts;
    occurrences/relations for assemblies; sheets and model links for drafts)."""
    return _call(lambda app: ops.document_info(app, document))


@tool(annotations=WRITE)
def se_properties(action: Literal["list", "set"] = "list",
                  properties: Annotated[dict[str, str | int | float | bool | None] | None, Field(
                      description='set: {name: value}, e.g. {"Title": "Bracket", "Document Number": "DWG-001", '
                                  '"Revision": "B"}. Standard names (Title, Subject, Author, Keywords, Comments, '
                                  'Document Number, Revision, Project Name, Category, Manager, Company, ...) go '
                                  'to their set; other names are custom properties (null deletes one); "Set/Name" '
                                  'picks a set.')] = None,
                  property_set: Annotated[str | None, Field(description="list: only this set")] = None,
                  include_empty: bool = False, document: str | None = None) -> dict[str, Any]:
    """File properties. list: grouped by property set (SummaryInformation, ProjectInformation, Custom, ...).
    set: change them in the open document (save it to keep them); drawing title blocks show them."""
    if action == "set":
        _need(action, properties=properties)
        return _call(lambda app: doc_ops.set_properties(app, document, properties))
    return _call(lambda app: ops.properties(app, document, property_set, include_empty))


@tool(annotations=WRITE)
def se_variables(action: Literal["list", "set"] = "list",
                 name: Annotated[str | None, Field(
                     description='set: dimension or variable name, e.g. "plate_width"')] = None,
                 value: Annotated[str | None, Field(
                     description='set: formula with units, e.g. "25 mm", "30 deg", "Width/2 + 5 mm"')] = None,
                 create: Annotated[bool, Field(description="set: add a new user variable")] = False,
                 pattern: Annotated[str, Field(description="list: wildcard filter")] = "*",
                 kind: Literal["both", "dimensions", "variables"] = "both",
                 document: str | None = None) -> dict[str, Any]:
    """Variable table. list: dimensions and user variables with SI value, display value, formula and units.
    set: change a dimension or variable by its exact name (e.g. a sketch dimension like plate_width); the model
    recomputes and the new body size is returned for parts. A change that makes features fail is undone."""
    if action == "set":
        _need(action, name=name, value=value)
        return _call(lambda app: model_ops.set_variable(app, document, name, value, create))
    return _call(lambda app: ops.variables(app, document, pattern, kind))


@tool("part", "assembly", annotations=RO)
def se_list_faces(document: str | None = None, occurrence: OccPath | None = None,
                  geometry: Literal["plane", "cylinder", "cone", "sphere", "torus", "bsplinesurface"] | None = None,
                  normal: Vec3 = None, radius: float | None = None, units: Units = "mm",
                  limit: int = 200) -> dict[str, Any]:
    """Faces of a part, or of an assembly occurrence (then in top-level assembly coordinates): id, geometry, area,
    center, outward normal + plane offset for planes, axis/radius for cylinders and cones. Filter by geometry,
    outward normal (e.g. [0,0,1] = faces pointing +Z) or radius. In a part, a planar face id is a sketch plane
    ("face:<id>"); in an assembly, faces are relation and measure elements ({"face": id})."""
    return _call(lambda app: asm_ops.list_faces(app, document, occurrence, geometry, normal, radius, units,
                                                max(1, min(limit, 2000))))


@tool("part", "assembly", annotations=WRITE)
def se_physical_properties(document: str | None = None, material: str | None = None, library: str | None = None,
                           density: float | None = None, list_materials: str | None = None,
                           limit: int = 100, units: Units = "mm") -> dict[str, Any]:
    """Mass, volume, area, centre of mass and moments of inertia of a part or assembly (mass in kg, inertia in
    kg*m^2, lengths in units). For a part, material (a name from Solid Edge's material libraries, e.g. "Steel",
    "Aluminum, 6061-T6"; library optional) or density (kg/m^3) is stored in the part first (save it to keep it).
    Assemblies sum their parts and list parts without a density. list_materials="<text>" (or "" for all) only
    lists matching library materials (closest names first, at most limit)."""
    if list_materials is not None:
        return _call(lambda app: phys_ops.list_materials(app, list_materials, limit))
    return _call(lambda app: phys_ops.physical_properties(app, document, material, library, density,
                                                          units=units))


# not read-only: save_to writes a file, and a window capture briefly changes the view
@tool(annotations=ToolAnnotations(read_only_hint=False, destructive_hint=False, idempotent_hint=True,
                                  open_world_hint=False))
def se_screenshot(document: str | None = None,
                  view: Literal["current", "iso", "top", "front", "right", "left", "back", "bottom", "dimetric",
                                "trimetric"] = "iso",
                  fit: bool = True, max_size: int = 1024, save_to: str | None = None, overwrite: bool = False,
                  sheet: SheetRef = None,
                  renderer: Literal["auto", "window", "model"] = "auto") -> list[Image | TextContent]:
    """Image of a document, cropped. Parts/assemblies: renderer "window" captures Solid Edge's viewport in a named
    view (the user's camera is restored afterwards); "model" draws the exported geometry offscreen (flat shading,
    one colour per part file; works while Solid Edge is minimized); "auto" uses the window and falls back to
    "model" when Solid Edge is minimized. Drafts: the whole sheet (sheet selects a sheet). save_to (absolute .png
    path) also writes the image to disk; overwrite replaces an existing file."""
    png, meta = _call(lambda app: doc_ops.screenshot(app, document, view, fit, max_size, save_to=save_to,
                                                     sheet=sheet, renderer=renderer, overwrite=overwrite))
    return [Image(data=png, format="png"), TextContent(type="text", text=json.dumps(meta))]


@tool(annotations=RO)
def se_api(action: Literal["search", "describe"] = "search",
           query: Annotated[str | None, Field(
               description='search: words, e.g. "extrude finite", "occurrence transform", "igSymmetric"')] = None,
           name: Annotated[str | None, Field(
               description="describe: 'Type', 'Type.Member' or an enum value name")] = None,
           kind: Literal["type", "member", "enum_value"] | None = None, library: str | None = None,
           limit: int = 25, include_example: bool = True) -> dict[str, Any]:
    """Solid Edge 2026 COM API reference. search: types, members and enum values by name/description words, with
    signatures. describe: signature, parameter enum values and the SDK help text (remarks + VB.NET/C# example)."""
    if action == "describe":
        _need(action, name=name)
        return api_docs.describe(name, include_example)
    _need(action, query=query)
    results = api_docs.search(query, kind, library, max(1, min(limit, 100)))
    return {"count": len(results), "results": results}


@tool(annotations=RO)
def se_inspect(path: str, snapshot: bool = True) -> dict[str, Any]:
    """Read-only object explorer. Evaluates a dotted path from the Application object, e.g.
    "ActiveDocument.Models.Item(1).Body.GetRange()", 'Documents.Item("gear.par").Models.Item(1).Body' (an open
    document by name). Objects come back as a snapshot of their scalar properties (enums by name) plus the first
    items of collections. Only Item(...), Get*(...), Query(...) and properties that take arguments may be called."""
    return _call(lambda app: ops.inspect_path(app, path, snapshot))


@tool(annotations=DESTRUCTIVE)
def se_run_python(code: str) -> dict[str, Any]:
    """Escape hatch: run Python (pywin32 late binding) on the server's COM thread for anything the other tools don't
    cover. Bound names: app (Application), doc (active document), enum("igSymmetric") -> value,
    enum_name(type, value), math, model_ops, inspect_ops. Assign `result` to return it as JSON; print() output
    is returned too; an exception is a tool error with the traceback. Values are SI (meters/radians); collections
    are 1-based."""
    return _call(lambda app: doc_ops.run_python(app, code))


@tool(annotations=RO)
def se_help(topic: Literal["modelling", "synchronous", "assembly", "drawing", "scripting", "toolsets"]) -> str:
    """Detailed guidance on a workflow: modelling (sketch planes, faces, driving dimensions), assembly
    (occurrences, relations, patterns), drawing (views, dimensions, parts lists), scripting (COM API lookup,
    se_run_python), toolsets (loading only some tool groups)."""
    return HELP[topic]


# ================================================================ part
SHAPES_DOC = """Closed 2D shapes in sketch-plane coordinates [u, v] (in `units`). Several shapes form one profile;
a shape inside another becomes a hole. Types:
  {"type":"rectangle","corner":[u,v],"width":w,"height":h}   or  {"type":"rectangle","center":[u,v],"width":w,"height":h}
  {"type":"circle","center":[u,v],"radius":r}   (or "diameter")
  {"type":"polygon","points":[[u,v],...]}   (closed automatically)
  {"type":"regular_polygon","center":[u,v],"radius":r,"sides":6,"rotation_deg":90}   (radius = circumscribed)
  {"type":"slot","start":[u,v],"end":[u,v],"width":w}
  {"type":"path","start":[u,v],"segments":[{"line_to":[u,v]},{"arc_to":[u,v],"center":[u,v],"clockwise":false}]}
Optional "name" on a shape (e.g. "plate") names its driving sketch dimensions: plate_width, plate_height,
plate_diameter, plate_length (slot), and plate_x / plate_y / plate_z (position from the base planes; a centred
rectangle is positioned by its centre, others by the first corner / circle centre / slot start)."""

Shapes = Annotated[list[dict[str, Any]], Field(description=SHAPES_DOC)]
Plane = Annotated[str, Field(description="top|front|right (xy|xz|yz); a planar body face: face:+z (outermost face "
                                         "pointing +Z; also -z, +x, -x, +y, -y) or face:<id> (se_list_faces); a "
                                         "reference plane name; or a 1-based RefPlanes index")]
EdgeIds = Annotated[list[int] | None, Field(description="round/chamfer: ids from action list (same feature "
                                                        "argument)")]
Box = Annotated[list[list[float]] | None, Field(description="[[xmin,ymin,zmin],[xmax,ymax,zmax]] in units; keeps "
                                                           "edges lying entirely inside")]
UV = Annotated[list[float], Field(min_length=2, max_length=2, description="[u, v] in sketch-plane coordinates")]
FeatureNames = Annotated[list[str], Field(min_length=1, description='Feature names from se_features, e.g. '
                                                                     '["Hole_1"]')]


@tool("part", annotations=DESTRUCTIVE)
def se_features(action: Literal["list", "info", "edit", "edit_sketch", "rename", "reorder", "rollback", "delete",
                                "suppress", "mode"] = "list",
                name: Annotated[str | None, Field(
                    description="feature name (all actions but list, mode; optional for rollback)")] = None,
                distance: Annotated[float | None, Field(
                    description="edit: extrude/cut distance or finite hole depth")] = None,
                direction: Annotated[Literal["normal", "reverse", "symmetric"] | None, Field(
                    description="edit: extrude/revolve direction")] = None,
                through_all: Annotated[bool | None, Field(description="edit: extruded cut through all")] = None,
                angle_deg: Annotated[float | None, Field(
                    description="edit: revolve angle, draft angle or circular pattern angle")] = None,
                size: Annotated[float | None, Field(
                    description="edit: round radius, chamfer setback, shell or rib thickness")] = None,
                count_u: Annotated[int | None, Field(description="edit: rectangular pattern count along u")] = None,
                count_v: Annotated[int | None, Field(description="edit: rectangular pattern count along v")] = None,
                spacing_u: Annotated[float | None, Field(description="edit: rectangular pattern step along u")] = None,
                spacing_v: Annotated[float | None, Field(description="edit: rectangular pattern step along v")] = None,
                count: Annotated[int | None, Field(description="edit: circular pattern count")] = None,
                shapes: Annotated[list[dict[str, Any]] | None, Field(
                    description="edit_sketch: the new closed shapes, as in se_extrude, in the sketch's plane "
                                "coordinates")] = None,
                constrain: Annotated[bool, Field(description="edit_sketch: add driving dimensions")] = True,
                mode: Annotated[Literal["ordered", "synchronous"] | None, Field(
                    description="mode: switch the part's modelling mode (omit to show it)")] = None,
                new_name: Annotated[str | None, Field(description="rename: the new name")] = None,
                target: Annotated[str | None, Field(description="reorder: feature to move next to")] = None,
                before: Annotated[bool, Field(description="reorder: before target (false = after)")] = True,
                suppress: Annotated[bool, Field(description="suppress: false unsuppresses")] = True,
                include_ref_planes: bool = False, document: str | None = None,
                units: Units = "mm") -> dict[str, Any]:
    """Features of a part (any ordered part, also ones not built with these tools). list: PathFinder order with
    type, status, suppression, mode. info: one feature's extent, parameters, its own dimensions and its sketch
    dimensions (variable names usable with se_variables). edit: change an extrude/cut (distance, direction,
    through_all), revolve (angle_deg, direction), finite hole depth (distance), round/chamfer/shell/rib size or
    draft angle, pattern counts/spacing (count_u, count_v, spacing_u, spacing_v; circular: count, angle_deg); a
    change that makes features fail is undone. edit_sketch: redraw an extrude's or cut's sketch with new shapes
    (the old sketch comes back if features fail). rename. reorder: move before/after target. rollback: roll the
    model back to a feature (new features go in after it); no name rolls forward to the end. delete (dependent
    features may fail). suppress / unsuppress. mode: show or switch ordered / synchronous modelling (synchronous
    features are changed with se_sync_edit)."""
    if action == "list":
        return _call(lambda app: ops.feature_tree(app, document, include_ref_planes))
    if action == "mode":
        return _call(lambda app: sync_ops.set_mode(app, document, mode))
    if action == "rollback":
        return _call(lambda app: edit_ops.rollback(app, document, name, units))
    _need(action, name=name)
    if action == "info":
        return _call(lambda app: edit_ops.feature_info(app, document, name, units))
    if action == "edit":
        return _call(lambda app: edit_ops.edit_feature(app, document, name, distance, direction, through_all,
                                                       angle_deg, size, units, count_u, count_v, spacing_u,
                                                       spacing_v, count))
    if action == "edit_sketch":
        _need(action, shapes=shapes)
        return _call(lambda app: edit_ops.edit_sketch(app, document, name, shapes, constrain, units))
    if action == "rename":
        _need(action, new_name=new_name)
        return _call(lambda app: edit_ops.rename_feature(app, document, name, new_name))
    if action == "reorder":
        _need(action, target=target)
        return _call(lambda app: edit_ops.reorder_feature(app, document, name, target, before, units))
    if action == "delete":
        return _call(lambda app: model_ops.delete_feature(app, document, name))
    return _call(lambda app: model_ops.suppress_feature(app, document, name, suppress))


@tool("part", annotations=RO)
def se_part_geometry(document: str | None = None) -> dict[str, Any]:
    """Per design body: exact bounding box, size, volume, face/edge counts and stored physical properties."""
    return _call(lambda app: ops.part_geometry(app, document))


@tool("part", annotations=WRITE)
def se_extrude(shapes: Shapes, distance: float | None = None, plane: Plane = "top", offset: float = 0.0,
               direction: Literal["normal", "reverse", "symmetric"] | None = None,
               operation: Literal["add", "cut"] = "add", through_all: bool = False,
               document: str | None = None, units: Units = "mm", constrain: bool = True,
               thin_wall: Annotated[float | None, Field(
                   description="wall thickness: a thin-walled extrude (tube) inside the sketched outline instead "
                               "of a solid; add only, ordered parts")] = None) -> dict[str, Any]:
    """Sketch closed shapes on a plane and extrude them: add material (the first feature of an empty part becomes
    the base body) or cut it (through_all=true cuts through the whole body). offset moves the sketch to a parallel
    plane along the plane normal (top +Z, front -Y, right +X: y = 60 is front, offset -60). direction "normal" extrudes along the normal, "reverse" against it, "symmetric"
    both ways (distance is the total); default "normal", except cuts on a face, which go into the body. On a face
    the normal points out of the body; see se_help("modelling") for face coordinates.
    constrain (default true) gives rectangles, circles and slots driving dimensions (size + position from the base
    planes), so the part can be resized later with se_variables. Returns feature name, sketch plane axes,
    sketch_dimensions (3D "dimensions" in a synchronous part) and the new body volume/bounding box."""
    return _call(lambda app: model_ops.extrude(app, document, shapes, plane, offset, distance, direction, operation,
                                               through_all, units, constrain, thin_wall))


@tool("part", annotations=WRITE)
def se_revolve(shapes: Annotated[list[dict[str, Any]], Field(description="Closed shapes as in se_extrude")],
               axis: Annotated[list[list[float]], Field(description="Axis line [[u1,v1],[u2,v2]] in the sketch plane, "
                                                                     "outside the profile")],
               plane: Plane = "front", offset: float = 0.0, angle_deg: float = 360.0,
               direction: Literal["normal", "reverse", "symmetric"] = "normal",
               operation: Literal["add", "cut"] = "add", document: str | None = None,
               units: Units = "mm", constrain: bool = True) -> dict[str, Any]:
    """Sketch closed shapes on a plane and revolve them about an axis line in the same sketch (add or cut). E.g. a
    shaft: plane "front", rectangle from [0,0] width 50 height 10, axis [[0,0],[50,0]] (about X). constrain: driving
    sketch dimensions as in se_extrude."""
    return _call(lambda app: model_ops.revolve(app, document, shapes, axis, plane, offset, angle_deg, direction,
                                               operation, units, constrain))


@tool("part", annotations=WRITE)
def se_edges(action: Literal["list", "round", "chamfer"] = "list",
             radius: Annotated[float | None, Field(description="round: fillet radius")] = None,
             setback: Annotated[float | None, Field(description="chamfer: equal setback (45 degrees)")] = None,
             edge_ids: EdgeIds = None, feature: str | None = None,
             geometry: Literal["line", "circle", "ellipse", "bsplinecurve"] | None = None,
             parallel_to: Literal["x", "y", "z"] | None = None, within_box: Box = None,
             edge_radius: float | None = None,
             document: str | None = None, units: Units = "mm", limit: int = 200) -> dict[str, Any]:
    """Body edges. list: edges of the body (or of one feature) with ids, geometry type, end points and circle
    centres/radii. round / chamfer: a constant-radius round or equal-setback chamfer on the edges chosen by
    edge_ids and/or the filters (feature, geometry, parallel_to, within_box, edge_radius = circles/arcs of that
    radius, e.g. both end rims of a shaft), e.g. all vertical edges -> parallel_to="z"."""
    if action == "round":
        _need(action, radius=radius)
        return _call(lambda app: model_ops.round_edges(app, document, radius, feature=feature, geometry=geometry,
                                                       parallel_to=parallel_to, within_box=within_box,
                                                       edge_ids=edge_ids, units=units, edge_radius=edge_radius))
    if action == "chamfer":
        _need(action, setback=setback)
        return _call(lambda app: model_ops.chamfer_edges(app, document, setback, feature=feature,
                                                         geometry=geometry, parallel_to=parallel_to,
                                                         within_box=within_box, edge_ids=edge_ids, units=units,
                                                         edge_radius=edge_radius))
    return _call(lambda app: model_ops.list_edges(app, document, feature, geometry, parallel_to, within_box, units,
                                                  max(1, min(limit, 2000)), edge_radius))


@tool("part", annotations=WRITE)
def se_hole(positions: list[UV], diameter: float | None = None, plane: Plane = "top", offset: float = 0.0,
            depth: float | None = None, direction: Literal["auto", "normal", "reverse"] = "auto",
            kind: Literal["simple", "counterbore", "countersink"] = "simple",
            counterbore_diameter: float | None = None, counterbore_depth: float | None = None,
            countersink_diameter: float | None = None, countersink_angle: float = 90.0,
            drill_point_angle: float | None = None, thread: str | None = None,
            thread_standard: str = "ISO Metric", thread_depth: float | None = None,
            document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Hole feature at one or more [u, v] positions on a sketch plane (same coordinates as se_extrude), typically
    a face: plane "face:+z" drills into the top of the body. depth omitted = through all; drill_point_angle (e.g.
    118) gives finite holes a conical bottom. counterbore / countersink need their diameters (+ counterbore_depth /
    countersink_angle). thread (e.g. "M8", simple holes only) makes a threaded hole from the thread_standard table
    (tap drill sized automatically), threaded full depth unless thread_depth is given. direction auto drills into
    the body."""
    return _call(lambda app: feature_ops.hole(app, document, positions, diameter, plane, offset, depth, direction,
                                              kind, counterbore_diameter, counterbore_depth, countersink_diameter,
                                              countersink_angle, drill_point_angle, thread, thread_standard,
                                              thread_depth, units))


@tool("part", annotations=WRITE)
def se_pattern(features: FeatureNames, kind: Literal["rectangular", "circular"] = "rectangular",
               plane: Plane = "top", count_u: int = 2, count_v: int = 1, spacing_u: float | None = None,
               spacing_v: float | None = None, count: int | None = None, angle_deg: float = 360.0,
               center: UV | None = None, document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Pattern features (holes, cutouts, protrusions). rectangular: count_u x count_v copies (the original counts)
    stepping spacing_u / spacing_v along the plane's +u / +v axes. circular: count copies about an axis normal to the
    plane through center [u, v]; angle_deg 360 spaces them evenly round the circle, less spreads them over that
    arc. The plane should be parallel to the features' sketch plane."""
    return _call(lambda app: feature_ops.pattern(app, document, features, kind, plane, count_u, count_v, spacing_u,
                                                 spacing_v, count, angle_deg, center, units))


@tool("part", annotations=WRITE)
def se_mirror(features: FeatureNames, plane: Plane = "right", offset: float = 0.0, document: str | None = None,
              units: Units = "mm") -> dict[str, Any]:
    """Mirror features about a plane (offset = parallel plane at that distance, e.g. plane "right", offset 60
    mirrors about x = 60)."""
    return _call(lambda app: feature_ops.mirror(app, document, features, plane, offset, units))


Faces = Annotated[list[str | int] | None, Field(description='face ids from se_list_faces, "face:<id>" or "face:+x" '
                                                            '(outermost planar face pointing +X; also -x, +y, -y, +z, '
                                                            '-z)')]


@tool("part", annotations=WRITE)
def se_face_feature(kind: Literal["shell", "draft"], faces: Faces = None,
                    thickness: Annotated[float | None, Field(description="shell: wall thickness")] = None,
                    side: Annotated[Literal["inside", "outside"], Field(
                        description="shell: walls inside or outside the current faces")] = "inside",
                    angle_deg: Annotated[float | None, Field(description="draft: angle")] = None,
                    plane: Annotated[str, Field(description="draft: neutral plane (top|front|right, a reference "
                                                            "plane, or a planar face face:-z / face:<id>)")] = "top",
                    taper: Annotated[Literal["inward", "outward"], Field(
                        description="draft: faces lean in (the part narrows) or out going away from the neutral "
                                    "plane into the body")] = "inward",
                    document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Features on body faces. shell: hollow the body to a wall thickness; faces are removed (left open), e.g.
    ["face:+z"] for an open box; no faces = closed hollow. draft: tilt side faces by angle_deg about the neutral
    plane (moulding draft), e.g. faces ["face:+x", "face:-x"], plane "top"."""
    if kind == "shell":
        _need(kind, "kind", thickness=thickness)
        return _call(lambda app: shape_ops.shell(app, document, thickness, faces, side, units))
    _need(kind, "kind", faces=faces, angle_deg=angle_deg)
    return _call(lambda app: shape_ops.draft(app, document, faces, angle_deg, plane, taper, units))


PATH_DOC = ('Open path on a sketch plane: {"plane": "front", "offset": 0, "start": [u,v], "segments": '
            '[{"line_to": [u,v]}, {"arc_to": [u,v], "center": [u,v], "clockwise": false}]}; plane as in se_extrude')
SECTIONS_DOC = ('Cross-sections, one closed shape each: [{"plane": "top", "offset": 0, "shapes": [{"type": "rectangle", '
                '"center": [0,0], "width": 40, "height": 40}]}, ...]; shapes as in se_extrude')


@tool("part", annotations=WRITE)
def se_sketch_feature(kind: Literal["loft", "sweep", "rib", "helix"],
                      sections: Annotated[list[dict[str, Any]] | None, Field(description=SECTIONS_DOC)] = None,
                      path: Annotated[dict[str, Any] | None, Field(description=PATH_DOC)] = None,
                      guides: Annotated[list[dict[str, Any]] | None, Field(
                          description="loft: guide curves, open paths (as path) running from the first section to "
                                      "the last through their outlines")] = None,
                      thickness: Annotated[float | None, Field(description="rib: thickness")] = None,
                      axis: Annotated[list[list[float]] | None, Field(
                          description="helix: axis line [[u1,v1],[u2,v2]] on the section's plane; the coil starts "
                                      "at the section and climbs from the first point towards the second")] = None,
                      pitch: Annotated[float | None, Field(description="helix: rise per turn")] = None,
                      turns: Annotated[float | None, Field(description="helix: number of turns")] = None,
                      height: Annotated[float | None, Field(description="helix: total length along the axis")] = None,
                      hand: Annotated[Literal["right", "left"], Field(description="helix: winding")] = "right",
                      operation: Annotated[Literal["add", "cut"], Field(description="loft/sweep/helix")] = "add",
                      document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Features from several sketches. loft: blend through 2+ sections in order (e.g. a square on "top" to a circle
    on "top" offset 50); a section's first vertex lines up with the next one's (circles have none); guides steer it.
    sweep: move one or more sections along path (the first at the path start, across it; more in order along it).
    rib: a web of thickness along an open path on a plane through the body, extended to meet the body faces (e.g. a
    diagonal line in the corner of an L). helix: a coil of one section (sections = [one closed shape]) about axis on
    the same plane; give two of pitch, turns, height; cut = thread groove (pitch larger than the section).
    loft/sweep/helix make the base body in an empty part; operation "cut" removes material."""
    if kind == "loft":
        _need(kind, "kind", sections=sections)
        return _call(lambda app: shape_ops.loft(app, document, sections, operation, units, guides))
    if kind == "sweep":
        _need(kind, "kind", path=path, sections=sections)
        return _call(lambda app: shape_ops.sweep(app, document, path, sections, operation, units))
    if kind == "helix":
        _need(kind, "kind", sections=sections, axis=axis)
        return _call(lambda app: shape_ops.helix(app, document, sections, axis, pitch, turns, height, hand,
                                                 operation, units))
    _need(kind, "kind", path=path, thickness=thickness)
    return _call(lambda app: shape_ops.rib(app, document, path, thickness, units))


@tool("part", annotations=WRITE)
def se_sync_edit(action: Literal["dimensions", "set_dimension", "move", "rotate", "radius", "delete"] = "dimensions",
                 name: Annotated[str | None, Field(
                     description="set_dimension: 3D dimension name or 1-based index (from action dimensions)")] = None,
                 value: Annotated[float | None, Field(
                     description="set_dimension: new value (length in units, angles in degrees)")] = None,
                 move: Annotated[Literal["origin", "measure", "symmetric"] | None, Field(
                     description="set_dimension: the end that moves: measure (default; the origin side stays), "
                                 "origin or symmetric (both)")] = None,
                 lock: Annotated[bool | None, Field(
                     description="set_dimension: keep the dimension locked afterwards (default: as it was)")] = None,
                 faces: Faces = None,
                 distance: Annotated[float | None, Field(
                     description="move: distance (negative = the other way); radius: radius change (+ grows)")] = None,
                 direction: Annotated[list[float] | None, Field(
                     description="move: [x, y, z] direction (default the first face's normal)")] = None,
                 angle_deg: Annotated[float | None, Field(description="rotate: angle")] = None,
                 axis: Annotated[list[list[float]] | None, Field(
                     description="rotate: axis [[x1,y1,z1],[x2,y2,z2]] in model coordinates (units)")] = None,
                 connected: Annotated[Literal["extend", "tip", "lift"], Field(
                     description="move/rotate: how connected faces follow")] = "extend",
                 document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Edit synchronous geometry (the part must be in synchronous mode, see se_features action "mode").
    dimensions: the 3D dimensions on the body (from consumed sketches), with status and value. set_dimension:
    change one; it moves the faces it measures. move: push/pull faces (e.g. faces ["face:+z"], distance 5 makes
    the part 5 taller). rotate: tilt faces about an axis. radius: grow or shrink cylindrical/conical/spherical
    faces (holes, bosses) by distance. delete: remove faces (holes, rounds, bosses) and heal the body."""
    if action == "dimensions":
        return _call(lambda app: sync_ops.list_dimensions(app, document, units))
    if action == "set_dimension":
        _need(action, name=name, value=value)
        return _call(lambda app: sync_ops.set_dimension(app, document, name, value, move, lock, units))
    _need(action, faces=faces)
    if action == "move":
        _need(action, distance=distance)
        return _call(lambda app: sync_ops.move_faces(app, document, faces, distance, direction, connected, units))
    if action == "rotate":
        _need(action, angle_deg=angle_deg, axis=axis)
        return _call(lambda app: sync_ops.rotate_faces(app, document, faces, angle_deg, axis, connected, units))
    if action == "radius":
        _need(action, distance=distance)
        return _call(lambda app: sync_ops.change_radius(app, document, faces, distance, units))
    return _call(lambda app: sync_ops.delete_faces(app, document, faces, units))


# ================================================================ assembly
Occ = Annotated[str, Field(description='occurrence name ("pin.par:2"), file name or 1-based index')]
Element = Annotated[dict[str, Any] | str, Field(description='{"face": <id from se_list_faces>} or {"plane": '
                                                            '"top|front|right|<ref plane name>"}; also "face:12", '
                                                            '"plane:top"')]


@tool("assembly", annotations=DESTRUCTIVE)
def se_occurrences(action: Literal["list", "place", "move", "ground", "delete"] = "list",
                   occurrence: Annotated[str | None, Field(
                       description='move/ground/delete: occurrence name (e.g. "pin.par:2"), file name or 1-based '
                                   'index')] = None,
                   path: Annotated[str | None, Field(description="place: part/subassembly file (absolute)")] = None,
                   position: Vec3 = None, rotation_deg: Vec3 = None,
                   translate: Annotated[list[float] | None, Field(description="move: relative [dx, dy, dz]")
                                        ] = None,
                   grounded: Annotated[bool | None, Field(
                       description="place: default true for the first occurrence, false afterwards; ground: false "
                                   "ungrounds")] = None,
                   max_depth: Annotated[int, Field(description="list: subassembly depth")] = 1, limit: int = 500,
                   document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Assembly components. list: the occurrence tree (name, file, transform, BOM flags). place: add a part or
    subassembly file at position and rotation_deg (degrees about fixed X, then Y, then Z). move: set an absolute
    position/rotation, or move by translate (relations may override it). ground: fix in place (grounded=false
    frees it). delete: remove an occurrence and its relations (the file stays)."""
    if action == "place":
        _need(action, path=path)
        return _call(lambda app: asm_ops.place_part(app, document, path, position, rotation_deg, grounded, units))
    if action == "list":
        return _call(lambda app: ops.occurrences(app, document, max_depth, limit))
    _need(action, occurrence=occurrence)
    if action == "move":
        return _call(lambda app: asm_ops.move_occurrence(app, document, occurrence, position, rotation_deg,
                                                         translate, units))
    if action == "ground":
        return _call(lambda app: asm_ops.ground_occurrence(app, document, occurrence,
                                                           True if grounded is None else grounded))
    return _call(lambda app: asm_ops.delete_occurrence(app, document, occurrence))


@tool("assembly", annotations=DESTRUCTIVE)
def se_relations(action: Literal["list", "add", "delete"] = "list",
                 kind: Annotated[Literal["mate", "align", "axial", "angle", "tangent", "gear", "center_plane",
                                         "rigid_set"] | None, Field(description="add: relation type")] = None,
                 occurrence1: Annotated[str | None, Field(
                     description="add: the reference occurrence (name or subassembly path)")] = None,
                 element1: Element | list[Element] | None = None,
                 occurrence2: Annotated[str | list[str] | None, Field(
                     description='add: the occurrence that moves (e.g. "pin.par:2", "sub.asm:1/plate.par:1"); '
                                 "rigid_set also takes a list")] = None,
                 element2: Element | list[Element] | None = None, offset: float = 0.0,
                 flip: bool = False, angle_deg: float | None = None, measure_element: Element | None = None,
                 gear_type: Literal["rotary", "rack", "linear"] = "rotary",
                 gear_ratio: Annotated[list[float] | None, Field(
                     min_length=2, max_length=2, description="gear: turns of occurrence1 : turns of occurrence2 "
                                                             "(default [1, 1])")] = None,
                 gear_teeth: Annotated[list[float] | None, Field(
                     min_length=2, max_length=2, description="gear: tooth counts [occurrence1, occurrence2] "
                                                             "instead of gear_ratio")] = None,
                 unground_second: bool = True,
                 index: Annotated[int | None, Field(description="delete: relation index from action list")] = None,
                 occurrence: Annotated[str | None, Field(
                     description="list: only the relations of this occurrence")] = None,
                 document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Assembly relations. list: relations (ground, Planar = mate/align, Axial, ...) with occurrences, offsets and
    solve status. delete: by index. add: mate: planar faces/planes face each other (offset = gap); align: coplanar,
    same direction (offset: + along element1's outward normal); axial: cylinder/cone axes coincide (flip reverses the axis direction); angle: angle_deg
    between two planar faces/planes, measured about measure_element (a plane on occurrence1 perpendicular to both;
    default: the fitting base plane), flip measures the other way round; tangent: a cylinder/cone/sphere face
    touches a face (offset = gap, flip = other side); gear: couples the motion of two cylinder faces (gear_type
    rotary-rotary, rack = rotary-linear, linear-linear) by gear_ratio or gear_teeth - both parts need that freedom;
    center_plane: element1 is a pair of planar faces/planes, element2 one planar face (centred itself) or a pair
    (its middle is centred) between occurrence1's pair; rigid_set: occurrence1 and occurrence2 (one or a list)
    move as one body (no elements). occurrence1 is the reference (keep it grounded); occurrence2 moves and its
    ground is removed first unless unground_second=false (for a subassembly path, its top-level occurrence moves).
    Unsolvable relations, and ones between two fixed parts, are removed again and reported."""
    if action == "list":
        return _call(lambda app: asm_ops.list_relations(app, document, occurrence, units))
    if action == "delete":
        _need(action, index=index)
        return _call(lambda app: asm_ops.delete_relation(app, document, index))
    _need(action, kind=kind, occurrence1=occurrence1)
    return _call(lambda app: asm_ops.add_relation(app, document, kind, occurrence1, element1, occurrence2, element2,
                                                  offset, flip, unground_second, angle_deg, measure_element, units,
                                                  gear_type, gear_ratio, gear_teeth))


@tool("assembly", annotations=RO)
def se_check_interference(occurrences: list[str] | None = None,
                          against: Annotated[Literal["others", "visible", "itself"] | list[str], Field(
                              description='"others" (every other occurrence), "visible" (other visible ones), '
                                          '"itself" (only among the given occurrences) or a list of occurrence '
                                          'names / paths')] = "others",
                          ignore_threads: bool = False, document: str | None = None,
                          units: Units = "mm") -> dict[str, Any]:
    """Check an assembly for interference (parts sharing space). Without occurrences the whole assembly is checked
    (every top-level occurrence against every other; a subassembly counts as one). occurrences and a list in against
    may name parts inside subassemblies by path. Returns the status, the interfering pairs and, for each pair, the
    interference volume and its centre. Changes nothing."""
    return _call(lambda app: asm_ops.check_interference(app, document, occurrences, against, ignore_threads, units))


@tool("assembly", annotations=RO)
def se_measure(occurrence1: OccPath, occurrence2: OccPath, element1: Element | None = None,
               element2: Element | None = None, document: str | None = None,
               units: Units = "mm") -> dict[str, Any]:
    """Minimum distance (clearance) in an assembly between two occurrences (whole parts or subassemblies; parts
    inside subassemblies by path) or faces/planes on them. Returns the distance, the two closest points and their
    delta. Changes nothing."""
    return _call(lambda app: phys_ops.measure(app, document, occurrence1, occurrence2, element1, element2, units))


@tool("assembly", annotations=WRITE)
def se_assembly_pattern(action: Literal["list", "create", "delete"] = "list", name: str | None = None,
                        occurrences: list[str] | None = None,
                        kind: Literal["feature", "duplicate", "along_curve"] = "feature",
                        pattern_occurrence: OccPath | None = None, feature_pattern: str | None = None,
                        reference_feature: str | None = None, from_occurrence: Occ | None = None,
                        to_occurrences: list[str] | None = None,
                        curve: Annotated[list[list[float] | dict[str, Any]] | None, Field(
                            min_length=2, description="along_curve: start point [u, v], then points (straight "
                                                      "segments) and/or arcs {\"arc_to\": [u, v], \"center\": "
                                                      "[u, v], \"clockwise\": false}, on curve_plane (top: "
                                                      "[x, y], front: [x, z], right: [y, z])")] = None,
                        curve_plane: Literal["top", "front", "right"] = "top", curve_offset: float = 0.0,
                        count: Annotated[int | None, Field(
                            description="along_curve: positions including the source")] = None,
                        spacing: float | None = None, rotate: bool = False,
                        document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """List, create or delete assembly patterns (associative copies of occurrences). kind "feature": copy the
    source occurrences to every instance of a part's feature pattern (e.g. a pin in the first hole of a hole
    pattern): pattern_occurrence = the part occurrence holding the pattern, feature_pattern = its name (default:
    the part's only pattern), reference_feature = the patterned feature the sources sit on (default: the pattern's
    first input feature). kind "duplicate": copy the sources, as positioned relative to from_occurrence, onto each
    of to_occurrences (other occurrences of the same part). kind "along_curve": count positions `spacing` apart
    along a curve of lines and arcs in an assembly sketch on curve_plane (offset along its normal: top +Z, front
    -Y, right +X), starting at the curve's first point (the source keeps its place; rotate=true also turns the
    copies with the curve). Delete removes the pattern, its copies and any sketch/plane made for it."""
    return _call(lambda app: asm_ops.assembly_pattern(app, document, action, name, occurrences, kind,
                                                      pattern_occurrence, feature_pattern, reference_feature,
                                                      from_occurrence, to_occurrences, units, curve, curve_plane,
                                                      curve_offset, count, spacing, rotate))


# ================================================================ drawing
ViewName = Annotated[str, Field(description="View name (se_drawing_info) or 1-based index on the sheet")]
SheetSize = Literal["A4", "A4_tall", "A3", "A3_tall", "A2", "A2_tall", "A1", "A1_tall", "A0", "A0_tall",
                    "ANSI_A", "ANSI_A_tall", "ANSI_B", "ANSI_C", "ANSI_D"]
Orientation = Literal["front", "back", "top", "bottom", "right", "left", "iso", "iso_top_front_left",
                      "iso_top_back_right", "iso_top_back_left", "dimetric", "trimetric"]
DvElement = Annotated[str | None, Field(description='Element id from se_list_view_geometry: "line:3", "circle:1", '
                                                    '"arc:2"')]
Vec2 = Annotated[list[float] | None, Field(min_length=2, max_length=2,
                                           description="[x, y] paper mm from the sheet's lower-left corner")]


@tool("drawing", annotations=WRITE)
def se_create_drawing(model: str, views: list[Orientation] | None = None, sheet_size: SheetSize | None = None,
                      scale: float | None = None, template: str | None = None,
                      retrieve_dimensions: bool = False, centerlines: bool = False,
                      units: Units = "mm") -> dict[str, Any]:
    """Create a NEW draft of a saved part/assembly file (absolute path, or the name of an open saved
    document) with standard views. views default ["front", "top", "right", "iso"]: the first principal view is the
    base, other principal views are projected from it (they must be adjacent to it), pictorial views go in free
    corners. Without scale, the largest ISO scale that fits the sheet is used.
    retrieve_dimensions pulls the model's feature dimensions into the principal views; centerlines adds centre
    marks and centre lines to them."""
    return _call(lambda app: draft_ops.create_drawing(app, model, views, sheet_size, scale, template,
                                                      retrieve_dimensions, centerlines, units))


@tool("drawing", annotations=RO)
def se_drawing_info(document: str | None = None, sheet: SheetRef = None, units: Units = "mm") -> dict[str, Any]:
    """Sheets of a draft (size, background, counts of centre marks/lines, balloons, callouts) with their views
    (name, type, orientation, scale, origin and box in paper mm, model size, model file, caption, source view of
    detail/section views, cutting lines) and dimensions (index, type, value, box), plus parts lists and hole
    tables."""
    return _call(lambda app: draft_ops.drawing_info(app, document, sheet, units))


@tool("drawing", annotations=DESTRUCTIVE)
def se_drawing_view(action: Literal["add", "edit", "delete", "update"] = "add",
                    view: Annotated[str | None, Field(
                        description='edit/delete: view name (e.g. "DrawingView 555") or 1-based index')] = None,
                    model: str | None = None, orientation: Orientation | None = None,
                    parent: ViewName | None = None, fold: Literal["up", "down", "left", "right"] | None = None,
                    position: Vec2 = None, scale: float | None = None, detail_center: Vec2 = None,
                    detail_radius: float | None = None,
                    section_line: Annotated[list[list[float]] | None, Field(
                        min_length=2, description="Cutting line on the parent view: [[x, y], [x, y], ...] in "
                                                  "paper mm. Two points: a straight cut, extended across the "
                                                  "whole view. More points: a stepped cut (used as given; the "
                                                  "longest segment sets the viewing direction).")] = None,
                    section_direction: Annotated[Literal["up", "down", "left", "right"] | None, Field(
                        description="Direction of sight on the sheet (the way the cutting-line arrows point). "
                                    "Default: whichever side has room.")] = None,
                    section_type: Annotated[Literal["standard", "aligned", "revolved"], Field(
                        description="aligned (= Solid Edge's revolved): angled segments of a stepped cut are "
                                    "rotated into the plane of the longest; standard projects each "
                                    "straight")] = "standard",
                    section_only: Annotated[bool, Field(
                        description="show only the cut faces, nothing behind the cutting plane")] = False,
                    caption: Annotated[str | None, Field(description="edit: caption text")] = None,
                    show_caption: bool | None = None,
                    broken_out: Annotated[list[list[float]] | None, Field(
                        min_length=2, description="edit: broken-out section region, 2 points = opposite corners "
                                                  "of a rectangle, 3+ = a closed polygon; paper mm")] = None,
                    broken_out_depth: Annotated[float | None, Field(
                        description="edit: how deep the broken-out section cuts, model units from the front of "
                                    "the view")] = None,
                    remove_broken_out: bool = False,
                    force: Annotated[bool, Field(description="update: rebuild all views")] = False,
                    sheet: SheetRef = None, document: str | None = None,
                    units: Units = "mm") -> dict[str, Any]:
    """Drawing views. add: base view = orientation (+ model if the drawing has none yet; default scale = the
    sheet's first view's, or one that fits an empty sheet); projected view = parent + a principal orientation or
    parent + fold; detail view = parent + detail_center + detail_radius (paper mm on the parent; default 2x scale;
    independent, so it can be dimensioned); section view = parent + section_line (+ section_direction), labelled
    A-A, B-B, ... and placed in line with the parent. Without position the view goes next to its parent or into
    free space; warnings: no room, off the sheet. edit: move (centre to position; projected and section views
    stay aligned with their parent), rescale (projected children follow), caption / show_caption, add a
    broken-out section (broken_out + broken_out_depth) or remove_broken_out; returns the view and also_changed
    (views that followed). delete: a view with its dimensions (and a section view's cutting line).
    update: refresh the views after model changes."""
    if action == "add":
        return _call(lambda app: draft_ops.add_view(app, document, sheet, model, orientation, parent, fold, position,
                                                    scale, detail_center, detail_radius, section_line,
                                                    section_direction, units, section_type, section_only))
    if action == "update":
        return _call(lambda app: draft_ops.update_views(app, document, force))
    _need(action, view=view)
    if action == "edit":
        return _call(lambda app: draft_ops.edit_view(app, document, view, sheet, position, scale, caption,
                                                     show_caption, units, broken_out, broken_out_depth,
                                                     remove_broken_out))
    return _call(lambda app: draft_ops.delete_view(app, document, view, sheet))


@tool("drawing", annotations=RO)
def se_list_view_geometry(view: ViewName, kind: Literal["line", "circle", "arc"] | None = None,
                          sheet: SheetRef = None, document: str | None = None, units: Units = "mm",
                          limit: int = 300) -> dict[str, Any]:
    """Lines, circles and arcs of a drawing view with ids for se_dimension: sheet positions (paper mm), model
    lengths/diameters/radii, horizontal/vertical/angled, edge type."""
    return _call(lambda app: draft_ops.view_geometry(app, document, view, sheet, kind, units,
                                                     max(1, min(limit, 3000))))


@tool("drawing", annotations=DESTRUCTIVE)
def se_dimension(action: Literal["add", "delete"] = "add",
                 view: Annotated[str | None, Field(description="add: view name or 1-based index")] = None,
                 kind: Annotated[Literal["overall", "length", "distance", "diameter", "radius", "hole_callout",
                                         "center_mark", "centerlines", "model"] | None, Field(
                     description="add: what to dimension")] = None,
                 element1: Annotated[str | list[str] | None, Field(
                     description='as element2; hole_callout/center_mark: also a list of circle/arc ids')] = None,
                 element2: DvElement = None,
                 orientation: Literal["horizontal", "vertical", "aligned"] | None = None,
                 side: Literal["above", "below", "left", "right"] | None = None, offset: float | None = None,
                 index: Annotated[int | None, Field(description="delete: dimension index on the sheet "
                                                                "(se_drawing_info)")] = None,
                 sheet: SheetRef = None, document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Drawing dimensions and annotations. add: overall = outline width and height of the view; length = a line;
    diameter/radius = a circle or arc; distance = between two elements (line-line, line to a circle/arc centre,
    centre-centre; orientation horizontal/vertical measures along the sheet X/Y, aligned point to point).
    Horizontal/vertical dimensions (line lengths too) go `offset` paper mm (default 10) outside the view on
    `side` (above/below, left/right; default above / left, a length the nearer side); stack several by increasing
    offset. hole_callout: callouts (diameter, counterbore, depth) on hole circles (element1, one or a list, or every hole in the view). center_mark:
    centre marks on given circles/arcs. centerlines: centre marks on all circles/arcs and centre lines on cylinders
    seen from the side. model: retrieve the model's own feature dimensions. Values are in model units.
    delete: a dimension by index."""
    if action == "delete":
        _need(action, index=index)
        return _call(lambda app: draft_ops.delete_dimension(app, document, index, sheet))
    _need(action, view=view, kind=kind)
    return _call(lambda app: draft_ops.add_dimension(app, document, view, kind, element1, element2, offset, sheet,
                                                     units, orientation, side))


@tool("drawing", annotations=WRITE)
def se_parts_list(view: ViewName | None = None, action: Literal["add", "edit", "balloons", "delete"] = "add",
                  balloons: bool = True,
                  position: Annotated[list[float] | None, Field(
                      min_length=2, max_length=2,
                      description="[x, y] paper mm of the table's lower-right corner (default: on top of the "
                                  "title block, against the right border)")] = None,
                  index: Annotated[int | None, Field(
                      description="edit/balloons/delete: parts list index (se_drawing_info; default the only one)")
                  ] = None,
                  saved_settings: Annotated[str | None, Field(
                      description='add: a saved parts-list setup of the template, e.g. "ISO", "Exploded" '
                                  '(an unknown name lists them)')] = None,
                  columns: Annotated[list[str] | None, Field(
                      description="add/edit: the column headers to show (the others are hidden)")] = None,
                  item_start: int | None = None, item_increment: int | None = None,
                  sheet: SheetRef = None, document: str | None = None) -> dict[str, Any]:
    """Parts list (bill of materials) for the assembly (or part) shown in a view, with item-number balloons on that
    view (balloons=true, around the view). Returns the table rows, in assembly order. edit: change the shown columns, item
    numbering (item_start, item_increment) or position of an existing list. balloons: add item-number balloons for
    an existing list on another view. delete: remove a parts list by index (its balloons stay)."""
    return _call(lambda app: draft_ops.parts_list(app, document, action, view, sheet, balloons, position, index,
                                                  saved_settings, columns, item_start, item_increment))


@tool("drawing", annotations=WRITE)
def se_hole_table(view: ViewName | None = None, action: Literal["add", "delete"] = "add",
                  holes: Annotated[list[str] | None, Field(
                      description='Circle ids to list ("circle:3", se_list_view_geometry); default every hole '
                                  "in the view")] = None,
                  origin: Annotated[str | None, Field(
                      description="X/Y origin: a circle/arc id (its centre) or a line id (its end nearest the "
                                  "lower-left); default the view's lower-left corner (if rounded: "
                                  "nearest line end, see origin_offset_mm)")] = None,
                  position: Annotated[list[float] | None, Field(
                      min_length=2, max_length=2,
                      description="[x, y] paper mm of the table's lower-right corner (default: a free spot "
                                  "above the title block)")] = None,
                  saved_settings: Annotated[str | None, Field(
                      description='saved hole-table setup, default "ISO" (an unknown name lists them)')] = None,
                  index: Annotated[int | None, Field(description="delete: hole table index (se_drawing_info)")] = None,
                  sheet: SheetRef = None, document: str | None = None) -> dict[str, Any]:
    """Hole table for a view of a part: each hole tagged on the view (1.1, 1.2, ...) with its X/Y from the origin
    and size in a table placed clear of the views. Returns the rows. delete: by index."""
    return _call(lambda app: draft_ops.hole_table(app, document, action, view, sheet, holes, origin, position,
                                                  saved_settings, index))


@tool("drawing", annotations=WRITE)
def se_sheet(action: Literal["add", "edit"], sheet: SheetRef = None, name: str | None = None,
             size: SheetSize | None = None, activate: bool | None = None,
             document: str | None = None) -> dict[str, Any]:
    """Add a working sheet (optional name/size), or edit one (resize, rename, activate). The template's matching
    background (border + title block, e.g. "A3-Sheet") is applied when resizing. activate defaults to true for
    add, false for edit."""
    if action == "add":
        return _call(lambda app: draft_ops.add_sheet(app, document, name, size, activate is not False))
    return _call(lambda app: draft_ops.set_sheet(app, document, sheet, size, name, bool(activate)))


# ================================================================ compact schemas
def _strip_titles(schema: Any) -> Any:
    """Drop pydantic's generated "title" keys (field-name echoes) from a JSON schema, recursively."""
    if isinstance(schema, list):
        return [_strip_titles(s) for s in schema]
    if not isinstance(schema, dict):
        return schema
    out = {}
    for k, v in schema.items():
        if k == "title" and isinstance(v, str):
            continue
        if k in ("properties", "$defs", "definitions") and isinstance(v, dict):
            out[k] = {name: _strip_titles(s) for name, s in v.items()}
        else:
            out[k] = _strip_titles(v)
    return out


def compact_input_schema(schema: dict[str, Any]) -> dict[str, Any]:
    """Advertise optional arguments as their plain type: `anyOf [X, null]` with default null becomes X and the
    null default is dropped (omitting an argument means null; the server still accepts an explicit null)."""
    schema = _strip_titles(schema)
    for name, prop in schema.get("properties", {}).items():
        if "default" in prop and prop["default"] is None:
            del prop["default"]
            members = prop.get("anyOf")
            if isinstance(members, list):
                rest = [m for m in members if m != {"type": "null"}]
                if len(rest) == 1 and isinstance(rest[0], dict):
                    del prop["anyOf"]
                    schema["properties"][name] = {**rest[0], **prop}
                elif len(rest) < len(members):
                    prop["anyOf"] = rest
    return schema


def _compact_schemas() -> None:
    for t in getattr(getattr(mcp, "_tool_manager", None), "_tools", {}).values():
        t.parameters = compact_input_schema(t.parameters)
        meta = t.fn_metadata
        if getattr(meta, "output_schema", None):
            meta.output_schema = _strip_titles(meta.output_schema)


_compact_schemas()


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    mcp.run("stdio")


if __name__ == "__main__":
    main()
