<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / MeshControl

## MeshControl

*dispinterface* · `{46FF6A2E-44A6-4E94-85D8-23F1A296D7C0}`

Study Owner Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Delete  a particular mesh control. |
| `SetMeshControlOptions(iMeshCtrlType As Int, iMCtrlSizeType As Int, dMCtrlSize As Double, dMCtrlSizeCustom As Double, dMCtrlTetGRatio As Double, bMidSideNodes As Boolean, iSurfElemType As Int, dMCtrlElemSize As Double, bUseNumElements As Boolean, iNumElements As Int, bUseElemsOnLines As Boolean, iNumElemsOnLines As Int, bUseElemsOnClosedE As Boolean, iNumElemsOnClosedE As Int, bUseElemsOnOtherE As Boolean, iNumElemsOnOtherE As Int)` | `void` | Set various options like mesh control size type,  custom size, and surface element type etc of a mesh control. |
| `GetMeshControlOptions([out] iMeshCtrlType As Int*, [out] iMCtrlSizeType As Int*, [out] dMCtrlSize As Double*, [out] dMCtrlSizeCustom As Double*, [out] dMCtrlTetGRatio As Double*, [out] bMidSideNodes As Boolean*, [out] iSurfElemType As Int*, [out] dMCtrlElemSize As Double*, [out] bUseNumElements As Boolean*, [out] iNumElements As Int*, [out] bUseElemsOnLines As Boolean*, [out] iNumElemsOnLines As Int*, [out] bUseElemsOnClosedE As Boolean*, [out] iNumElemsOnClosedE As Int*, [out] bUseElemsOnOtherE As Boolean*, [out] iNumElemsOnOtherE As Int*)` | `void` | Get various options like mesh control size type,  custom size, and surface element type etc of a mesh control. |
| `GetMeshControlType([out] eMeshControlType As MeshControlType_Auto*)` | `void` | Returns mesh control type |
| `GetGeometries([out] aGeometries As SAFEARRAY(Object)*)` | `void` | Return geometries that control the mesh |
| `SetGeometries(aGeometries As SAFEARRAY(Object)*)` | `void` | Set mesh control geometry (Body/edge/face). |
