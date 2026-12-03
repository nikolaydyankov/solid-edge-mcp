<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / AdjustableDefinition

## AdjustableDefinition

*dispinterface* · `{9E989FAC-FDC3-4944-AAED-9C9A42AC84E6}`

Adjustable Definition object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `AdjustToFit` | `Boolean` | read/write |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetAdjustables([out] NumberOfEntries As Long*, [in,out] Variables As SAFEARRAY(Object)*, [in,out] Notes As SAFEARRAY(String)*)` | `void` | Gets the adjustable values of Adjustable Definition object. |
| `SetAdjustables(NumberOfEntries As Long, [in,out] Variables As SAFEARRAY(Object)*, [in,out] Notes As SAFEARRAY(String)*)` | `void` | Sets the adjustable values of Adjustable Definition object. |
| `RemoveAllAdjustables()` | `void` | Removes all adjustable values of Adjustable Definition object. |
| `Delete()` | `void` | Deletes Adjustable Definition object. |
