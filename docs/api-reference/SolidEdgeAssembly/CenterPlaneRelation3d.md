<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / CenterPlaneRelation3d

## CenterPlaneRelation3d

*dispinterface* · `{345B0E81-661F-41E2-8B75-7170635277E1}`

Defines a center-plane relationship between objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Status` | [Relation3dStatusConstants](enums.md#relation3dstatusconstants) | read-only | Returns the status of the specified object. |
| `DetailedStatus` | [Relation3dDetailedStatusConstants](enums.md#relation3ddetailedstatusconstants) | read-only | Returns the detailed status of the Relation3d object. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Select(Replace As Boolean)` | `void` | Selects the referenced object in the active window. |
| `Flip()` | `void` |  |
| `GetElement1([out] IsTopologyReference As Boolean*)` | `Object` | Returns the first element in this relationship. |
| `GetElement2([out] IsTopologyReference As Boolean*)` | `Object` | Returns the second element in this relationship. |
| `GetElement3([out] IsTopologyReference As Boolean*)` | `Object` | Returns the third element in this relationship. |
| `GetElement4([out] IsTopologyReference As Boolean*)` | `Object` | Returns the fourth element in this relationship. |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
