<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PartStitchWelds

## PartStitchWelds

*dispinterface* · `{C23C86BD-3C88-4150-9007-7F0F2AFB948D}`

Represents a collection of PartStitchWeld objects.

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
| `Item(index As Variant)` | [PartStitchWeld*](PartStitchWeld.md) | The items in a collection. |
| `Add(NumberOfStitchPaths As Long, PartStitchWeldPaths As SAFEARRAY(Object)*, StartVertices As SAFEARRAY(Object)*, DirectionEdgeForClosedPartStitchWeldPaths As SAFEARRAY(Object)*, StitchDirections As SAFEARRAY(FeaturePropertyConstants)*, PartStitchWeldType As StitchWeldType, PartStitchWeldAnnotationFormat As StitchWeldAnnotationFormat, StartOffsetLength As Double, EndOffsetLength As Double, BeadMaterialLength As Double, GapLength As Double, PartStitchWeldStyleName As String)` | [PartStitchWeld*](PartStitchWeld.md) | Adds an occurrence of the referenced object. |
