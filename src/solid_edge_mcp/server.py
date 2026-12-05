"""Solid Edge MCP server (stdio)."""
from __future__ import annotations

import json
import logging
from typing import Annotated, Any, Literal

from mcp.server.mcpserver import Image, MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp_types import TextContent, ToolAnnotations
from pydantic import Field

from solid_edge_mcp import api_docs, asm_ops, doc_ops, draft_ops, feature_ops, inspect_ops as ops, model_ops
from solid_edge_mcp import phys_ops
from solid_edge_mcp.com_worker import SolidEdgeNotRunning, get_worker

log = logging.getLogger("solid_edge_mcp")

INSTRUCTIONS = """\
Drives Siemens Solid Edge (2026) on this Windows machine through its COM API, attached to the user's running session.

Conventions:
- Read tools report SI "database units" (meters, radians, kg) plus formatted values in the document's display units.
- Modelling tools take lengths in `units` (default "mm") and angles in degrees.
- Collections are 1-based. `document` arguments accept a document name ("Part2", "bracket.par"), a full path, or a
  1-based index; omit for the active document.
- Use se_api_search / se_api_describe to look up the COM API before exploring objects with se_inspect or writing
  se_run_python code.

Modelling (part documents, ordered features):
- Sketches are drawn in a plane's 2D (u, v) coordinates: top/xy -> (X, Y), front/xz -> (X, Z), right/yz -> (Y, Z).
  Plane normals (= "normal" direction): top +Z, front -Y, right +X. `offset` sketches on a parallel plane.
- To start a feature on the existing body, sketch on a planar face: plane "face:+z" (outermost face pointing +Z;
  also -z, +x, -x, +y, -y) or "face:<id>" (se_list_faces). Coordinates stay model coordinates (top/bottom [x, y],
  front/back [x, z], left/right [y, z]); the face normal points out of the body; the sketch follows the face later.
- Each feature tool sketches and builds the feature in one atomic step; failures are rolled back and explained.
- Sketched rectangles, circles and slots get driving dimensions (returned as sketch_dimensions); give a shape a
  "name" for readable variables (plate_width, plate_x, ...) and resize later with se_set_variable.
- Holes (se_hole), patterns (se_pattern) and mirror copies (se_mirror) reference features by name.
- Check results with se_screenshot (returns an image) and the returned body volume / bounding box.

Assemblies:
- se_place_part adds a part file; se_list_faces gives face ids (with normals/axes in assembly coordinates);
  se_add_relation mates/aligns planar faces or reference planes, aligns cylinder axes, sets angles or makes faces
  tangent. occurrence1 is the reference, occurrence2 moves (its ground is removed automatically). Parts inside
  subassemblies are addressed by path "sub.asm:1/plate.par:1". Rotations are degrees about the fixed assembly X,
  then Y, then Z axes.
- se_check_interference finds parts sharing space (pairs, volumes); se_measure gives the clearance between
  occurrences or faces; se_assembly_pattern copies occurrences along a part's feature pattern or onto other
  occurrences of a part.
- se_physical_properties: mass, centre of gravity, inertia of parts/assemblies; sets a part's material.

Drafts (drawings):
- se_create_drawing makes a new draft of a saved part/assembly with standard views laid out and scaled to fit the
  sheet (the projection angle follows the template). Positions on a sheet are paper millimetres from the sheet's
  lower-left corner; lengths/radii are model units. Get element ids with se_list_view_geometry, then dimension
  with se_add_dimension (kind "overall" adds the outline width and height; "centerlines" adds centre marks/lines).
  Section views: se_add_drawing_view with parent + section_line (paper mm). Assembly drawings: se_parts_list adds
  the parts list and balloons. Title-block fields come from file properties (se_set_properties: Title, Author,
  Document Number, Revision, ...). Check with se_screenshot and export with se_export (.pdf/.dxf/.dwg).

Safety: the user's own open documents may hold unsaved work. Create new documents for experiments
(se_new_document), and only modify, save or close the user's documents when they ask for it.
"""

mcp = MCPServer("solid-edge", instructions=INSTRUCTIONS, version="0.9.0")
WRITE = ToolAnnotations(read_only_hint=False, destructive_hint=False, idempotent_hint=False, open_world_hint=False)
DESTRUCTIVE = ToolAnnotations(read_only_hint=False, destructive_hint=True, idempotent_hint=False,
                              open_world_hint=False)
RO = ToolAnnotations(read_only_hint=True, destructive_hint=False, idempotent_hint=True, open_world_hint=False)
DOCS = ToolAnnotations(read_only_hint=True, destructive_hint=False, idempotent_hint=True, open_world_hint=False)


def _error_text(e: BaseException) -> str:
    """Readable message for the model; pywin32 com_error tuples become 'COM error 0x...: text: detail'."""
    if isinstance(e, SolidEdgeNotRunning):
        return str(e)
    args = getattr(e, "args", ())
    if len(args) >= 3 and isinstance(args[0], int):
        hr, text, excep = args[0], args[1], args[2]
        detail = ""
        if isinstance(excep, tuple) and len(excep) > 2 and excep[2]:
            detail = f": {excep[2]}"
        return f"COM error {hr & 0xFFFFFFFF:#010x} {text}{detail}"
    return f"{type(e).__name__}: {e}"


def _call(fn) -> Any:
    # Local single-user server: report every failure's reason to the model as a ToolError
    # (MCPServer hides the text of any other exception type).
    try:
        return get_worker().call(fn)
    except Exception as e:  # noqa: BLE001
        log.debug("tool failed", exc_info=True)
        raise ToolError(_error_text(e)) from e


# ---------------------------------------------------------------- session
@mcp.tool(annotations=RO)
def se_status() -> dict[str, Any]:
    """Solid Edge version, active environment and the list of open documents (name, path, type, dirty flag)."""
    return _call(ops.status)


@mcp.tool(annotations=ToolAnnotations(read_only_hint=False, destructive_hint=False, idempotent_hint=True,
                                      open_world_hint=False))
def se_connect(start: bool = False) -> dict[str, Any]:
    """Connect to the running Solid Edge. With start=true, launch Solid Edge if it is not running."""
    try:
        return get_worker().connect(start_if_needed=start)
    except Exception as e:  # noqa: BLE001
        raise ToolError(_error_text(e)) from e


# ---------------------------------------------------------------- documents
@mcp.tool(annotations=RO)
def se_document_info(document: str | None = None) -> dict[str, Any]:
    """Summary of a document: type, path, dirty/read-only, and type-specific counts (features, volume for parts;
    occurrences/relations for assemblies; sheets and model links for drafts)."""
    return _call(lambda app: ops.document_info(app, document))


@mcp.tool(annotations=RO)
def se_feature_tree(document: str | None = None, include_ref_planes: bool = False) -> dict[str, Any]:
    """Features of a part/sheet-metal document in PathFinder order with type, status, suppression and
    ordered/synchronous mode."""
    return _call(lambda app: ops.feature_tree(app, document, include_ref_planes))


@mcp.tool(annotations=RO)
def se_variables(document: str | None = None, pattern: str = "*",
                 kind: Literal["both", "dimensions", "variables"] = "both") -> dict[str, Any]:
    """Variable table: dimensions and user variables matching a wildcard pattern, with SI value, display value,
    formula and units."""
    return _call(lambda app: ops.variables(app, document, pattern, kind))


@mcp.tool(annotations=RO)
def se_properties(document: str | None = None, property_set: str | None = None,
                  include_empty: bool = False) -> dict[str, Any]:
    """File properties grouped by property set (SummaryInformation, ProjectInformation, Custom, ...)."""
    return _call(lambda app: ops.properties(app, document, property_set, include_empty))


@mcp.tool(annotations=WRITE)
def se_set_properties(properties: Annotated[dict[str, str | int | float | bool | None], Field(
        description='{name: value}, e.g. {"Title": "Bracket", "Author": "J. Smith", "Document Number": "DWG-001", '
                    '"Revision": "B", "Material Note": "S235"}. Standard names (Title, Subject, Author, Keywords, '
                    'Comments, Document Number, Revision, Project Name, Category, Manager, Company, ...) go to '
                    'their set; other names are custom properties (null deletes one). "Set/Name" picks a set.')],
                      document: str | None = None) -> dict[str, Any]:
    """Set file properties (summary, project and custom) of an open document. Drawing title blocks show them via
    property text. The change is made in the open document only: save it to keep it."""
    return _call(lambda app: doc_ops.set_properties(app, document, properties))


@mcp.tool(annotations=RO)
def se_part_geometry(document: str | None = None) -> dict[str, Any]:
    """Per design body: bounding box, size, volume, face/edge counts and stored physical properties."""
    return _call(lambda app: ops.part_geometry(app, document))


@mcp.tool(annotations=RO)
def se_assembly_occurrences(document: str | None = None, max_depth: int = 1, limit: int = 500) -> dict[str, Any]:
    """Assembly component tree: occurrence name, file, transform, BOM flags; recurse into subassemblies up to
    max_depth."""
    return _call(lambda app: ops.occurrences(app, document, max_depth, limit))


@mcp.tool(annotations=RO)
def se_selection() -> dict[str, Any]:
    """Objects currently selected in the active Solid Edge window."""
    return _call(ops.selection)


@mcp.tool(annotations=RO)
def se_inspect(path: str, snapshot: bool = True) -> dict[str, Any]:
    """Read-only object explorer. Evaluates a dotted path from the Application object, e.g.
    "ActiveDocument.Models.Item(1).Body", "Documents.Item(1).RefPlanes.Item(2).Name",
    "ActiveDocument.Models.Item(1).Body.GetRange()". Objects are returned as a snapshot of their scalar properties
    (enums shown by name) plus the first items of collections. Only Item(...), Get*(...), Query(...) and
    properties that take arguments may be called."""
    return _call(lambda app: ops.inspect_path(app, path, snapshot))


# ---------------------------------------------------------------- API documentation
@mcp.tool(annotations=DOCS)
def se_api_search(query: str, kind: Literal["type", "member", "enum_value"] | None = None,
                  library: str | None = None, limit: int = 25) -> list[dict[str, Any]]:
    """Search the Solid Edge 2026 COM API (types, members, enum values) by name/description words,
    e.g. "extrude finite", "occurrence transform", "igSymmetric". Returns signatures."""
    return api_docs.search(query, kind, library, max(1, min(limit, 100)))


@mcp.tool(annotations=DOCS)
def se_api_describe(name: str, include_example: bool = True) -> dict[str, Any]:
    """Full documentation for 'Type', 'Type.Member' or an enum value name: signature, parameter enum values, and
    the SDK help text (remarks + VB.NET/C# example) when available."""
    return api_docs.describe(name, include_example)


# ---------------------------------------------------------------- document lifecycle
@mcp.tool(annotations=WRITE)
def se_new_document(kind: Literal["part", "sheet_metal", "assembly", "draft"] = "part",
                    template: str | None = None) -> dict[str, Any]:
    """Create a new document (default template unless a template path is given); it becomes the active document."""
    return _call(lambda app: doc_ops.new_document(app, kind, template))


@mcp.tool(annotations=WRITE)
def se_open_document(path: str) -> dict[str, Any]:
    """Open a Solid Edge file (.par .psm .asm .dft .pwd) by absolute path."""
    return _call(lambda app: doc_ops.open_document(app, path))


@mcp.tool(annotations=WRITE)
def se_activate_document(document: str) -> dict[str, Any]:
    """Bring an open document's window to the front."""
    return _call(lambda app: doc_ops.activate_document(app, document))


@mcp.tool(annotations=DESTRUCTIVE)
def se_save_document(document: str | None = None, path: str | None = None, overwrite: bool = False) -> dict[str, Any]:
    """Save a document. Without path: save in place (document must have been saved before). With an absolute path:
    Save As in the native format (.par/.psm/.asm/.dft); refuses to replace an existing file unless overwrite=true."""
    return _call(lambda app: doc_ops.save_document(app, document, path, overwrite))


@mcp.tool(annotations=WRITE)
def se_export(path: str, document: str | None = None, overwrite: bool = False) -> dict[str, Any]:
    """Export a copy to another format chosen by the extension of the absolute path: .stp/.step .igs .x_t .x_b .jt
    .stl .sat .3mf .obj (models), .pdf .dxf .dwg (drafts), .png/.jpg/.bmp/.tif. The document itself is unchanged."""
    return _call(lambda app: doc_ops.export_document(app, document, path, overwrite))


@mcp.tool(annotations=DESTRUCTIVE)
def se_close_document(document: str | None = None, save: bool = False,
                      discard_changes: bool = False) -> dict[str, Any]:
    """Close a document. Refuses if it has unsaved changes unless save=true or discard_changes=true."""
    return _call(lambda app: doc_ops.close_document(app, document, save, discard_changes))


# ---------------------------------------------------------------- part modelling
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
Units = Literal["mm", "cm", "m", "in"]


@mcp.tool(annotations=WRITE)
def se_extrude(shapes: Shapes, distance: float | None = None, plane: Plane = "top", offset: float = 0.0,
               direction: Literal["normal", "reverse", "symmetric"] | None = None,
               operation: Literal["add", "cut"] = "add", through_all: bool = False,
               document: str | None = None, units: Units = "mm", constrain: bool = True) -> dict[str, Any]:
    """Sketch closed shapes on a plane and extrude them: add material (protrusion; the first feature of an empty
    part becomes the base body) or cut it (cutout; through_all=true cuts through the whole body). offset moves the
    sketch to a parallel plane at that distance along the plane normal. direction "normal" extrudes along the plane
    normal, "reverse" against it, "symmetric" both ways (distance is the total); default "normal", except cuts on a
    face, which default into the body.
    Faces (plane "face:+z" / "face:<id>"): the normal points out of the body (offset > 0 = away from it). On a face
    parallel to a base plane, sketch coordinates are model coordinates like that base plane's (top/bottom [x, y],
    front/back [x, z], left/right [y, z]); on other faces the result reports the axes used. The sketch is attached
    to the face, so it follows later model changes.
    constrain (default true) gives rectangles, circles and slots driving dimensions (size + position from the base
    planes) and keeps their lines horizontal/vertical, so the part can be resized later with se_set_variable on
    the returned sketch_dimensions (polygons and paths are not dimensioned). Returns feature name, sketch plane
    axes, sketch_dimensions and the new body volume/bounding box."""
    return _call(lambda app: model_ops.extrude(app, document, shapes, plane, offset, distance, direction, operation,
                                               through_all, units, constrain))


@mcp.tool(annotations=WRITE)
def se_revolve(shapes: Shapes,
               axis: Annotated[list[list[float]], Field(description="Axis line [[u1,v1],[u2,v2]] in the sketch plane, "
                                                                     "outside the profile")],
               plane: Plane = "front", offset: float = 0.0, angle_deg: float = 360.0,
               direction: Literal["normal", "reverse", "symmetric"] = "normal",
               operation: Literal["add", "cut"] = "add", document: str | None = None,
               units: Units = "mm", constrain: bool = True) -> dict[str, Any]:
    """Sketch closed shapes on a plane and revolve them about an axis line drawn in the same sketch (add material or
    cut). E.g. a shaft: plane "front", rectangle from [0,0] width 50 height 10, axis [[0,0],[50,0]] (about X).
    constrain: driving sketch dimensions as in se_extrude."""
    return _call(lambda app: model_ops.revolve(app, document, shapes, axis, plane, offset, angle_deg, direction,
                                               operation, units, constrain))


EdgeIds = Annotated[list[int] | None, Field(description="ids from se_list_edges (same feature argument)")]
Box = Annotated[list[list[float]] | None, Field(description="[[xmin,ymin,zmin],[xmax,ymax,zmax]] in units; keeps "
                                                           "edges lying entirely inside")]


@mcp.tool(annotations=RO)
def se_list_edges(document: str | None = None, feature: str | None = None,
                  geometry: Literal["line", "circle", "ellipse", "bsplinecurve"] | None = None,
                  parallel_to: Literal["x", "y", "z"] | None = None, within_box: Box = None,
                  units: Units = "mm", limit: int = 200) -> dict[str, Any]:
    """Edges of the part body (or of one feature) with ids, geometry type, end points and circle centers/radii,
    optionally filtered. Use it to pick edges for se_round / se_chamfer."""
    return _call(lambda app: model_ops.list_edges(app, document, feature, geometry, parallel_to, within_box, units,
                                                  max(1, min(limit, 2000))))


@mcp.tool(annotations=WRITE)
def se_round(radius: float, edge_ids: EdgeIds = None, feature: str | None = None,
             geometry: Literal["line", "circle", "ellipse", "bsplinecurve"] | None = None,
             parallel_to: Literal["x", "y", "z"] | None = None, within_box: Box = None,
             document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Constant-radius round (fillet) on the edges selected by edge_ids and/or filters (feature, geometry,
    parallel_to, within_box). Example: all vertical edges -> parallel_to="z"."""
    return _call(lambda app: model_ops.round_edges(app, document, radius, feature=feature, geometry=geometry,
                                                   parallel_to=parallel_to, within_box=within_box,
                                                   edge_ids=edge_ids, units=units))


@mcp.tool(annotations=WRITE)
def se_chamfer(setback: float, edge_ids: EdgeIds = None, feature: str | None = None,
               geometry: Literal["line", "circle", "ellipse", "bsplinecurve"] | None = None,
               parallel_to: Literal["x", "y", "z"] | None = None, within_box: Box = None,
               document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Equal-setback 45-degree chamfer on the edges selected like se_round."""
    return _call(lambda app: model_ops.chamfer_edges(app, document, setback, feature=feature, geometry=geometry,
                                                     parallel_to=parallel_to, within_box=within_box,
                                                     edge_ids=edge_ids, units=units))


UV = Annotated[list[float], Field(min_length=2, max_length=2, description="[u, v] in sketch-plane coordinates")]
FeatureNames = Annotated[list[str], Field(min_length=1, description="Feature names from se_feature_tree, e.g. "
                                                                     '["Hole_1"]')]


@mcp.tool(annotations=WRITE)
def se_hole(positions: list[UV], diameter: float | None = None, plane: Plane = "top", offset: float = 0.0,
            depth: float | None = None, direction: Literal["auto", "normal", "reverse"] = "auto",
            kind: Literal["simple", "counterbore", "countersink"] = "simple",
            counterbore_diameter: float | None = None, counterbore_depth: float | None = None,
            countersink_diameter: float | None = None, countersink_angle: float = 90.0,
            drill_point_angle: float | None = None, thread: str | None = None,
            thread_standard: str = "ISO Metric", thread_depth: float | None = None,
            document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Hole feature at one or more [u, v] positions on a sketch plane (same coordinates as se_extrude), typically
    a face: plane "face:+z" drills into the top of the body. depth omitted = through all;
    drill_point_angle (e.g. 118) gives finite holes a conical bottom. kind counterbore / countersink need their
    diameters (+ counterbore_depth / countersink_angle in degrees). thread (e.g. "M8", simple holes only) makes a
    threaded hole from the thread_standard table, tap drill sized automatically, threaded full depth unless
    thread_depth is given. direction auto drills into the body (tries against the plane normal first)."""
    return _call(lambda app: feature_ops.hole(app, document, positions, diameter, plane, offset, depth, direction,
                                              kind, counterbore_diameter, counterbore_depth, countersink_diameter,
                                              countersink_angle, drill_point_angle, thread, thread_standard,
                                              thread_depth, units))


@mcp.tool(annotations=WRITE)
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


@mcp.tool(annotations=WRITE)
def se_mirror(features: FeatureNames, plane: Plane = "right", offset: float = 0.0, document: str | None = None,
              units: Units = "mm") -> dict[str, Any]:
    """Mirror features about a plane (offset = parallel plane at that distance, e.g. plane "right", offset 60
    mirrors about x = 60)."""
    return _call(lambda app: feature_ops.mirror(app, document, features, plane, offset, units))


@mcp.tool(annotations=WRITE)
def se_set_variable(name: str, value: str, create: bool = False, document: str | None = None) -> dict[str, Any]:
    """Change a dimension or user variable (names from se_variables, e.g. "ExtrudedProtrusion_1_FiniteDepth").
    value is a formula/expression with units, e.g. "25 mm", "30 deg", "Width/2 + 5 mm". create=true adds a new
    user variable. The model recomputes; the new body size is returned for parts."""
    return _call(lambda app: model_ops.set_variable(app, document, name, value, create))


@mcp.tool(annotations=DESTRUCTIVE)
def se_delete_feature(name: str, document: str | None = None) -> dict[str, Any]:
    """Delete a feature by name (see se_feature_tree). Dependent features may fail afterwards."""
    return _call(lambda app: model_ops.delete_feature(app, document, name))


@mcp.tool(annotations=WRITE)
def se_suppress_feature(name: str, suppress: bool = True, document: str | None = None) -> dict[str, Any]:
    """Suppress (or unsuppress with suppress=false) a feature by name."""
    return _call(lambda app: model_ops.suppress_feature(app, document, name, suppress))


# ---------------------------------------------------------------- assemblies
Occ = Annotated[str, Field(description='occurrence name as listed by se_assembly_occurrences (e.g. "pin.par:2"), '
                                       'a file name ("pin" = its first occurrence) or a 1-based index')]
OccPath = Annotated[str, Field(description='occurrence name (e.g. "pin.par:2"), file name or 1-based index; a part '
                                           'inside a subassembly is a path "sub.asm:1/plate.par:1"')]
Element = Annotated[dict[str, Any] | str, Field(description='{"face": <id from se_list_faces>} or {"plane": '
                                                            '"top|front|right|<ref plane name>"}; also "face:12", '
                                                            '"plane:top"')]
Vec3 = Annotated[list[float] | None, Field(description="[x, y, z]")]


@mcp.tool(annotations=WRITE)
def se_place_part(path: str, position: Vec3 = None, rotation_deg: Vec3 = None, grounded: bool | None = None,
                  document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Place a part/subassembly file (absolute path) into an assembly at a position and rotation (degrees about
    fixed X, then Y, then Z). grounded defaults to true for the first occurrence and false afterwards."""
    return _call(lambda app: asm_ops.place_part(app, document, path, position, rotation_deg, grounded, units))


@mcp.tool(annotations=WRITE)
def se_move_occurrence(occurrence: Occ, position: Vec3 = None, rotation_deg: Vec3 = None, translate: Vec3 = None,
                       document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Set an occurrence's absolute position/rotation, or move it by translate. Relations may override it."""
    return _call(lambda app: asm_ops.move_occurrence(app, document, occurrence, position, rotation_deg, translate,
                                                     units))


@mcp.tool(annotations=WRITE)
def se_ground_occurrence(occurrence: Occ, grounded: bool = True, document: str | None = None) -> dict[str, Any]:
    """Ground (fix in place) or unground an occurrence."""
    return _call(lambda app: asm_ops.ground_occurrence(app, document, occurrence, grounded))


@mcp.tool(annotations=DESTRUCTIVE)
def se_delete_occurrence(occurrence: Occ, document: str | None = None) -> dict[str, Any]:
    """Remove an occurrence (and its relations) from the assembly. The part file is not deleted."""
    return _call(lambda app: asm_ops.delete_occurrence(app, document, occurrence))


@mcp.tool(annotations=RO)
def se_list_faces(document: str | None = None, occurrence: OccPath | None = None,
                  geometry: Literal["plane", "cylinder", "cone", "sphere", "torus", "bsplinesurface"] | None = None,
                  normal: Vec3 = None, radius: float | None = None, units: Units = "mm",
                  limit: int = 200) -> dict[str, Any]:
    """Faces of a part, or of an assembly occurrence (then in top-level assembly coordinates; parts inside
    subassemblies by path "sub.asm:1/plate.par:1"): id, geometry, area, center,
    outward normal + plane offset for planes, axis/radius for cylinders and cones. Filter by geometry, outward
    normal direction (e.g. [0,0,1] = faces pointing +Z) or radius. In a part, a planar face id can be used as a
    sketch plane: plane "face:<id>" in se_extrude / se_revolve / se_hole / se_mirror."""
    return _call(lambda app: asm_ops.list_faces(app, document, occurrence, geometry, normal, radius, units,
                                                max(1, min(limit, 2000))))


@mcp.tool(annotations=RO)
def se_list_relations(document: str | None = None, occurrence: Occ | None = None,
                      units: Units = "mm") -> dict[str, Any]:
    """Assembly relations (ground, mate/align = Planar, Axial, ...) with their occurrences, offsets and solve
    status; optionally only those of one occurrence."""
    return _call(lambda app: asm_ops.list_relations(app, document, occurrence, units))


@mcp.tool(annotations=WRITE)
def se_add_relation(kind: Literal["mate", "align", "axial", "angle", "tangent", "gear", "center_plane",
                                  "rigid_set"], occurrence1: OccPath,
                    element1: Element | list[Element] | None = None,
                    occurrence2: Annotated[str | list[str] | None, Field(
                        description='occurrence name / path (e.g. "pin.par:2", "sub.asm:1/plate.par:1"); rigid_set '
                                    "also takes a list")] = None,
                    element2: Element | list[Element] | None = None, offset: float = 0.0,
                    flip: bool = False, angle_deg: float | None = None, measure_element: Element | None = None,
                    gear_type: Literal["rotary", "rack", "linear"] = "rotary",
                    gear_ratio: Annotated[list[float] | None, Field(
                        min_length=2, max_length=2, description="gear: turns of occurrence1 : turns of occurrence2 "
                                                                "(default [1, 1])")] = None,
                    gear_teeth: Annotated[list[float] | None, Field(
                        min_length=2, max_length=2, description="gear: tooth counts [occurrence1, occurrence2] "
                                                                "instead of gear_ratio")] = None,
                    unground_second: bool = True, document: str | None = None,
                    units: Units = "mm") -> dict[str, Any]:
    """Add an assembly relation. mate: planar faces/planes face each other (offset = gap); align: coplanar, same
    direction; axial: cylinder/cone axes coincide (flip reverses the axis direction); angle: angle_deg between two
    planar faces/planes, measured about measure_element (a plane on occurrence1 perpendicular to both; default: the
    fitting base plane), flip measures the other way round; tangent: a cylinder/cone/sphere face touches a face
    (offset = gap, flip = other side); gear: couples the motion of two cylinder faces (gear_type rotary-rotary,
    rack = rotary-linear, linear-linear) by gear_ratio or gear_teeth - both parts need that freedom (e.g. axial
    relations only); center_plane: element1 is a pair of planar faces/planes, element2 one planar face (centred
    itself) or a pair (the middle of the pair is centred) between occurrence1's pair; rigid_set: occurrence1 and occurrence2 (one or a list) move as one body (no
    elements). occurrence1 is the reference (keep it grounded), occurrence2 moves; its ground is removed first unless
    unground_second=false. Faces of parts inside subassemblies are addressed by path ("sub.asm:1/plate.par:1"); the
    top-level occurrence of occurrence2's path is what moves. Unsolvable relations are removed again and reported."""
    return _call(lambda app: asm_ops.add_relation(app, document, kind, occurrence1, element1, occurrence2, element2,
                                                  offset, flip, unground_second, angle_deg, measure_element, units,
                                                  gear_type, gear_ratio, gear_teeth))


@mcp.tool(annotations=RO)
def se_check_interference(occurrences: list[str] | None = None,
                          against: Annotated[Literal["others", "visible", "itself"] | list[str], Field(
                              description='"others" (every other occurrence), "visible" (other visible ones), '
                                          '"itself" (only among the given occurrences) or a list of occurrence '
                                          'names / paths')] = "others",
                          ignore_threads: bool = False, document: str | None = None,
                          units: Units = "mm") -> dict[str, Any]:
    """Check an assembly for interference (parts sharing space). Without occurrences the whole assembly is checked
    (every top-level occurrence against every other; a subassembly counts as one). occurrences and a list in against
    may name parts inside subassemblies by path ("sub.asm:1/pin.par:1"). Returns the status, the interfering pairs
    and, for each pair, the interference volume and its centre. Changes nothing."""
    return _call(lambda app: asm_ops.check_interference(app, document, occurrences, against, ignore_threads, units))


@mcp.tool(annotations=WRITE)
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
    source occurrences to every instance of a part's feature pattern (e.g. a pin placed in the first hole of a hole
    pattern made with se_pattern): pattern_occurrence = the part occurrence holding the pattern, feature_pattern =
    its name (default: the part's only pattern), reference_feature = the patterned feature the sources sit on
    (default: the pattern's first input feature). kind "duplicate": copy the sources, as positioned relative to
    from_occurrence, onto each of to_occurrences (other occurrences of the same part). kind "along_curve": count
    positions `spacing` apart along a curve of lines and arcs drawn in an assembly sketch on curve_plane (offset
    along its normal: top +Z, front -Y, right +X), starting at the curve's first point (the source keeps its place; copies are moved
    by the distance along the curve; rotate=true also turns them with the curve). Delete removes the pattern, its
    copies and the sketch (and offset plane) made for an along_curve pattern."""
    return _call(lambda app: asm_ops.assembly_pattern(app, document, action, name, occurrences, kind,
                                                      pattern_occurrence, feature_pattern, reference_feature,
                                                      from_occurrence, to_occurrences, units, curve, curve_plane,
                                                      curve_offset, count, spacing, rotate))


@mcp.tool(annotations=DESTRUCTIVE)
def se_delete_relation(index: int, document: str | None = None) -> dict[str, Any]:
    """Delete an assembly relation by its index from se_list_relations."""
    return _call(lambda app: asm_ops.delete_relation(app, document, index))


@mcp.tool(annotations=RO)
def se_measure(occurrence1: OccPath, occurrence2: OccPath, element1: Element | None = None,
               element2: Element | None = None, document: str | None = None,
               units: Units = "mm") -> dict[str, Any]:
    """Minimum distance (clearance) in an assembly between two occurrences (whole parts or subassemblies; parts
    inside subassemblies by path) or faces/planes on them (element = {"face": id} from se_list_faces or
    {"plane": "top"}). Returns the distance, the two closest points and their delta. Changes nothing."""
    return _call(lambda app: phys_ops.measure(app, document, occurrence1, occurrence2, element1, element2, units))


@mcp.tool(annotations=WRITE)
def se_physical_properties(document: str | None = None, material: str | None = None, library: str | None = None,
                           density: float | None = None, list_materials: str | None = None,
                           units: Units = "mm") -> dict[str, Any]:
    """Mass, volume, area, centre of gravity and moments of inertia of a part or assembly (mass in kg, inertia in
    kg*m^2, lengths in units). For a part, material (a name from Solid Edge's material libraries, e.g. "Steel",
    "Aluminum, 6061-T6"; library optional) or density (kg/m^3) is stored in the part first (save it to keep it).
    Assemblies sum their parts and list parts without a density. list_materials="<text>" (or "" for all) only
    lists matching library materials."""
    if list_materials is not None:
        return _call(lambda app: phys_ops.list_materials(app, list_materials))
    return _call(lambda app: phys_ops.physical_properties(app, document, material, library, density,
                                                          units=units))


# ---------------------------------------------------------------- drafts
ViewName = Annotated[str, Field(description='Drawing view name from se_drawing_info (e.g. "DrawingView 555") or '
                                            "its 1-based index on the sheet")]
SheetRef = Annotated[str | None, Field(description="Sheet name or 1-based index; default the active sheet")]
SheetSize = Literal["A4", "A4_tall", "A3", "A3_tall", "A2", "A2_tall", "A1", "A1_tall", "A0", "A0_tall",
                    "ANSI_A", "ANSI_A_tall", "ANSI_B", "ANSI_C", "ANSI_D"]
Orientation = Literal["front", "back", "top", "bottom", "right", "left", "iso", "iso_top_front_left",
                      "iso_top_back_right", "iso_top_back_left", "dimetric", "trimetric"]
DvElement = Annotated[str | None, Field(description='Element id from se_list_view_geometry: "line:3", "circle:1", '
                                                    '"arc:2"')]
Vec2 = Annotated[list[float] | None, Field(min_length=2, max_length=2,
                                           description="[x, y] on the sheet in paper mm from the lower-left corner")]


@mcp.tool(annotations=WRITE)
def se_create_drawing(model: str, views: list[Orientation] | None = None, sheet_size: SheetSize | None = None,
                      scale: float | None = None, template: str | None = None,
                      retrieve_dimensions: bool = False, centerlines: bool = False,
                      units: Units = "mm") -> dict[str, Any]:
    """Create a NEW draft of a saved part/sheet-metal/assembly file (absolute path, or the name of an open saved
    document) with standard views. views default ["front", "top", "right", "iso"]: the first principal view is the
    base, other principal views are projected from it (they must be adjacent to it), pictorial views go in free
    corners. Without scale, the largest ISO scale (1:1, 1:2, 2:1, ...) that fits the sheet is used.
    retrieve_dimensions pulls the model's feature dimensions into the principal views; centerlines adds centre
    marks (circles, arcs) and centre lines (cylinders seen from the side) to them."""
    return _call(lambda app: draft_ops.create_drawing(app, model, views, sheet_size, scale, template,
                                                      retrieve_dimensions, centerlines, units))


@mcp.tool(annotations=RO)
def se_drawing_info(document: str | None = None, sheet: SheetRef = None, units: Units = "mm") -> dict[str, Any]:
    """Sheets of a draft (size, background, counts of centre marks/lines and balloons) with their drawing views
    (name, type, orientation, scale, origin and box in paper mm, model size, model file, caption, source view of
    detail/section views, cutting lines) and dimensions (index, type, value, box), plus the parts lists (rows)."""
    return _call(lambda app: draft_ops.drawing_info(app, document, sheet, units))


@mcp.tool(annotations=WRITE)
def se_add_drawing_view(model: str | None = None, orientation: Orientation | None = None,
                        parent: ViewName | None = None, fold: Literal["up", "down", "left", "right"] | None = None,
                        position: Vec2 = None, scale: float | None = None, detail_center: Vec2 = None,
                        detail_radius: float | None = None,
                        section_line: Annotated[list[list[float]] | None, Field(
                            min_length=2, description="Cutting line on the parent view: [[x, y], [x, y], ...] in "
                                                      "paper mm. Two points: a straight cut, extended across the "
                                                      "whole view. More points: a stepped cut (used as given; the "
                                                      "longest segment sets the viewing direction).")] = None,
                        section_direction: Annotated[Literal["up", "down", "left", "right"] | None, Field(
                            description="Direction of sight on the sheet (the way the cutting-line arrows point), "
                                        "across the cutting line. Default: whichever side has room.")] = None,
                        section_type: Annotated[Literal["standard", "aligned", "revolved"], Field(
                            description="aligned (Solid Edge calls it revolved; both names work): angled segments "
                                        "of a stepped cutting line are rotated into the plane of the longest "
                                        "segment, so the section shows the true length along the line; standard "
                                        "projects every segment straight")] = "standard",
                        section_only: Annotated[bool, Field(
                            description="show only the cut faces, nothing behind the cutting plane")] = False,
                        sheet: SheetRef = None, document: str | None = None,
                        units: Units = "mm") -> dict[str, Any]:
    """Add a drawing view. Base view: orientation (+ model path if the drawing has none yet; default scale = that of
    the sheet's first view). Projected view: parent + a principal orientation (folded to the correct side for the
    projection standard) or parent + fold direction. Detail view: parent + detail_center + detail_radius (paper
    mm on the parent; default scale 2x the parent); detail views are independent (own geometry, so they can be
    dimensioned). Section view: parent + section_line (+ section_direction); it is labelled A-A, B-B, ... and
    placed in line with the parent on the side the projection standard puts it. Without position the view is
    placed next to its parent or in free space."""
    return _call(lambda app: draft_ops.add_view(app, document, sheet, model, orientation, parent, fold, position,
                                                scale, detail_center, detail_radius, section_line,
                                                section_direction, units, section_type, section_only))


@mcp.tool(annotations=WRITE)
def se_edit_drawing_view(view: ViewName, position: Vec2 = None, scale: float | None = None,
                         caption: str | None = None, show_caption: bool | None = None,
                         broken_out: Annotated[list[list[float]] | None, Field(
                             min_length=2, description="Broken-out section on this view: 2 points = opposite "
                                                       "corners of a rectangle, 3+ = a closed polygon; paper mm")
                         ] = None,
                         broken_out_depth: Annotated[float | None, Field(
                             description="How deep the broken-out section cuts, model units from the front of the "
                                         "view")] = None,
                         remove_broken_out: bool = False, sheet: SheetRef = None,
                         document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Move a view (center to position, paper mm; projected and section views stay aligned with their parent, so
    moving one sideways moves the parent too), change its scale (projected children follow), set/show/hide its
    caption, add a broken-out section (broken_out + broken_out_depth: the region is cut away to that depth and
    hatched), or remove the view's broken-out sections."""
    return _call(lambda app: draft_ops.edit_view(app, document, view, sheet, position, scale, caption, show_caption,
                                                 units, broken_out, broken_out_depth, remove_broken_out))


@mcp.tool(annotations=DESTRUCTIVE)
def se_delete_drawing_view(view: ViewName, sheet: SheetRef = None, document: str | None = None) -> dict[str, Any]:
    """Delete a drawing view (its dimensions go with it; for a section view also its cutting line)."""
    return _call(lambda app: draft_ops.delete_view(app, document, view, sheet))


@mcp.tool(annotations=WRITE)
def se_update_drawing_views(force: bool = False, document: str | None = None) -> dict[str, Any]:
    """Update out-of-date drawing views after the model changed (force=true updates all)."""
    return _call(lambda app: draft_ops.update_views(app, document, force))


@mcp.tool(annotations=RO)
def se_list_view_geometry(view: ViewName, kind: Literal["line", "circle", "arc"] | None = None,
                          sheet: SheetRef = None, document: str | None = None, units: Units = "mm",
                          limit: int = 300) -> dict[str, Any]:
    """Lines, circles and arcs of a drawing view with ids for se_add_dimension: sheet positions (paper mm), model
    lengths/diameters/radii, horizontal/vertical/angled, edge type."""
    return _call(lambda app: draft_ops.view_geometry(app, document, view, sheet, kind, units,
                                                     max(1, min(limit, 3000))))


@mcp.tool(annotations=WRITE)
def se_add_dimension(view: ViewName, kind: Literal["overall", "length", "distance", "diameter", "radius",
                                                   "hole_callout", "center_mark", "centerlines", "model"],
                     element1: Annotated[str | list[str] | None, Field(
                         description='Element id from se_list_view_geometry: "line:3", "circle:1", "arc:2"; '
                                     'hole_callout/center_mark also take a list of circle/arc ids')] = None,
                     element2: DvElement = None,
                     orientation: Literal["horizontal", "vertical", "aligned"] | None = None,
                     side: Literal["above", "below", "left", "right"] | None = None, offset: float | None = None,
                     sheet: SheetRef = None, document: str | None = None, units: Units = "mm") -> dict[str, Any]:
    """Dimension drawing-view geometry. overall: outline width and height of the view; length: a line;
    diameter/radius: a circle or arc; distance: between two elements (line-line, line to a circle/arc center,
    center-center). orientation (distance): horizontal/vertical measure along the sheet X/Y axis (automatic for
    parallel horizontal/vertical lines), aligned measures point to point. Horizontal/vertical dimensions are placed
    `offset` paper mm (default 10) outside the view on `side` (default: above for horizontal, left for vertical);
    stack several by increasing offset. hole_callout: callouts (leader + text such as "\u2300 6.6 C'BORE \u2300 11 -
    6.8 DEEP", "M8 - 12 DEEP") on hole-feature circles: element1 (one or a list) or every hole in the view; laid
    out around the view. center_mark: centre marks on the given circles/arcs. centerlines: centre marks on all of
    the view's circles/arcs and centre lines on cylinders seen from the side. model: retrieve the model's own
    feature dimensions into the view. Values are reported in model units."""
    return _call(lambda app: draft_ops.add_dimension(app, document, view, kind, element1, element2, offset, sheet,
                                                     units, orientation, side))


@mcp.tool(annotations=DESTRUCTIVE)
def se_delete_dimension(index: int, sheet: SheetRef = None, document: str | None = None) -> dict[str, Any]:
    """Delete a dimension by its index on the sheet (from se_drawing_info)."""
    return _call(lambda app: draft_ops.delete_dimension(app, document, index, sheet))


@mcp.tool(annotations=WRITE)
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
                      description='add: a saved parts-list setup of the template, e.g. "ISO", "ANSI", "Exploded" '
                                  '(an unknown name lists them)')] = None,
                  columns: Annotated[list[str] | None, Field(
                      description="add/edit: the column headers to show (the others are hidden)")] = None,
                  item_start: int | None = None, item_increment: int | None = None,
                  sheet: SheetRef = None, document: str | None = None) -> dict[str, Any]:
    """Parts list (bill of materials) for the assembly (or part) shown in a view, with item-number balloons on that
    view (balloons=true; laid out around the view). Returns the table rows (item number, file name, quantity, ...
    as the template defines). edit: change the shown columns, item numbering (item_start, item_increment) or
    position of an existing list. balloons: add item-number balloons for an existing list on another view.
    delete: remove a parts list by index (its balloons stay)."""
    return _call(lambda app: draft_ops.parts_list(app, document, action, view, sheet, balloons, position, index,
                                                  saved_settings, columns, item_start, item_increment))


@mcp.tool(annotations=WRITE)
def se_hole_table(view: ViewName | None = None, action: Literal["add", "delete"] = "add",
                  holes: Annotated[list[str] | None, Field(
                      description='Circle ids to list ("circle:3", se_list_view_geometry); default every hole '
                                  "in the view")] = None,
                  origin: Annotated[str | None, Field(
                      description="X/Y origin: a circle/arc id (its centre) or a line id (its end nearest the "
                                  "lower-left); default the lower-left corner of the view")] = None,
                  position: Annotated[list[float] | None, Field(
                      min_length=2, max_length=2,
                      description="[x, y] paper mm of the table's lower-right corner (default: a free spot "
                                  "above the title block)")] = None,
                  saved_settings: Annotated[str | None, Field(
                      description='saved hole-table setup, default "ISO" (an unknown name lists them)')] = None,
                  index: Annotated[int | None, Field(description="delete: hole table index (se_drawing_info)")] = None,
                  sheet: SheetRef = None, document: str | None = None) -> dict[str, Any]:
    """Hole table for a view of a part: each hole tagged on the view (1.1, 1.2, ...) with its X/Y from the origin
    and size in a table placed clear of the views. Returns the rows. action "delete" removes a table by index."""
    return _call(lambda app: draft_ops.hole_table(app, document, action, view, sheet, holes, origin, position,
                                                  saved_settings, index))


@mcp.tool(annotations=WRITE)
def se_sheet(action: Literal["add", "edit"], sheet: SheetRef = None, name: str | None = None,
             size: SheetSize | None = None, activate: bool = True, document: str | None = None) -> dict[str, Any]:
    """Add a working sheet (optional name/size), or edit one (resize, rename, activate). The template's matching
    background (border + title block, e.g. "A3-Sheet") is applied when resizing."""
    if action == "add":
        return _call(lambda app: draft_ops.add_sheet(app, document, name, size, activate))
    return _call(lambda app: draft_ops.set_sheet(app, document, sheet, size, name, activate))


# ---------------------------------------------------------------- view & scripting
@mcp.tool(annotations=ToolAnnotations(read_only_hint=True, destructive_hint=False, idempotent_hint=True,
                                      open_world_hint=False))
def se_screenshot(document: str | None = None,
                  view: Literal["current", "iso", "top", "front", "right", "left", "back", "bottom", "dimetric",
                                "trimetric"] = "iso",
                  fit: bool = True, max_size: int = 1024, save_to: str | None = None,
                  sheet: SheetRef = None,
                  renderer: Literal["auto", "window", "model"] = "auto") -> list[Image | TextContent]:
    """Image of a document, cropped. Parts/assemblies: renderer "window" captures Solid Edge's viewport in a named
    view (activates the document; the user's camera is restored afterwards); "model" draws the exported geometry
    offscreen (flat shading + true edges, one colour per part file; works while Solid Edge is minimized and never
    touches the window); "auto" uses the window and falls back to "model" when Solid Edge is minimized. Drafts: the
    whole sheet (sheet selects/activates a sheet; view is ignored). save_to (absolute .png path) also writes the
    image to disk. The text part says which renderer was used."""
    png, meta = _call(lambda app: doc_ops.screenshot(app, document, view, fit, max_size, True, save_to, sheet,
                                                     renderer))
    return [Image(data=png, format="png"), TextContent(type="text", text=json.dumps(meta))]


@mcp.tool(annotations=DESTRUCTIVE)
def se_run_python(code: str) -> dict[str, Any]:
    """Escape hatch: run Python (pywin32 late binding) on the server's COM thread for anything the other tools don't
    cover. Bound names: app (Application), doc (active document), enum("igSymmetric") -> value,
    enum_name(type, value), math, model_ops, inspect_ops. Assign `result` to return a JSON-able value; print()
    output is returned too. Values are SI (meters/radians); collections are 1-based."""
    return _call(lambda app: doc_ops.run_python(app, code))



def main() -> None:
    logging.basicConfig(level=logging.INFO)
    mcp.run("stdio")


if __name__ == "__main__":
    main()
