# Solid Edge COM API documentation

Reference material for building an MCP server that drives **Siemens Solid Edge 2026** through its COM API.

## Start here

1. [guides/01-object-model.md](guides/01-object-model.md) — the map: type libraries, object hierarchy for part, sheet metal, assembly, draft, geometry; units.
2. [guides/02-python-com-automation.md](guides/02-python-com-automation.md) — using the API from Python/pywin32: connecting, early binding, out-params & SAFEARRAYs, STA threading, busy-call handling, performance switches.
3. [guides/03-recipes-python.md](guides/03-recipes-python.md) — Python ports of SDK samples (documents, sketch + extrude, features, variables, properties, mass, topology, assemblies, drafts).
4. [guides/04-mcp-design-notes.md](guides/04-mcp-design-notes.md) — what the research implies for the server design, and open questions.

## Reference

| Folder | What | Best for |
|---|---|---|
| [api-reference/](api-reference/README.md) | Generated from the **installed 2026 type libraries**: one Markdown page per class/interface, `enums.md` per library, plus `json/` (machine-readable). 28 libraries, ~1,230 classes/interfaces, ~1,370 enums, ~20,700 members. | Exact, current signatures; enum values; "does this member exist in 2026?" |
| [sdk-2022/](sdk-2022/) | Mirror of the official **Solid Edge 2022 SDK** help, converted to Markdown. `guide/` = Programmer's Guide + What's New per release; `reference/<Library>/<Type>.md` = every member with description, syntax, parameter docs, remarks and sample code. | Semantics, remarks, gotchas, worked examples |
| [community/](community/README.md) | SolidEdgeCommunity GitHub repos: ~150 C#/VB sample programs, helper SDK, add-in framework. | Real-world usage patterns |
| [SOURCES.md](SOURCES.md) | Provenance, what's missing (2026 SDK CHM needs a Siemens login), how to regenerate. | |

## Searching tips

* Find a member anywhere: `rg -n "AddFiniteExtrudedProtrusion" docs/api-reference docs/sdk-2022/reference`
* Find an enum value by name: `rg -n "\| igSymmetric \|" docs/api-reference/SolidEdgeConstants/enums.md`
* Find a sample: `rg -l "Relations3d.AddPlanar" docs/community docs/sdk-2022`
