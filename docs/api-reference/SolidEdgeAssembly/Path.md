<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Path

## Path

*dispinterface* · `{553CADF8-5004-43E0-B22F-A592EDEB9F5A}`

Represents an occurrence of a curve segment element.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read-only | Returns the name of the referenced object. |
| `Status` | `Long` | read-only | Returns the status of the specified object. |
| `EndParentEdge` | `Object` | read-only | Sets and returns the Edge object from which the last keypoint in the curve was derived for the referenced Path object. |
| `EndpointEndCondition` | [KeypointEndConditionConstants](../SolidEdgePart/enums.md#keypointendconditionconstants) | read-only | Sets and returns the end condition of the last keypoint in the curve for the referenced Path object. |
| `EndpointMagnitude` | `Double` | read-only | Sets and returns the direction and degree of influence of the EndpointEdge on the curvature of the curve at the endpoint. |
| `StartParentEdge` | `Object` | read-only | Sets and returns the Edge object from which the first keypoint in the curve was derived for the referenced Path object. |
| `StartpointEndCondition` | [KeypointEndConditionConstants](../SolidEdgePart/enums.md#keypointendconditionconstants) | read-only | Sets and returns the end condition of the first keypoint in the curve for the referenced Path object. |
| `StartpointMagnitude` | `Double` | read-only | Sets and returns the direction and degree of influence of the StartpointEdge on the curvature of the curve at the startpoint. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `InsertKeyPoint(EdgeToInsert As Object, KeypointConstant As KeyPointType, KeypointIndexToInsertBefore As Long)` | `void` | Inserts a keypoint in the referenced curve before a specified point. |
| `InserttCylinderAxis(CylinderFace As Object, CylinderEdge As Object, KeypointIndexToInsertBefore As Long)` | `void` |  |
| `InsertSpacePoint(XPos As Double, YPos As Double, ZPos As Double, KeypointIndexToInsertBefore As Long)` | `void` |  |
| `RemovePoint(KeypointIndex As Long)` | `void` | Removes a keypoint from the curve for the referenced Path object. |
| `GetAllPoints([out] NumPoints As Long*, [in,out] PointPositions As SAFEARRAY(Double)*)` | `void` |  |
| `GetEndPoints([in,out] EndPointPositions As SAFEARRAY(Double)*)` | `void` |  |
| `GetLength([in,out] PathLength As Double*)` | `void` |  |
| `SetFixedLength(dCurveLength As Double, FixedLengthConstraintDirection As SEFixedLengthConstraintDirection, ConstraintGeometry As Object)` | `void` |  |
| `GetFixedLength([out] pdCurveLength As Double*, [out] pFixedLengthConstraintDirection As SEFixedLengthConstraintDirection*, [out] pConstraintGeometry As Object*)` | `void` |  |
| `EditSpacePoint(KeypointIndexToEdit As Long, XPos As Double, YPos As Double, ZPos As Double)` | `void` |  |
| `SplitPath(XPos As Double, YPos As Double, ZPos As Double, [out] pNewPath As Object*)` | `void` |  |
