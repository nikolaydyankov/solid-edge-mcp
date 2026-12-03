<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / RigidSetRelation3d

## RigidSetRelation3d

*dispinterface* · `{1C8D5564-D410-4836-A81A-5498B15FE9E5}`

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
| `IsMember(Occurrence As Object)` | `Boolean` | read-only | Returns whether or not an occurrence is a member of the rigid set. |
| `OccurrenceCount` | `Long` | read-only | Returns the number of occurrences in the rigid set. |
| `Occurrences` | `SAFEARRAY(Object)` | read-only | Returns the occurrences that are members of the rigid set. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Select(Replace As Boolean)` | `void` | Selects the referenced object in the active window. |
| `AddOccurrence(Occurrence As Object)` | `void` | Adds an occurrence to the rigid set. |
| `RemoveOccurrence(Occurrence As Object)` | `void` | Removes an occurrence from the rigid set. |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
