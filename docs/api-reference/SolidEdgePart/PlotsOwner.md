<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PlotsOwner

## PlotsOwner

*dispinterface* · `{57EDB7A2-7CEE-411C-A10F-449888D1F525}`

Study Owner Interface

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [Plot*](Plot.md) | Get a specific plot object. |
| `GetPlotOwnerType([out] PlotOwnerType As FEAPlotsOwnerTypeEnum_Auto*)` | `void` | Get type of the plotowner object. |
| `SetActivePlot(pActivePlot As Object)` | `void` | Set a specifc plot as active. |
| `GetActivePlot([out] ppActivePlot As Object*)` | `void` | Get currently active plot. |
