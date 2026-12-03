<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / CamFollowerRelation3d

## CamFollowerRelation3d

*dispinterface* · `{68C77A64-F099-4D24-9A33-E9F9540A5AD6}`

Defines a cam-follower relationship between two objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Status` | [Relation3dStatusConstants](enums.md#relation3dstatusconstants) | read-only | Returns the status of the specified object. |
| `DetailedStatus` | [Relation3dDetailedStatusConstants](enums.md#relation3ddetailedstatusconstants) | read-only | Returns the detailed status of the Relation3d object. |
| `Occurrence1` | [Occurrence*](Occurrence.md) | read-only | Returns the first Occurrence object for the referenced relationship object. |
| `Occurrence2` | [Occurrence*](Occurrence.md) | read-only | Returns the second Occurrence object for the referenced relationship object. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Select(Replace As Boolean)` | `void` | Selects the referenced object in the active window. |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
