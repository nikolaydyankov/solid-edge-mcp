<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / KeyPointCurves

## KeyPointCurves

*dispinterface* · `{D05CD4B2-A3D6-11D3-AF0F-00500471C49E}`

Represents a collection of KeyPointCurve objects.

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
| `Item(index As Variant)` | [KeyPointCurve*](KeyPointCurve.md) | The items in a collection. |
| `Add(NumEdges As Long, EdgeSet As SAFEARRAY(Object)*, KeyPointTypeConstants As SAFEARRAY(KeyPointType)*, StartpointEndType As KeypointEndConditionConstants, [EndpointEndType As Variant])` | [KeyPointCurve*](KeyPointCurve.md) | Adds an occurrence of the referenced object. |
| `AddEx(NumPoints As Long, PointTypeConstants As SAFEARRAY(PointTypeConstants)*, EdgeSet As SAFEARRAY(Object)*, KeyPointTypeConstants As SAFEARRAY(KeyPointType)*, Array As SAFEARRAY(Double)*, StartpointEndType As KeypointEndConditionConstants, [EndpointEndType As Variant])` | [KeyPointCurve*](KeyPointCurve.md) | Adds an occurrence of the referenced object. |
| `Add3(NumPoints As Long, PointTypeConstants As SAFEARRAY(PointTypeConstants)*, EdgeSet As SAFEARRAY(Object)*, KeyPointTypeConstants As SAFEARRAY(KeyPointType)*, posArray As SAFEARRAY(Double)*, StartpointEndType As KeypointEndConditionConstants, startFaceForNormalOption As Object, StartpointMagnitude As Double, EndpointEndType As KeypointEndConditionConstants, endFaceForNormalOption As Object, EndpointMagnitude As Double)` | [KeyPointCurve*](KeyPointCurve.md) | Adds an occurrence of the referenced object. |
