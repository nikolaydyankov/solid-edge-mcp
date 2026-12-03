<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyStitchWelds

## AssemblyStitchWelds

*dispinterface* · `{70DBF979-0CD7-4CA7-947B-0CD45CA19AD7}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `Count` | `Long` | read-only |  |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [AssemblyStitchWeld*](AssemblyStitchWeld.md) |  |
| `Add(NumberOfStitchPaths As Long, StitchWeldPaths As SAFEARRAY(Object)*, StartVertices As SAFEARRAY(Object)*, DirectionEdgeForClosedStitchWeldPaths As SAFEARRAY(Object)*, eStitchDirections As SAFEARRAY(FeaturePropertyConstants)*, eWeldType As StitchWeldType, eAnnotationFormat As StitchWeldAnnotationFormat, dStartOffsetLength As Double, dEndOffsetLength As Double, dBeadLength As Double, dGapLength As Double, bsStyleName As String)` | [AssemblyStitchWeld*](AssemblyStitchWeld.md) |  |
