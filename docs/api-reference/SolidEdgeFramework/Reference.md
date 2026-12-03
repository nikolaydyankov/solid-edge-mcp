<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Reference

## Reference

*dispinterface* · `{8FF2DD02-19B3-11D1-AEAF-08003616CE02}`

Represents an object that references another object (a part or assembly, for example).

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Object` | `Object` | read-only | Returns the dispatch interface associated with the site. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [ObjectType](enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `ImmediateParent` | `Object` | read-only | Returns the immediate parent for the referenced object. |
| `Style` | `String` | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetMatrix([in,out] Matrix As SAFEARRAY(Double)*)` | `void` | Returns the transformation matrix for the referenced Occurrence or Reference object. |
| `GetOccurrencesInPath([out] TopOccurrence As Object*, [out] NumSubOccurrencesInPath As Long*, [out] NumBoundSubOccurrencesInPath As Long*, [in,out] BoundSubOccurrencesInPath As SAFEARRAY(Object)*)` | `void` |  |
