<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / LoadOwner

## LoadOwner

*dispinterface* · `{A5EBDCF4-C5E4-4020-B9F7-69836AA9A143}`

Study Owner Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Long` | read-only | Returns the number of loads |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [Load*](Load.md) | Get load object from loadowner. The count strats from 1. |
| `AddLoad(arrStudyGeomeProxies As SAFEARRAY(Object)*, eLoadType As FEALoadTypeEnum_Auto, dLoadValue As Double, dLoadValueAngAcceln As Double, eLoadDir As LoadSymbDirOptsEnum_Auto, x As Double, y As Double, z As Double, xx As Double, yy As Double, zz As Double, colorLoadSymbol As ULong, colorLoadSymbolAngAcc As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwLoadProps As ULong, dLoadSymSpacing As Double, dLoadSymSize As Double, [out] ppLoad As Object*)` | `void` | Create a new load object. |
| `EditLoad(arrStudyGeomeProxies As SAFEARRAY(Object)*, eLoadType As FEALoadTypeEnum_Auto, dLoadValue As Double, dLoadValueAngAcceln As Double, eLoadDir As LoadSymbDirOptsEnum_Auto, x As Double, y As Double, z As Double, xx As Double, yy As Double, zz As Double, colorLoadSymbol As ULong, colorLoadSymbolAngAcc As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwLoadProps As ULong, dLoadSymSpacing As Double, dLoadSymSize As Double, ppLoad As Object)` | `void` | Edit existing load by modifying parameters like load value, direction, properties etc. |
| `AddThermalLoad(arrStudyGeomeProxies As SAFEARRAY(Object)*, eLoadType As FEALoadTypeEnum_Auto, dLoadValue As Double, dLoadValueAngAcceln As Double, eLoadDir As LoadSymbDirOptsEnum_Auto, x As Double, y As Double, z As Double, xx As Double, yy As Double, zz As Double, colorLoadSymbol As ULong, colorLoadSymbolAngAcc As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwLoadProps As ULong, dLoadSymSpacing As Double, dLoadSymSize As Double, dAmbientTemp As Double, dSurfEmissivity As Double, dSurfAbsorptivity As Double, dViewFactor As Double, dCavity As Int, [out] ppLoad As Object*)` | `void` | Create a new Thermal load object. |
| `EditThermalLoad(arrStudyGeomeProxies As SAFEARRAY(Object)*, eLoadType As FEALoadTypeEnum_Auto, dLoadValue As Double, dLoadValueAngAcceln As Double, eLoadDir As LoadSymbDirOptsEnum_Auto, x As Double, y As Double, z As Double, xx As Double, yy As Double, zz As Double, colorLoadSymbol As ULong, colorLoadSymbolAngAcc As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwLoadProps As ULong, dLoadSymSpacing As Double, dLoadSymSize As Double, dAmbientTemp As Double, dSurfEmissivity As Double, dSurfAbsorptivity As Double, dViewFactor As Double, dCavity As Int, ppLoad As Object)` | `void` | Edit existing Thermal load by modifying parameters like load value, direction, properties etc. |
| `ImportFluidLoad(eLoadType As FEALoadTypeEnum_Auto, bstrFldFileName As String, [out] errorString As String*, [out] ppLoad As Object*)` | `void` | Adds an external load using flow analysis results from FloEFD. |
| `EditFluidLoad(bstrFldFileName As String, [out] errorString As String*, ppLoad As Object)` | `void` | Edits the external load created using flow analysis results from FloEFD. |
| `AddHydrostaticPressureLoad(arrStudyGeomeProxies As SAFEARRAY(Object)*, freeSpacePointX As Double, freeSpacePointY As Double, freeSpacePointZ As Double, dHydroGravityValue As Double, eLoadGravityDirectionType As LoadSymbDirOptsEnum_Auto, dLoadGravityDirX As Double, dLoadGravityDirY As Double, dLoadGravityDirZ As Double, dFluidDensity As Double, colorLoadSymbol As ULong, colorLoadSymbolAngAcc As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwLoadProps As ULong, dLoadSymSpacing As Double, dLoadSymSize As Double, [out] ppLoad As Object*)` | `void` | Create a new hydrostatic pressure load object. |
| `EditHydrostaticPressureLoad(arrStudyGeomeProxies As SAFEARRAY(Object)*, freeSpacePointX As Double, freeSpacePointY As Double, freeSpacePointZ As Double, dHydroGravityValue As Double, eLoadGravityDirectionType As LoadSymbDirOptsEnum_Auto, dLoadGravityDirX As Double, dLoadGravityDirY As Double, dLoadGravityDirZ As Double, dFluidDensity As Double, colorLoadSymbol As ULong, colorLoadSymbolAngAcc As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwLoadProps As ULong, dLoadSymSpacing As Double, dLoadSymSize As Double, ppLoad As Object)` | `void` | Edit existing hydrostatic pressure load by modifying parameters like free space selection, density, gravity value and direction etc. |
| `ImportSolidTemperatureLoad(eLoadType As FEALoadTypeEnum_Auto, bstrFldFileName As String, [out] errorString As String*, [out] ppLoad As Object*)` | `void` | Adds an external solid temperature load using flow analysis results from FloEFD. |
| `EditSolidTemperatureLoad(bstrFldFileName As String, ppLoad As Object, [out] errorString As String*)` | `void` | Edits the external solid temperature load created using flow analysis results from FloEFD. |
| `AddForceLoadOnUserDefinedPoint(arrStudyGeomeProxies As SAFEARRAY(Object)*, dLoadValue As Double, eLoadDir As LoadSymbDirOptsEnum_Auto, x As Double, y As Double, z As Double, xx As Double, yy As Double, zz As Double, colorLoadSymbol As ULong, colorLoadSymbolAngAcc As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwLoadProps As ULong, dLoadSymSpacing As Double, dLoadSymSize As Double, [out] ppLoad As Object*)` | `void` | Create a new force load on user defined point object. |
| `EditForceLoadOnUserDefinedPoint(arrStudyGeomeProxies As SAFEARRAY(Object)*, dLoadValue As Double, eLoadDir As LoadSymbDirOptsEnum_Auto, x As Double, y As Double, z As Double, xx As Double, yy As Double, zz As Double, colorLoadSymbol As ULong, colorLoadSymbolAngAcc As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwLoadProps As ULong, dLoadSymSpacing As Double, dLoadSymSize As Double, ppLoad As Object)` | `void` | Edit existing force load on user defined point by modifying parameters like load value, direction, properties etc. |
