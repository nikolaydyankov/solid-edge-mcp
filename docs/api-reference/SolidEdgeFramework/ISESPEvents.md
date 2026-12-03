<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISESPEvents

## ISESPEvents

*interface* · `{F1C5113C-880B-4456-B5DA-B40EADFAD39B}`

SESP Events

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SESP_IsPreCPDEventSupported([out] pvbPreCPDEventSupported As Boolean*)` | `void` | Fires PreCPD event |
| `SESP_BeforeCPDDisplay(pCPDInitializer As Object, eCPDMode As eCPDMode)` | `void` | Fires event before CPD Display |
| `SESPPDM_OnFileOpenUI([out] bstrFilename As String*)` | `void` | Fires File Open event for PDM workflow |
