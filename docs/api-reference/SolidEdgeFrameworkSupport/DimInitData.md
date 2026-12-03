<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / DimInitData

## DimInitData

*dispinterface* · `{8D73E634-9DEB-4E69-BFC4-5FEDC46E78CE}`

Stores the data required to create a dimension.  Use with AddDimension() method.  This is the only way to create PMI dimensions.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetType(DimensionType As DimTypeConstants)` | `void` | Sets the type of dimension. |
| `SetAxisMode(AxisMode As DimAxisModeConstants)` | `void` | Sets the axis mode.  Not used when creating a Chamfer Dimension, use SetChamferAxisMode instead. |
| `SetChamferAxisMode(chamferAxisMode As DimChamferModeConstants)` | `void` | Sets the chamfer axis mode.  Use when creating a Chamfer Dimension. |
| `SetNumberOfParents(numberOfParents As Int)` | `void` | Sets the number of parents with which the dimension will be created. |
| `SetParentByIndex(Index As Int, Object As Object, IsKeyPoint As Boolean, IsIntersection As Boolean, IsTangentPoint As Boolean, UseVirtualVertex As Boolean, x As Double, y As Double, z As Double)` | `void` | Sets parent data. Object must be 2d geometry, reference, or edge or vertex (for PMI). For coordinate dimensions (except the origin), the first parent must be a dimension object that belongs to the group. UseVirtualVertex is used for PMI. |
| `ClearParents()` | `void` | Clears the parent data and sets the number of parents to zero. Use between calls to CreateDimension. |
| `ClearCreationData()` | `void` | Resets all the data in this DimInitData object. |
| `SetAxis(Axis As Object)` | `void` | Sets the dimension axis and will be used by explicit axis dimensions. The axis mode can be set by using the method SetAxisMode. |
| `ClearAxis()` | `void` | Clears the dimension axis. |
| `SetPlane(Plane As Object)` | `void` | Sets the plane in which the dimension will be created.  This is used only for creating PMI dimensions. (XY plane is the default plane) |
| `ClearPlane()` | `void` | Clears the dimension plane. |
| `SetAngularCoordinateCounterClockwise(bCounterClockWise As Boolean)` | `void` | Set TRUE to create an angular dimension that reads counterclockwise. This is specific to angular coordinate dimensions. |
| `SetDimPositionMode(bPositionDim As Boolean)` | `void` | Set TRUE to specify whether to use SetDimPosition value to  position the coordinate and angular coordinate dimensions when created.  Set FALSE to use default position. |
| `SetDimPosition(x As Double, y As Double, z As Double)` | `void` | Sets the position of the dimension. This works in conjunction with SetDimPositionMode. |
| `SetAngularCoordOrigin(bIsOriginDim As Boolean)` | `void` | Set TRUE if creating an angular coordinate origin dimension. |
| `SetTrue3DSketchDimension(bTrueDim As Boolean)` | `void` | Set TRUE to create a True dimension for a 3D sketch line or between 2 elements (one of which is a 3D sketch element). This is specific to 3D sketch dimensions. |
| `SetNormalDiameterMode(bNormalDiameterDim As Boolean)` | `void` | Set TRUE to create a normal C-Diameter dimension. |
