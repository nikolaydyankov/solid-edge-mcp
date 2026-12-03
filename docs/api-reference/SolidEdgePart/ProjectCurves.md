<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ProjectCurves

## ProjectCurves

*dispinterface* · `{D6F83587-C635-11D2-BDCB-0800360D1403}`

Represents a collection of ProjectCurves objects.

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
| `Item(index As Variant)` | [ProjectCurve*](ProjectCurve.md) | The items in a collection. |
| `Add(Curve As Object, Secondary As Object, RefPlane As Object, ProjectDir As FeaturePropertyConstants, ProjectOption As FeaturePropertyConstants)` | [ProjectCurve*](ProjectCurve.md) | Adds an occurrence of the referenced object. |
| `AddPoint(AnyEdgeToDefineOrigin As Object, KeyPointFlags As KeyPointType, Secondary As Object, RefPlane As Object, ProjectDir As FeaturePropertyConstants, ProjectOption As FeaturePropertyConstants, dXDim As Double, dYDim As Double, dZDim As Double, nPrimary As Int)` | [ProjectCurve*](ProjectCurve.md) | Adds an occurrence of the referenced object. |
| `AddArray(Curves As SAFEARRAY(Object)*, Secondaries As SAFEARRAY(Object)*, RefPlane As Object, ProjectDir As FeaturePropertyConstants, ProjectOption As FeaturePropertyConstants)` | [ProjectCurve*](ProjectCurve.md) | Adds an occurrence of the referenced object. |
