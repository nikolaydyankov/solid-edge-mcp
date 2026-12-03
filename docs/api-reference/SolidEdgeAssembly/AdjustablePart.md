<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AdjustablePart

## AdjustablePart

*dispinterface* · `{E0DB57E8-57C9-44C2-8F02-BDABDD85060E}`

Adjustable part object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Occurrence` | [Occurrence*](Occurrence.md) | read-only | Returns the Part object. |
| `AdjustToFit` | `Boolean` | read/write |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetAdjustables(NumberOfEntries As Long, [in,out] PartVariables As SAFEARRAY(Object)*, [in,out] AsmVariables As SAFEARRAY(Variant)*)` | `void` | Returns the adjustable values. |
| `SetAdjustables(NumberOfEntries As Long, [in,out] PartVariables As SAFEARRAY(Object)*, [in,out] AsmVariables As SAFEARRAY(Variant)*)` | `void` | Sets the adjustable values. |
| `Delete()` | `void` | Delets the adjustable part object. |
| `GetTube()` | [Tube*](Tube.md) |  |
