# Sources

Collected 2026-12-03 for building a Solid Edge MCP server.

| Folder | Source | How it was obtained | Notes |
|---|---|---|---|
| `api-reference/` | Type libraries installed with **Solid Edge 2026** (`C:\Program Files\Siemens\Solid Edge 2026\Program\*.tlb`, v226.00.01.04) | `tools/dump_typelibs.py` (pywin32 `LoadTypeLib`) | Authoritative for *this* installation: every interface, member signature, parameter direction/optionality, enum value and the built-in help strings. No remarks/examples. |
| `sdk-2022/` | **Solid Edge 2022 SDK** help, publicly hosted at `https://docs.sw.siemens.com/documentation/external/PL20200701135947994/en-US/api/` | `tools/crawl_sdk.py crawl+convert 2022` | Programmer's Guide, "What's New" per release, and per-member pages with descriptions, VB syntax, parameter docs, remarks and sample code. Members added after 2022 exist only in `api-reference/`. |
| `community/` | https://github.com/SolidEdgeCommunity (Samples, SDK, SolidEdge.Community, SolidEdge.Community.AddIn, Templates, CodeProject) | `git clone --depth 1`, `.git` removed | Each repo keeps its LICENSE. |
| `guides/` | Written for this project from the above + live checks against Solid Edge 2026 on this PC | by hand | Items marked ✅ were verified live; ⚠️ not yet. |

## Not collected (needs your Siemens login)

* **Solid Edge 2026 SDK** (`SESDK.chm` + samples): Support Center → Solid Edge → Downloads → Solid Edge 2026 →
  Solid Edge 2026 Add-ons → `SDK_2026_English.exe` (per `C:\Program Files\Siemens\Solid Edge 2026\SDK\Readme.txt`).
  The `docs.sw.siemens.com` documentation index also requires a Siemens login. If downloaded, the CHM can be
  decompiled (`hh.exe -decompile`) and converted with the same `tools/crawl_sdk.py` conversion code.

## Other references found

* Older public SDK help: ST6 (`support.industrysoftware.automation.siemens.com/trainings/se/106/api/`) and ST7 (`…/107/api/`) —
  superseded by the 2022 mirror; `tools/crawl_sdk.py crawl 107` reproduces the ST7 mirror if ever needed.
* Siemens KB PL8007615 "Where is the Solid Edge API Documentation?" (support.sw.siemens.com, login).
* Siemens blog: [Spy for Solid Edge](https://blogs.sw.siemens.com/solidedge/Spy-for-Solid-Edge-Introduction/) — an object browser for a running session (useful for exploring).
* NuGet: `Interop.SolidEdge`, `SolidEdge.Community` (archived; the type libraries above are the source of truth).

## Regenerating

```powershell
.\.venv\Scripts\python tools\dump_typelibs.py                       # api-reference/
.\.venv\Scripts\python tools\crawl_sdk.py both 2022 <cache-dir>     # sdk-2022/ (≈21.6k pages, ~30 min)
```
