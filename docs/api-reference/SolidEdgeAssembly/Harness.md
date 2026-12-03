<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Harness

## Harness

*dispinterface* · `{FE65FC82-85A6-4E05-AFBE-2C3691501058}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Wires` | [Wires*](Wires.md) | read-only |  |
| `Cables` | [Cables*](Cables.md) | read-only |  |
| `Bundles` | [Bundles*](Bundles.md) | read-only |  |
| `Splices` | [Splices*](Splices.md) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetTopMostConductors([out] NumberOfConductors As Long*, [in,out] ConductorArray As SAFEARRAY(Object)*)` | `void` |  |
| `SaveAsEcad([out] HarnessSaveAsEcadStatus As HarnessSaveAsEcadStatusConstants*, CompanyName As String, [ComponentFilePath As Variant], [ConnectionFilePath As Variant])` | `void` | Saves wire harness component and connection list files for input to an Ecad system |
| `CreatePhysicalConductor()` | `void` |  |
| `DeletePhysicalConductor()` | `void` |  |
| `SaveAsHarnessTopology([out] SaveAsHarnessTopologyStatus As SaveAsHarnessTopologyStatusConstants*, HarnessFilePath As Variant)` | `void` |  |
| `SaveAsHarnessTopologyEx([out] SaveAsHarnessTopologyStatus As SaveAsHarnessTopologyStatusConstants*, HarnessFilePath As Variant, SaveAsHarnessFileFormat As SaveAsHarnessFileFormats)` | `void` |  |
