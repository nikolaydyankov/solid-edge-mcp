<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyCopy

## AssemblyCopy

*dispinterface* · `{07094198-5FE4-4622-9EAA-B1D1E4604DA4}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only |  |
| `Parent` | `Object` | read-only |  |
| `SourceFilename` | `String` | read-only |  |
| `SourceDocument` | `Object` | read-only |  |
| `MirrorPlane` | `Object` | read/write |  |
| `CoordinateSystem` | `Object` | read/write |  |
| `IncludeAssemblyFeatures` | `Boolean` | read/write |  |
| `AddNewComponentsOnUpdate` | `Boolean` | read/write |  |
| `IsOutOfDate` | `Boolean` | read-only |  |
| `IsFrozen` | `Boolean` | read/write |  |
| `Status` | [AssemblyCopyStatusConstants](enums.md#assemblycopystatusconstants) | read-only |  |
| `AssemblyCopyType` | [AssemblyCopyTypeConstants](enums.md#assemblycopytypeconstants) | read-only |  |
| `Name` | `String` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Update()` | `void` |  |
| `GetDefinition([in,out] inputOccs As SAFEARRAY(Object)*, [in,out] outputOccs As SAFEARRAY(Object)*, [[in,out] actionEnums As Variant*], [[in,out] planeEnums As Variant*], [[in,out] userEnums As Variant*])` | `void` |  |
| `GetMultibodyDefinition([in,out] inputFileNames As SAFEARRAY(Variant)*, [in,out] inputReferences As SAFEARRAY(Object)*, [in,out] outputOccs As SAFEARRAY(Object)*)` | `void` |  |
| `ChangeSource(FileName As String, SpecifiedComponentSelection As AssemblyCopyComponentConstants, [NumSpecifiedComponents As Variant], [SpecifiedComponents As Variant])` | `void` |  |
| `ComponentSettings(NumComponents As Long, [in,out] Components As SAFEARRAY(Object)*, [in,out] ActionConstants As SAFEARRAY(AssemblyCopyActionConstants)*, [PlaneConstants As Variant])` | `void` |  |
