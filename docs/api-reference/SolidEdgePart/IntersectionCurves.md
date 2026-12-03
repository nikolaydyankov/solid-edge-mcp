<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / IntersectionCurves

## IntersectionCurves

*dispinterface* · `{FE8A9CA0-90EA-11D1-A24E-0800362BDC02}`

Represents a collection of IntersectionCurve objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [IntersectionCurve*](IntersectionCurve.md) | The items in a collection. |
| `Add(FaceSet1 As Object, FaceSet2 As Object)` | [IntersectionCurve*](IntersectionCurve.md) | Adds an occurrence of the referenced object. |
