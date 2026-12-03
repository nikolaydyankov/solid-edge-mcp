<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / LineSegment

## LineSegment

*dispinterface* · `{56A41244-9B92-11D3-8FD4-00C04FA15548}`

Represents an occurrence of a LineSegment element in an Assembly document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetStartPoint([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the coordinates of the start point for the referenced object. |
| `GetEndPoint([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the coordinates of the end point of the referenced object. |
| `SetStartPoint(x As Double*, y As Double*, z As Double*)` | `void` | Relocates the starting point of the referenced object. |
| `SetEndPoint(x As Double*, y As Double*, z As Double*)` | `void` | Sets the x and y values of the end point for the referenced object. |
| `SplitAtPoint(x As Double, y As Double, z As Double, [[out] OtherSplitElement As Variant*])` | `void` |  |
