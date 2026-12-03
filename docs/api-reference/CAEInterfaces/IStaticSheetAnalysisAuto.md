<!-- CAEInterfaces (CAEInterfaces.tlb) -->
[CAEInterfaces](README.md) / IStaticSheetAnalysisAuto

## IStaticSheetAnalysisAuto

*dispinterface* · `{DDA30AA3-1EA4-46F2-948D-DECDD1DDF85C}`

IStaticSheetAnalysisAuto Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `AnalysisType` | [AnalysisType](AnalysisType.md) | read/write | property AnalysisType |
| `GeometryFileName` | `String` | read/write | property GeometryFileName |
| `SubjectiveMeshSize` | `Long` | read/write | property SubjectiveMeshSize |
| `ErrorText` | `String` | read/write | property ErrorText |
| `Status` | [AnalysisState](AnalysisState.md) | read/write | property Status |
| `ParasolidComponentID` | `Long` | read/write | property ParasolidComponentID |
| `ExecutablePath` | `String` | read/write | property ExecutablePath |
| `Thickness` | `Double` | read/write | property Thickness |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddConstraintSet(pSet As IConstraintSetAuto*)` | `void` | method AddConstraintSet |
| `GetConstraintSets()` | `SAFEARRAY(Variant)` | method GetConstraintSets |
| `AddLoadSet(pSet As ILoadSetAuto*)` | `void` | method AddLoadSet |
| `GetLoadSets()` | `SAFEARRAY(Variant)` | method GetLoadSets |
| `SetMaterialInfo(strName As String, ArrDouble As SAFEARRAY(Double))` | `void` | method SetMaterialInfo |
| `GetMaterialInfo([out] pName As String*)` | `SAFEARRAY(Double)` | method GetMaterialInfo |
