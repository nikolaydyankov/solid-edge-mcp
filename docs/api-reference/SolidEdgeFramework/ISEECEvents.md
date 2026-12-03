<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEECEvents

## ISEECEvents

*interface* · `{A4DB51BE-1187-4C34-A93B-D9C376F6A5BE}`

SEEC Events

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SEEC_IsPreCPDEventSupported([out] pvbPreCPDEventSupported As Boolean*)` | `void` | Fires PreCPD event |
| `SEEC_BeforeCPDDisplay(pCPDInitializer As Object, eCPDMode As eCPDMode)` | `void` | Fires event before CPD Display |
| `PDM_OnFileOpenUI([out] bstrFilename As String*)` | `void` | Fires File Open event for PDM workflow |
