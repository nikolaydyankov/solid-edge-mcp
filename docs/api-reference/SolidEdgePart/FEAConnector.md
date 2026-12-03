<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FEAConnector

## FEAConnector

*dispinterface* · `{80EBB532-CBBE-4FD6-865C-09A3F0BF0DDC}`

Study Owner Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Delete a particular connector. |
| `GetConnectorType([out] eConnectorType As FEAConnectorTypeEnum_Auto*)` | `void` | Get type of the connector, glue/linear. |
| `SetConnectorType(eConnectorType As FEAConnectorTypeEnum_Auto)` | `void` | Set type of the connector. |
| `GetConnectorValue([out] dConnectorValue As Double*)` | `void` | Get the coefficient of static friction value of a linear connector. |
| `SetConnectorValue(dConnectorValue As Double)` | `void` | Set the coefficient of static friction value of a linear connector. |
| `GetPenaltyValue([out] dConnectorValue As Double*)` | `void` | Get penalty value of a glue connector. |
| `SetPenaltyValue(dConnectorValue As Double)` | `void` | Set penalty value for a glue connector. |
| `GetMinSearchDistValue([out] dConnectorValue As Double*)` | `void` | Get minimum search distance value for a connector. |
| `SetMinSearchDistValue(dConnectorValue As Double)` | `void` | Set minimum search distance value for a connector. |
| `GetInitialPenetrationTypeValue([out] dConnectorValue As Double*)` | `void` |  |
| `SetInitialPenetrationTypeValue(dConnectorValue As Double)` | `void` |  |
| `GetMasterGeometries([out] arrMasterGeomProxies As SAFEARRAY(Object)*)` *(hidden)* | `void` | Get array of master geometry objects (edges/vertices). |
| `SetMasterGeometries(arrMasterGeomProxies As SAFEARRAY(Object)*)` *(hidden)* | `void` | Set master geometry objects (edges/vertices). |
| `GetSlaveGeometries([out] arrSlaveGeomProxies As SAFEARRAY(Object)*)` *(hidden)* | `void` | Get Slave geometry objects (edges/vertices). |
| `SetSlaveGeometries(arrSlaveGeomProxies As SAFEARRAY(Object)*)` *(hidden)* | `void` | Set slave geometry objects (edges/vertices). |
| `SetFlip(bFlip As Boolean)` | `void` | Flip connector direction. |
| `GetFlip([out] bFlip As Boolean*)` | `void` | Get current flip condition of connector. |
| `SetBoltConnectionOptions(dBoltDia As Double, dNutDia As Double, eBoltConnHoleType As FEABoltConnHoleTypeEnum_Auto, dwColorConnectorSymbol As ULong, dwConnectorProps As ULong, dConnectorBottomSearchDist As Double)` | `void` |  |
| `GetBoltConnectionOptions([out] dBoltDia As Double*, [out] dNutDia As Double*, [out] eBoltConnHoleType As FEABoltConnHoleTypeEnum_Auto*, [out] dwColorConnectorSymbol As ULong*, [out] dwConnectorProps As ULong*, [out] dConnectorBottomSearchDist As Double*)` | `void` | Create a new bolt connector |
| `SetShaftDiameter(dShaftDiameter As Double)` | `void` |  |
| `GetShaftDiameter([out] dShaftDiameter As Double*)` | `void` |  |
| `SetNutDiameter(dNutDiameter As Double)` | `void` |  |
| `GetNutDiameter([out] dNutDiameter As Double*)` | `void` |  |
| `SetBoltHeadDiameter(dBoltHeadDiameter As Double)` | `void` |  |
| `GetBoltHeadDiameter([out] dBoltHeadDiameter As Double*)` | `void` |  |
| `SetPreStressVal(dPreStressVal As Double)` | `void` |  |
| `GetPreStressVal([out] dPreStressVal As Double*)` | `void` |  |
| `SetTopGeometries([in,out] arrTopGeomProxies As SAFEARRAY(Object)*)` | `void` |  |
| `GetTopGeometries([in,out] arrTopGeomProxies As SAFEARRAY(Object)*)` | `void` |  |
| `SetBottomGeometries([in,out] arrBottomGeomProxies As SAFEARRAY(Object)*)` | `void` |  |
| `GetBottomGeometries([in,out] arrBottomGeomProxies As SAFEARRAY(Object)*)` | `void` |  |
| `GetOIDDirMaps([out] pMasterOID As Variant*, [out] pMasterDir As Variant*, [out] pSlaveOID As Variant*, [out] pSlaveDir As Variant*)` *(hidden)* | `void` |  |
| `GetConnectorOptions([out] dConnectorValue As Double*, [out] dSearchDistValue As Double*, [out] dMinSearchDistValue As Double*, [out] dPenaltyValue As Double*, [out] xx As Double*, [out] yy As Double*, [out] zz As Double*, [out] uiColorConnectorSymbol As ULong*, [out] dSpacingFactor As Double*, [out] dSizeFactor As Double*, [out] uiConnectorProps As ULong*, [out] dConnectorSymSpacing As Double*, [out] dConnectorSymSize As Double*, [out] ePenetrationTypeEnum As FEAInitialPenetrationTypeEnum_Auto*)` | `void` | Get Connector options |
| `GetEdgeConnectorOptions([out] uiColorConnectorSymbol As ULong*, [out] dSpacingFactor As Double*, [out] dSizeFactor As Double*, [out] uiConnectorProps As ULong*, [out] dConnectorSymSpacing As Double*, [out] dConnectorSymSize As Double*)` | `void` | Get Edge connector options |
| `GetBoltMaterialName([out] strBoltMaterial As String*)` | `void` | Get bolt material Name |
| `GetSourceGeometries([out] arrSourceGeomProxies As SAFEARRAY(Object)*)` | `void` | Get array of Source geometry objects (edges/vertices). |
| `SetSourceGeometries(arrSourceGeomProxies As SAFEARRAY(Object)*)` | `void` | Set Source geometry objects (edges/vertices). |
| `GetTargetGeometries([out] arrTargetGeomProxies As SAFEARRAY(Object)*)` | `void` | Get Target geometry objects (edges/vertices). |
| `SetTargetGeometries(arrTargetGeomProxies As SAFEARRAY(Object)*)` | `void` | Set Target geometry objects (edges/vertices). |
| `GetOIDDirMapsEx([out] pSourceOID As Variant*, [out] pSourceDir As Variant*, [out] pTargetOID As Variant*, [out] pTargetDir As Variant*)` | `void` |  |
