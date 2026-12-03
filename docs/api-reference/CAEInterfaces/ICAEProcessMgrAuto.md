<!-- CAEInterfaces (CAEInterfaces.tlb) -->
[CAEInterfaces](README.md) / ICAEProcessMgrAuto

## ICAEProcessMgrAuto

*dispinterface* · `{ABBACABA-2CBD-4149-816B-ACEB1D79F11A}`

ICAEProcessMgrAuto Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `analysisModel` | [IAnalysisModelAuto*](IAnalysisModelAuto.md) | read/write | property analysisModel |
| `SolveStatus` | `Long` | read/write | property SolveStatus |
| `IncidentMgr` | [IIncidentMgr*](IIncidentMgr.md) | read/write | property IncidentMgr |
| `WorkingDirectory` | `String` | read-only | property WorkingDirectory |
| `ResultsFiles` | `SAFEARRAY(String)` | read-only | property ResultsFiles |
| `ResultsFile` | `String` | read-only | property ResultsFile |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Analyze()` | `void` | method Analyze |
| `Initialize()` | `void` | method Initialize |
| `StartPreProcessor()` | `void` | method StartPreProcessor |
| `StopPreProcessor()` | `void` | method StopPreProcessor |
| `LoadGeometry()` | `void` | method LoadGeometry |
| `Mesh()` | `void` | method Mesh |
| `RemeshSolve(MaxTries As Long, ReductionFactor As Double)` | `void` | method RemeshSolve |
| `DeleteResults()` | `void` | method DeleteResults |
| `Solve()` | `void` | method Solve |
| `StopSolver()` | `void` | method StopSolver |
| `ProcessResults()` | `void` | method ProcessResults |
| `GetFrequencies(nCount As Long, [in,out] freq As Double*)` | `void` | method GetFrequencies |
| `GetMeshCount([out] pNodeCount As Int*, [out] pElementCount As Int*)` | `void` | method GetMeshCount |
