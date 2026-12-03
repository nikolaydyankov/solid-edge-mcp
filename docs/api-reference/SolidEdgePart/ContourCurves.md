<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ContourCurves

## ContourCurves

*dispinterface* · `{8982ACD2-55F0-4785-90D2-4D68013863C8}`

Represents a collection of ContourCurve objects.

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
| `Item(index As Variant)` | [ContourCurve*](ContourCurve.md) | The items in a collection. |
| `Add(NumFacesOnWhichCurveNeedsToBeDrawn As Long, FacesOnWhichTheCurveIsDarwn As SAFEARRAY(Object)*, NumPoints As Long, PointSet As SAFEARRAY(Double)*, FaceOrEdgeOnWhichNodePointsAreDefined As SAFEARRAY(Object)*, bOpen As Boolean)` | [ContourCurve*](ContourCurve.md) | Adds an occurrence of the referenced object. |
