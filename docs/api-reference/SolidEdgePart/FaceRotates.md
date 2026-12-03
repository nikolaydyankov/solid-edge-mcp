<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FaceRotates

## FaceRotates

*dispinterface* · `{77E46F24-8174-423E-A76D-BEEF66733765}`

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
| `Item(index As Variant)` | [FaceRotate*](FaceRotate.md) |  |
| `Add(FacesToBeRotated As Object, FaceRotateType As FaceRotateConstants, BlendRecreation As FaceRotateConstants, startPointFor2PointAxis As Object, endPointFor2PointAxis As Object, axisObject As Object, axisStartOrEnd As FaceRotateConstants, Angle As Double)` | [FaceRotate*](FaceRotate.md) |  |
| `AddEx(NumFaces As Long, FacesToBeRotated As SAFEARRAY(Object)*, FaceRotateType As FaceRotateConstants, MoveConnectedFaceType As MoveConnectedFaceTypes, MovePrecedenceType As MovePrecedenceConstants, NumOfLiveRules As Long, LiveRules As SAFEARRAY(LiveRulesConstants)*, LiveRulesOnOff As SAFEARRAY(Boolean)*, BlendRecreation As FaceRotateConstants, startPointFor2PointAxis As Object, endPointFor2PointAxis As Object, axisObject As Object, axisStartOrEnd As FaceRotateConstants, Angle As Double)` | [FaceRotate*](FaceRotate.md) |  |
