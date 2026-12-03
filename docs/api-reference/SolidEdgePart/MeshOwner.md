<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / MeshOwner

## MeshOwner

*dispinterface* · `{6064B5A1-0A87-4371-944F-049787A8A76E}`

Study Owner Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `ShowMesh` | `Long` | read/write | Show or Hide Mesh. |
| `PrepareGeometrySize` | `Double` | read/write | Sets and gets size for prepare geometry. |
| `PrepareGeometryForMeshing` | `Boolean` | read/write | Sets and gets Geometry Preparation for meshing |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [MeshControl*](MeshControl.md) | Get constraint object from constraintowner. The count strats from 1. |
| `SetMeshSize(dMeshSize As Double)` | `void` | Set mesh size. |
| `GetMeshSize([out] dMeshSize As Double*)` | `void` | Get current mesh size. |
| `AddMeshControl(arrstudyGeomProxies As SAFEARRAY(Object)*, iMeshCtrlType As Int, iMCtrlSizeType As Int, dMCtrlSize As Double, dMCtrlSizeCustom As Double, dMCtrlTetGRatio As Double, bMidSideNodes As Boolean, iSurfElemType As Int, dMCtrlElemSize As Double, bUseNumElements As Boolean, iNumElements As Int, bUseElemsOnLines As Boolean, iNumElemsOnLines As Int, bUseElemsOnClosedE As Boolean, iNumElemsOnClosedE As Int, bUseElemsOnOtherE As Boolean, iNumElemsOnOtherE As Int, [out] ppMeshCtrl As Object*)` | `void` | Add a mesh control – body/edge/face. |
| `EditMeshControl(arrstudyGeomProxies As SAFEARRAY(Object)*, iMeshCtrlType As Int, iMCtrlSizeType As Int, dMCtrlSize As Double, dMCtrlSizeCustom As Double, dMCtrlTetGRatio As Double, bMidSideNodes As Boolean, iSurfElemType As Int, dMCtrlElemSize As Double, bUseNumElements As Boolean, iNumElements As Int, bUseElemsOnLines As Boolean, iNumElemsOnLines As Int, bUseElemsOnClosedE As Boolean, iNumElemsOnClosedE As Int, bUseElemsOnOtherE As Boolean, iNumElemsOnOtherE As Int, ppMeshCtrl As Object)` | `void` | Modify various parameters like growth ratio, number of elements, mesh control size type etc of a mesh control. |
| `SetMeshOptions(bUseMinElemsOnEdge As Boolean, iMinElemsOnEdge As Int, bUseMaxAngleTol As Boolean, dMaxAngleTol As Double, bUseMaxElemSFeat As Boolean, iMaxElemSFeat As Int, bUseMaxSizeSFeat As Boolean, dMaxSizeSFeat As Double, bUseGrowthFactor As Boolean, dGrowthFactor As Double, bUseRefinementRatio As Boolean, dRefinementRatio As Double, bRefineSurfMesh As Boolean, bMidNodesOnSurface As Boolean, bLimitMidNodeDAngle As Boolean, dMaxAngle As Double, bMappedMeshingSurf As Boolean, bPostMeshCleanup As Boolean, iQuadEdgeLayers As Int, bSmoothingLaplacian As Boolean, iMaxIterations As Int, dSmoothTo As Double)` | `void` | Set mesh options. |
| `GetMeshOptions([out] bUseMinElemsOnEdge As Boolean*, [out] iMinElemsOnEdge As Int*, [out] bUseMaxAngleTol As Boolean*, [out] dMaxAngleTol As Double*, [out] bUseMaxElemSFeat As Boolean*, [out] iMaxElemSFeat As Int*, [out] bUseMaxSizeSFeat As Boolean*, [out] dMaxSizeSFeat As Double*, [out] bUseGrowthFactor As Boolean*, [out] dGrowthFactor As Double*, [out] bUseRefinementRatio As Boolean*, [out] dRefinementRatio As Double*, [out] bRefineSurfMesh As Boolean*, [out] bMidNodesOnSurface As Boolean*, [out] bLimitMidNodeDAngle As Boolean*, [out] dMaxAngle As Double*, [out] bMappedMeshingSurf As Boolean*, [out] bPostMeshCleanup As Boolean*, [out] iQuadEdgeLayers As Int*, [out] bSmoothingLaplacian As Boolean*, [out] iMaxIterations As Int*, [out] dSmoothTo As Double*)` | `void` | Get mesh options. |
| `DeleteAllMesh()` | `void` | Deletes all mesh. |
| `GetMeshSizeValue([out] dMeshSizeValue As Double*)` | `void` | Get current mesh size value. |
| `SetMeshSizeValue(dMeshSizeValue As Double)` | `void` | Set mesh size value. |
| `SetMesherType(eMesherType As FEAMesherType_Auto)` | `void` | Sets the mesher type. |
| `GetMesherType([out] eMesherType As FEAMesherType_Auto*)` | `void` | Gets the mesher type |
| `SetBodyMesherOptions(bUsePointsAroundCircle As Boolean, iPointsAroundCircle As Int, bUseMinElemSizeFactor As Boolean, iMinElemSizeFactor As Int, bUseGrowthFactor As Boolean, dGrowthFactor As Double, bUseMaxPointAroundCircle As Boolean, iMaxPointAroundCircle As Int, bUseProximityRefinement As Boolean, bUseElementsAcross As Boolean, iUseElementsAcross As Int, bUseMaxSearchDist As Boolean, dUseMaxSearchDist As Double)` | `void` | Sets the body mesher options. |
| `GetBodyMesherOptions([out] bUsePointsAroundCircle As Boolean*, [out] iPointsAroundCircle As Int*, [out] bUseMinElemSizeFactor As Boolean*, [out] iMinElemSizeFactor As Double*, [out] bUseGrowthFactor As Boolean*, [out] dGrowthFactor As Double*, [out] bUseMaxPointAroundCircle As Boolean*, [out] iMaxPointAroundCircle As Int*, [out] bUseProximityRefinement As Boolean*, [out] bUseElementsAcross As Boolean*, [out] iUseElementsAcross As Int*, [out] bUseMaxSearchDist As Boolean*, [out] dUseMaxSearchDist As Double*)` | `void` | Gets the body mesher options |
