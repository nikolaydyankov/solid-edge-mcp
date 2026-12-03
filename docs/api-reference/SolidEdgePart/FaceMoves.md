<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FaceMoves

## FaceMoves

*dispinterface* · `{57A9714D-8540-44BA-94BA-26D9F80E0B84}`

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
| `Item(index As Variant)` | [FaceMove*](FaceMove.md) |  |
| `Add(FacesToBeMoved As Object, FaceMoveType As FaceMoveConstants, BlendRecreation As FaceMoveConstants, startPointFor2PointVector As Object, endPointFor2PointVector As Object, faceAlongWhoseNormalToMove As Object, edgeAlongWhoseDirectionToMove As Object, planeInWhichToMove As Object, AlongOrReverseVector As FaceMoveConstants, FromPoint As Object, ExtensionDistance As Double, ToKeyPoint As Object, OffsetDistanceFromKeyPoint As Double, OffsetAlongOrReverseVector As FaceMoveConstants)` | [FaceMove*](FaceMove.md) |  |
| `AddEx(NumFaces As Long, FacesToBeMoved As SAFEARRAY(Object)*, FaceMoveType As FaceMoveConstants, MoveConnectedFaceType As MoveConnectedFaceTypes, MovePrecedenceType As MovePrecedenceConstants, NumOfLiveRules As Long, LiveRules As SAFEARRAY(LiveRulesConstants)*, LiveRulesOnOff As SAFEARRAY(Boolean)*, BlendRecreation As FaceMoveConstants, startPointFor2PointVector As Object, endPointFor2PointVector As Object, faceAlongWhoseNormalToMove As Object, edgeAlongWhoseDirectionToMove As Object, planeInWhichToMove As Object, AlongOrReverseVector As FaceMoveConstants, FromPoint As Object, ExtensionDistance As Double, ToKeyPoint As Object, OffsetDistanceFromKeyPoint As Double, OffsetAlongOrReverseVector As FaceMoveConstants)` | [FaceMove*](FaceMove.md) |  |
