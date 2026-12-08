"""Physical properties (mass, volume, area, centre of gravity, inertia) of parts and assemblies, material
assignment from Solid Edge's material libraries, and minimum-distance measurement in assemblies.

Verified live on Solid Edge 2026:
* app.GetMaterialTable(): GetMaterialLibraryList() -> ((names...), n); GetMaterialListFromLibrary(lib) -> (n, names);
  ApplyMaterialToDoc(doc, name, lib) sets the material + density and recomputes the part's properties;
  GetCurrentMaterialName(doc); GetMaterialPropValueFromDoc(doc, 23) = density (kg/m^3).
* Model.ComputePhysicalProperties(density, accuracy) stores the density and returns (volume, area, mass, cog, cov,
  global moments [Ixx, Iyy, Izz, Ixy, Ixz, Iyz] about the origin (products = integral of xy dm), principal moments
  about the cog, principal axes (3x3, rows), radii of gyration, accuracy, status);
  ComputePhysicalPropertiesWithSpecifiedDensity computes without storing; GetPhysicalProperties reads the stored
  results (status first, then density, accuracy, ...).
* AssemblyDocument.PhysicalProperties: Update(); UpdateV2() -> part files without density;
  GetAssemblyPhysicalProperties() -> (mass, volume, area (-1: not computed), com, cov, global moments, axis1, axis2,
  axis3, principal moments, radii, is_sick, update_status). Update / UpdateV2 store the result in the assembly
  and mark it changed every time, also when nothing was out of date. IsUpToDate goes false when a part's shape or
  density changes or an occurrence is added or moved, and the stored values are kept in the file, so an up-to-date
  assembly is read without updating.
* AssemblyDocument.MinimumDistance(e1, e2) -> (distance, point1, point2); elements may be top-level part
  occurrences or references (faces, planes, asm.CreateReference(sub_occ, part_occ_in_sub)); a subassembly
  occurrence or a SubOccurrence gives E_FAIL, so subassemblies are measured part by part.
"""
from __future__ import annotations

from typing import Any

from solid_edge_mcp.asm_ops import _asm, _element, _path_name, _r, _reference, resolve_path
from solid_edge_mcp.inspect_ops import ASSEMBLY_LIKE, PART_LIKE, items, resolve_document, safe
from solid_edge_mcp.model_ops import _scale, quiet

DENSITY_INDEX = 23
DEFAULT_ACCURACY = 0.001


# ---------------------------------------------------------------- materials
def _libraries(mt) -> list[str]:
    r = mt.GetMaterialLibraryList()
    return [str(x) for x in (r[0] or ())] if r else []


def _materials(mt, lib) -> list[str]:
    r = mt.GetMaterialListFromLibrary(lib)
    return [str(x) for x in (r[1] or ())] if r else []


def list_materials(app, contains: str = "", limit: int = 100) -> dict:
    mt = app.GetMaterialTable()
    want = (contains or "").lower()
    found, total = [], 0
    for lib in _libraries(mt):
        for m in _materials(mt, lib):
            total += 1
            if want in m.lower():
                found.append({"material": m, "library": lib})

    def rank(e):   # the exact name first, then names that start with the text, then a whole word, then the rest
        n = e["material"].lower()
        words = [w for w in n.replace(",", " ").replace("-", " ").split() if w]
        return 0 if n == want else 1 if n.startswith(want) else 2 if want in words else 3
    if want:
        found.sort(key=rank)   # stable: library order is kept inside each rank
    limit = max(1, int(limit))
    out = {"libraries": _libraries(mt), "materials_in_libraries": total, "matches": len(found),
           "materials": found[:limit], "truncated": len(found) > limit}
    if out["truncated"]:
        out["note"] = (f"{limit} of {len(found)} matches shown, closest names first; raise limit or give a "
                       "longer text")
    return out


def _find_material(mt, name: str, library: str | None):
    libs = _libraries(mt)
    if library:
        match = [lb for lb in libs if lb.lower() == library.lower()]
        if not match:
            raise ValueError(f"no material library {library!r}; libraries: {libs}")
        libs = match
    want = name.strip().lower()
    close = []
    for lib in libs:
        for m in _materials(mt, lib):
            if m.lower() == want:
                return m, lib
            if want in m.lower() or m.lower() in want:
                close.append(f"{m} ({lib})")
    hint = f"; similar: {close[:15]}" if close else "; list them with list_materials"
    raise ValueError(f"no material {name!r} in {libs}{hint}")


# ---------------------------------------------------------------- results
def _vec(v, s):
    return _r([c / s for c in v], 6) if v else None


def _part_result(t, units, s, density=None) -> dict:
    """t = (volume, area, mass, cog, cov, global, principal, axes, radii, ...) as returned by Compute*."""
    vol, area, mass, cog, cov, glob, princ, axes, radii = t[:9]
    out = {"density_kg_m3": round(density, 6) if density is not None else None, "mass_kg": round(mass, 9),
           f"volume_{units}3": round(vol / s ** 3, 6), "volume_m3": vol, f"area_{units}2": round(area / s ** 2, 6),
           f"center_of_mass_{units}": _vec(cog, s), f"center_of_volume_{units}": _vec(cov, s)}
    if glob:
        out["inertia_about_origin_kg_m2"] = dict(zip(("Ixx", "Iyy", "Izz", "Ixy", "Ixz", "Iyz"),
                                                     (round(x, 12) for x in glob)))
    if princ:
        out["principal_moments_about_com_kg_m2"] = [round(x, 12) for x in princ]
    if axes:
        out["principal_axes"] = [_r(list(axes[i:i + 3]), 6) for i in (0, 3, 6)]
    if radii:
        out[f"radii_of_gyration_{units}"] = _r([x / s for x in radii], 6)
    return out


def physical_properties(app, document=None, material: str | None = None, library: str | None = None,
                        density: float | None = None, accuracy: float = DEFAULT_ACCURACY,
                        units: str = "mm") -> dict:
    """Parts: optional material (from the libraries) or density (kg/m^3) is stored in the part, then the properties
    are returned. Without either, the stored properties are reported (recomputed without storing if out of date).
    Assemblies: updated from the parts' own densities."""
    s = _scale(units)
    d = resolve_document(app, document)
    t = safe(d, "Type")
    if t in ASSEMBLY_LIKE:
        if material is not None or density is not None:
            raise ValueError("materials are set per part: open the part (or give its name as document) and set it "
                             "there; the assembly sums its parts")
        return _assembly_properties(app, d, units, s)
    if t not in PART_LIKE:
        raise ValueError(f"{safe(d, 'Name')} is not a part or assembly")
    if material is not None and density is not None:
        raise ValueError("give material or density, not both")
    if d.Models.Count == 0:
        raise ValueError(f"{safe(d, 'Name')} has no solid body yet")
    m = d.Models.Item(1)
    mt = app.GetMaterialTable()
    out: dict[str, Any] = {"document": safe(d, "Name")}
    changed = None
    with quiet(app):
        if material is not None:
            name, lib = _find_material(mt, material, library)
            mt.ApplyMaterialToDoc(d, name, lib)
            changed = {"material": name, "library": lib}
        elif density is not None:
            if density <= 0:
                raise ValueError("density must be > 0 (kg/m^3)")
            m.ComputePhysicalProperties(float(density), float(accuracy))
            changed = {"density_kg_m3": float(density)}
    cur_mat = mt.GetCurrentMaterialName(d) or None
    try:
        stored = m.GetPhysicalProperties()
    except Exception:  # noqa: BLE001
        stored = None
    dens = stored[1] if stored else 0.0
    if not dens:
        try:
            dens = float(mt.GetMaterialPropValueFromDoc(d, DENSITY_INDEX) or 0.0)
        except Exception:  # noqa: BLE001
            dens = 0.0
    out["material"] = cur_mat
    if changed:
        out["set"] = changed
        out["note"] = "the part is modified (material/density stored); save it to keep the change"
    if not dens:
        out["status"] = "no density"
        out["hint"] = ("the part has no material or density: give material (e.g. \"Steel\"; see list_materials) "
                       "or density in kg/m^3")
        r = m.ComputePhysicalPropertiesWithSpecifiedDensity(1.0, float(accuracy))
        geo = _part_result(r, units, s)
        out.update({k: v for k, v in geo.items() if k.startswith(("volume", "area", "center_of_volume"))})
        return out
    if stored and stored[0] == 1 and abs(stored[1] - dens) < 1e-9:
        res = _part_result(stored[3:], units, s, dens)
        out["status"] = "up to date"
    else:
        res = _part_result(m.ComputePhysicalPropertiesWithSpecifiedDensity(dens, float(accuracy)), units, s, dens)
        out["status"] = "computed (stored values were out of date)"
    out.update(res)
    return out


def _no_density_parts(app, asm, limit=2000) -> list[str]:
    """Files of the parts under asm that have neither a stored density nor a material with one (what UpdateV2
    returns, without updating)."""
    mt = app.GetMaterialTable()
    seen, out = set(), []

    def walk(doc):
        for _, o in items(doc.Occurrences):
            if len(seen) >= limit:
                return
            od = safe(o, "OccurrenceDocument")
            key = (safe(od, "FullName") or "").lower()
            if od is None or key in seen:
                continue
            seen.add(key)
            if safe(od, "Type") in ASSEMBLY_LIKE:
                walk(od)
                continue
            dens = 0.0
            try:
                dens = float(od.Models.Item(1).GetPhysicalProperties()[1] or 0.0)
            except Exception:  # noqa: BLE001
                pass
            if not dens:
                try:
                    dens = float(mt.GetMaterialPropValueFromDoc(od, DENSITY_INDEX) or 0.0)
                except Exception:  # noqa: BLE001
                    pass
            if not dens:
                out.append(safe(od, "FullName") or safe(od, "Name"))

    walk(asm)
    return out


def _assembly_properties(app, asm, units, s) -> dict:
    pp = asm.PhysicalProperties
    was_dirty = bool(safe(asm, "Dirty"))
    if safe(pp, "IsUpToDate"):
        # stored and still valid: read them; an update would mark the assembly changed for nothing
        missing, status = _no_density_parts(app, asm), "up to date"
    else:
        with quiet(app):
            try:
                missing = pp.UpdateV2()
            except Exception:  # noqa: BLE001
                pp.Update()
                missing = None
        status = "updated"
    r = pp.GetAssemblyPhysicalProperties()
    mass, vol, area, com, cov, glob, a1, a2, a3, princ, radii = r[:11]
    out: dict[str, Any] = {"document": safe(asm, "Name"), "status": status, "mass_kg": round(mass, 9),
                           f"volume_{units}3": round(vol / s ** 3, 6), "volume_m3": vol,
                           f"center_of_mass_{units}": _vec(com, s), f"center_of_volume_{units}": _vec(cov, s)}
    if area and area > 0:   # Solid Edge keeps no surface area for an assembly (0): then the field is left out
        out[f"area_{units}2"] = round(area / s ** 2, 6)
    if glob:
        # unlike a part's (Ixx, Iyy, Izz, Ixy, Ixz, Iyz), the assembly's six values are the upper triangle row by
        # row: Ixx, Ixy, Ixz, Iyy, Iyz, Izz (checked against a one-part assembly and the parallel-axis theorem)
        g = dict(zip(("Ixx", "Ixy", "Ixz", "Iyy", "Iyz", "Izz"), (round(x, 12) for x in glob)))
        out["inertia_about_origin_kg_m2"] = {k: g[k] for k in ("Ixx", "Iyy", "Izz", "Ixy", "Ixz", "Iyz")}
    if princ:
        out["principal_moments_about_com_kg_m2"] = [round(x, 12) for x in princ]
    if a1 and a2 and a3:
        out["principal_axes"] = [_r(list(a), 6) for a in (a1, a2, a3)]
    if radii:
        out[f"radii_of_gyration_{units}"] = _r([x / s for x in radii], 6)
    files = [str(f) for f in (missing if isinstance(missing, (tuple, list)) else ([missing] if missing else []))]
    if files:
        out["parts_without_density"] = files
        out["warning"] = ("these parts have no material/density, so their mass is (nearly) zero: set a material in "
                          "each part (se_physical_properties with document = the part) and save it")
    out["occurrences"] = safe(asm.Occurrences, "Count")
    if status == "updated" and not was_dirty and safe(asm, "Dirty"):
        out["note"] = ("the assembly's stored mass properties were out of date and were updated, so the assembly "
                       "now has unsaved changes; save it to keep them (the next call then reads them without "
                       "changing anything)")
    return out


# ---------------------------------------------------------------- measuring
MAX_PARTS = 200


def _part_chains(chain, out, limit=MAX_PARTS):
    """All part occurrence chains under chain (chain itself if it is a part)."""
    doc = chain[-1].OccurrenceDocument
    if safe(doc, "Type") in ASSEMBLY_LIKE:
        for _, o in items(doc.Occurrences):
            if len(out) >= limit:
                raise ValueError(f"{_path_name(chain)} has more than {limit} parts; measure parts inside it by path")
            _part_chains(chain + [o], out, limit)
    else:
        out.append(chain)
    return out


def _measure_targets(asm, occurrence, element):
    """[(element object usable in MinimumDistance, label)]; a subassembly expands to its parts."""
    chain = resolve_path(asm, occurrence)
    if element is not None:
        ref, _, kind, _ = _element(asm, chain, element)
        return [(ref, f"{_path_name(chain)} {kind}")]
    out = []
    for c in _part_chains(chain, []):
        # a top-level part is passed as is; parts inside subassemblies as a reference to their occurrence
        obj = c[0] if len(c) == 1 else _reference(asm, c[:-1], c[-1])
        out.append((obj, _path_name(c)))
    if not out:
        raise ValueError(f"{_path_name(chain)} contains no parts")
    return out


def measure(app, document=None, occurrence1=None, occurrence2=None, element1=None, element2=None,
            units: str = "mm") -> dict:
    """Minimum distance between two occurrences (whole parts/subassemblies) or faces/planes on them."""
    s = _scale(units)
    asm = _asm(app, document)
    if occurrence1 is None or occurrence2 is None:
        raise ValueError("occurrence1 and occurrence2 are required")
    t1 = _measure_targets(asm, occurrence1, element1)
    t2 = _measure_targets(asm, occurrence2, element2)
    best = None
    for e1, n1 in t1:
        for e2, n2 in t2:
            dist, p1, p2 = asm.MinimumDistance(e1, e2)
            if best is None or dist < best[0]:
                best = (dist, list(p1), list(p2), n1, n2)
    dist, p1, p2, n1, n2 = best
    delta = [b - a for a, b in zip(p1, p2)]
    return {"document": safe(asm, "Name"), "from": n1, "to": n2, f"distance_{units}": round(dist / s, 6),
            f"point1_{units}": _vec(p1, s), f"point2_{units}": _vec(p2, s), f"delta_{units}": _vec(delta, s),
            "touching_or_interfering": dist < 1e-9,
            "note": "distance 0 means touching or interfering; use se_check_interference to tell them apart"
            if dist < 1e-9 else None}
