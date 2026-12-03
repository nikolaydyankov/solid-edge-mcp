<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / SurfaceFinishSymbolDataSet

## SurfaceFinishSymbolDataSet

*dispinterface* · `{B3CEC7E4-34A4-11CF-848F-080036373002}`

A collection of predefined Surface Finish Symbol property settings.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `SurfaceFinishSymbol` | [DimSurfTextureSymTypeConstants](enums.md#dimsurftexturesymtypeconstants) | read/write | Sets and returns the symbol used in the referenced SurfaceFinishSymbol object. |
| `MachiningAllowance` | `String` | read/write | Sets and returns the machining allowance value text used in the referenced object. |
| `MinimumRoughnessValue` *(hidden)* | `String` | read/write | Sets and returns the text that describes the minimum roughness value specified in the referenced object. |
| `MaximumRoughnessValue` *(hidden)* | `String` | read/write | Sets and returns the text that describes the maximum roughness value specified in the referenced object. |
| `ProductionMethod` | `String` | read/write | Sets and returns the text used to specify the method of production as displayed in the referenced SurfaceFinishSymbol object. |
| `RoughnessWidthCutOff` *(hidden)* | `String` | read/write | Sets and returns the text used to specify the roughness cutoff width. |
| `SamplingLength` *(hidden)* | `String` | read/write | Sets and returns the text used to specify the sampling length as displayed in the referenced SurfaceFinishSymbol object. |
| `SurfaceLaySymbol` | [DimSurfTextureLaySymTypeConstants](enums.md#dimsurftexturelaysymtypeconstants) | read/write | Sets and returns the Surface Lay symbol used in the referenced SurfaceFinishSymbol object. |
| `AllAround` | `Boolean` | read/write |  |
| `RoughnessValue` | `String` | read/write |  |
| `Requirements` | `String` | read/write |  |
| `AllAroundLeaderSymbol` | `Boolean` | read/write | Saved settings for all around symbol at leader line option. |
| `CompressSymbolSize` | `Boolean` | read/write | Saved settings for Compress symbol size option. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |

