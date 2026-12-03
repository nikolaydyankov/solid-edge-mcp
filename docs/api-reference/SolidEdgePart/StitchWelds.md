<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / StitchWelds

## StitchWelds

*dispinterface* · `{970EA2D5-64FA-4CC2-AC71-5749E56D6E16}`

Represents a collection of StitchWeld objects.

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
| `Item(index As Variant)` | [StitchWeld*](StitchWeld.md) | The items in a collection. |
| `Add(NumberOfStitchPaths As Long, StitchWeldPaths As SAFEARRAY(Object)*, StartVertices As SAFEARRAY(Object)*, DirectionEdgeForClosedStitchWeldPaths As SAFEARRAY(Object)*, StitchDirections As SAFEARRAY(FeaturePropertyConstants)*, StitchWeldType As StitchWeldType, StitchWeldAnnotationFormat As StitchWeldAnnotationFormat, StartOffsetLength As Double, EndOffsetLength As Double, BeadMaterialLength As Double, GapLength As Double, StitchWeldStyleName As String)` | [StitchWeld*](StitchWeld.md) | Adds an occurrence of the referenced object. |
