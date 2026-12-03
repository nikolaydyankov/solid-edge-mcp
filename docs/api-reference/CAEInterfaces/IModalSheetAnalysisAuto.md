<!-- CAEInterfaces (CAEInterfaces.tlb) -->
[CAEInterfaces](README.md) / IModalSheetAnalysisAuto

## IModalSheetAnalysisAuto

*dispinterface* · `{9D06D55F-5177-4904-B6D5-F3EDE73DA9D5}`

IModalSheetAnalysisAuto Interface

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
| `NumberOfModes` | `Long` | read/write | property NumberOfModes |
| `LowerFrequencyRange` | `Double` | read/write | property LowerFrequencyRange |
| `UpperFrequncyRange` | `Double` | read/write | property UpperFrequncyRange |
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
| `SetFrequencies(arrLongs As Double*, count As Long)` | `void` | method SetFrequencies |
| `GetFrequencies([in,out] pArrLongs As Double*, [out] pCount As Long*)` | `void` | method GetFrequencies |
