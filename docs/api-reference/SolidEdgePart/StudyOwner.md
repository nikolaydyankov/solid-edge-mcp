<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / StudyOwner

## StudyOwner

*dispinterface* · `{DA969793-4836-4F1E-87DE-FBB610FD758A}`

Study Owner Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `ShowPlateThickness` | `Long` | read/write | Show or Hide Plate Thickness. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [Study*](Study.md) | Get Study From Study Owner. |
| `AddStudy(eStudyType As FEAStudyTypeEnum_Auto, eMeshType As FEAMeshTypeEnum_Auto, dThickness As Double, dwOptions As ULong, ulNumModes As ULong, dFreqRangeLow As Double, dFreqRangeHigh As Double, bstrNasCmdLine As String, bstrNasKeywordOpts As String, dwResOptions As ULong, [out] pActiveStudy As Object*)` | `void` | Create a new study. |
| `AddThermalStudy(eStudyType As FEAStudyTypeEnum_Auto, eMeshType As FEAMeshTypeEnum_Auto, dThickness As Double, dwOptions As ULong, ulNumModes As ULong, dFreqRangeLow As Double, dFreqRangeHigh As Double, bstrNasCmdLine As String, bstrNasKeywordOpts As String, dwResOptions As ULong, dwThrmlOptions As ULong, dEnclouserAmbientEle As Double, dConvectionExponent As Double, [out] pActiveStudy As Object*)` | `void` | Create a new Heat Transfer study. |
| `EditStudyGeom(pActiveStudy As Object, arrStudyGeomeProxies As SAFEARRAY(Object)*)` | `void` | Edit FEA Study Geometry. |
| `SetStudyActive(strNameOfActiveStudy As String)` | `void` | Set a specific study as active. Provide study name as input. |
| `GetActiveStudy([out] ppActiveStudy As Object*)` | `void` | Get handle to currently active study. |
| `SetAsmDefaultMaterial(pDocument As Object)` | `void` |  |
| `SetActiveSetting(bstrSettingName As String)` | `void` | Set various settings options on a study owner. |
| `GetSettingsList([out] varSettingsArray As Variant*)` | `void` | Get various settings options from a study owner. |
| `GetNASTRANScratchDirectoryLocation([out] bstrScratchDirLoc As String*)` | `void` | Get the location of NASTRAN scratch directory. |
| `SetNASTRANScratchDirectoryLocation(bstrScratchDirLoc As String)` | `void` | Set the location of NASTRAN scratch directory. |
| `AddHarmonicResponseStudy(eMeshType As FEAMeshTypeEnum_Auto, dThickness As Double, dwOptions As ULong, bstrNasCmdLine As String, bstrNasKeywordOpts As String, dwResOptions As ULong, [out] pActiveStudy As Object*)` | `void` | Creates a new Harmonic Response study. |
