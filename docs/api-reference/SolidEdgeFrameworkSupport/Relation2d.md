<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Relation2d

## Relation2d

*dispinterface* · `{1CB73367-A62A-11CE-B05B-08003601DD4B}`

Controls the graphic behavior of one or more graphic objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Select()` | `void` | Selects the referenced object in the active window. |
| `GetRelatedObjectCount([out] Count As Long*)` | `void` | Returns the number of objects to that are associated with the referenced Relation2d object. |
| `GetRelatedObject(Index As Long, [out] GraphicObject As Object*, [out] Keypoint_Index As Long*)` | `void` | Returns an object and its key point index at a given index. |
| `GetRelatedObjectSourceEntities(Index As Long, [in,out] SourceEntities As SAFEARRAY(Object)*)` | `void` |  |
