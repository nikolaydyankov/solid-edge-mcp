<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / ArcSegment

## ArcSegment

*dispinterface* · `{94F30B5A-2987-11D3-9879-0060B0C335A5}`

Represents an occurrence of an ArcSegment element in an Assembly document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Radius` | `Double` | read/write | Returns the radius of the referenced object. |
| `SweepAngle` | `Double` | read/write | Sets and returns the angle, in radians, at which the arc ends along a circle or ellipse with regard to the major axis of the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetStartPoint([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the coordinates of the start point for the referenced object. |
| `SetStartPoint(x As Double, y As Double, z As Double)` | `void` | Relocates the starting point of the referenced object. |
| `GetEndPoint([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the coordinates of the end point of the referenced object. |
| `SetEndPoint(x As Double, y As Double, z As Double)` | `void` | Sets the x and y values of the end point for the referenced object. |
