<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Cable

## Cable

*dispinterface* · `{D6C0379E-C428-421C-869A-3F2AC94DFB7D}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `UseGlobalAdders` | `Boolean` | read/write |  |
| `TrueLength` | `Double` | read-only |  |
| `CutLength` | `Double` | read-only |  |
| `Mass` | `Double` | read-only |  |
| `AssemblyProperty` | [AssemblyProperty*](AssemblyProperty.md) | read-only |  |
| `Type` | [HarnessTypeConstants](enums.md#harnesstypeconstants) | read-only |  |
| `Name` | `String` | read/write |  |
| `Color` | `Long` | read/write |  |
| `Description` | `String` | read/write |  |
| `OuterDiameter` | `Double` | read/write |  |
| `PartNumber` | `String` | read/write |  |
| `LinearDensity` | `Double` | read/write |  |
| `MinimumBendRadius` | `Double` | read/write |  |
| `Diameter` | `Double` | read/write |  |
| `Gage` | `String` | read/write |  |
| `NumberOfConductors` | `Long` | read/write |  |
| `MaterialType` | `String` | read/write |  |
| `Material` | `String` | read/write |  |
| `FromTerminalName` | `String` | read/write |  |
| `ToTerminalName` | `String` | read/write |  |
| `FromComponentName` | `String` | read/write |  |
| `ToComponentName` | `String` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetPaths([out] NumberOfPaths As Long*, [in,out] PathArray As SAFEARRAY(Object)*, [in,out] PathDirectionArray As SAFEARRAY(Boolean)*)` | `void` |  |
| `GetAllPaths([out] NumberOfPaths As Long*, [in,out] PathArray As SAFEARRAY(Object)*)` | `void` |  |
| `GetOuterConductors([out] NumberOfConductors As Long*, [in,out] ConductorArray As SAFEARRAY(Object)*)` | `void` |  |
| `GetTopMostConductors([out] NumberOfConductors As Long*, [in,out] ConductorArray As SAFEARRAY(Object)*)` | `void` |  |
| `GetEndPoints([out] dStartX As Double*, [out] dStartY As Double*, [out] dStartZ As Double*, [out] dEndX As Double*, [out] dEndY As Double*, [out] dEndZ As Double*)` | `void` |  |
| `Remove(NumberOfConductors As Long, ConductorArray As SAFEARRAY(Object)*)` | `void` |  |
| `Delete()` | `void` |  |
| `GetAdders([out] dSlackAdder As Double*, [out] dPureAdder As Double*, [out] dHoleDiameterAdder As Double*, [out] dBundleDiameterAdder As Double*)` | `void` |  |
| `SetAdders(dSlackAdder As Double, dPureAdder As Double, dHoleDiameterAdder As Double, dBundleDiameterAdder As Double)` | `void` |  |
| `CreatePhysicalConductor()` | `void` |  |
| `DeletePhysicalConductor()` | `void` |  |
| `GetWires([out] NumberOfWires As Long*, [in,out] WireArray As SAFEARRAY(Object)*)` | `void` |  |
| `Edit(NumberOfPaths As Long, PathArray As SAFEARRAY(Object)*, PathDirectionArray As SAFEARRAY(Boolean)*, NumberOfWires As Long, WireArray As SAFEARRAY(Object)*, SplitPathArray As SAFEARRAY(Object)*, SplitPathDirectionArray As SAFEARRAY(Boolean)*)` | `void` |  |
