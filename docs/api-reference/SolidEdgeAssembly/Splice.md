<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Splice

## Splice

*dispinterface* · `{BD16BBB7-C509-46E9-BB5C-F05CF0284849}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Gage` | `String` | read/write |  |
| `MaterialType` | `String` | read/write |  |
| `Material` | `String` | read/write |  |
| `AssemblyProperty` | [AssemblyProperty*](AssemblyProperty.md) | read-only |  |
| `Type` | [HarnessTypeConstants](enums.md#harnesstypeconstants) | read-only |  |
| `Name` | `String` | read/write |  |
| `Color` | `Long` | read/write |  |
| `Description` | `String` | read/write |  |
| `OuterDiameter` | `Double` | read/write |  |
| `PartNumber` | `String` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetOuterConductors([out] NumberOfConductors As Long*, [in,out] ConductorArray As SAFEARRAY(Object)*)` | `void` |  |
| `GetTopMostConductors([out] NumberOfConductors As Long*, [in,out] ConductorArray As SAFEARRAY(Object)*)` | `void` |  |
| `Remove(NumberOfConductors As Long, ConductorArray As SAFEARRAY(Object)*)` | `void` |  |
| `Delete()` | `void` |  |
| `CreatePhysicalConductor()` | `void` |  |
| `DeletePhysicalConductor()` | `void` |  |
| `GetSplicePosition([out] dSpliceX As Double*, [out] dSpliceY As Double*, [out] dSpliceZ As Double*)` | `void` |  |
| `GetConductors([out] NumberOfConductors As Long*, [in,out] ConductorArray As SAFEARRAY(Object)*)` | `void` |  |
| `AddConductors(NumberOfConductors As Long, ConductorArray As SAFEARRAY(Object)*)` | `void` |  |
| `Edit(dSpliceX As Double, dSpliceY As Double, dSpliceZ As Double, NumberOfConductors As Long, ConductorArray As SAFEARRAY(Object)*)` | `void` |  |
