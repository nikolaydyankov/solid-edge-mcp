<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Load

## Load

*dispinterface* · `{4A890CF3-06CB-427F-A986-A8F17356B5F0}`

Study Owner Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Suppress` | `Boolean` | read/write | Suppresses the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Delete a perticular load object. |
| `SetLoadType(eLoadType As FEALoadTypeEnum_Auto)` | `void` | Set type of a load object. |
| `GetLoadType([out] eLoadType As FEALoadTypeEnum_Auto*)` | `void` | Get type of a load object. |
| `SetLoadValue(dLoadValue As Double)` | `void` | Set value on a load object. |
| `GetLoadValue([out] dLoadValue As Double*)` | `void` | Get value of a load object. |
| `SetLoadValueAngAcceln(dLoadValue As Double)` | `void` | Set value of angular acceleration load object. |
| `GetLoadValueAngAcceln([out] dLoadValue As Double*)` | `void` | Get value of angular acceleration load object. |
| `SetGeometries(arrStudyGeomeProxies As SAFEARRAY(Object)*)` | `void` | Set edges/faces/vertices etc as geometry to apply load on. |
| `GetGeometries([out] arrStudyGeomeProxies As SAFEARRAY(Object)*)` | `void` | Get an array of geometry objects on which the load has been applied. |
| `SetFlip(bFlip As Boolean)` | `void` | Flip load direction, towards/away from entity. |
| `GetFlip([out] bFlip As Boolean*)` | `void` | Ger current Flip condition of load. |
| `SetLoadDirection(x As Double, y As Double, z As Double)` | `void` | Set X, Y, Z directions for a load object. |
| `GetLoadDirection([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Get X, Y, Z directions from a load object. |
| `SetLoadOptions(eLoadType As FEALoadTypeEnum_Auto, dLoadValue As Double, dLoadValueAngAcceln As Double, eLoadDir As LoadSymbDirOptsEnum_Auto, x As Double, y As Double, z As Double, xx As Double, yy As Double, zz As Double, colorLoadSymbol As ULong, colorLoadSymbolAngAcc As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwLoadProps As ULong, dLoadSymSpacing As Double, dLoadSymSize As Double)` | `void` | Set/modify parameters like load value, symbol spacing, symbol size of an existing load object. |
| `GetLoadOptions([out] eLoadType As FEALoadTypeEnum_Auto*, [out] dLoadValue As Double*, [out] dLoadValueAngAcceln As Double*, [out] eLoadDir As LoadSymbDirOptsEnum_Auto*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] xx As Double*, [out] yy As Double*, [out] zz As Double*, [out] colorLoadSymbol As ULong*, [out] colorLoadSymbolAngAcc As ULong*, [out] dSpacingFactor As Double*, [out] dSizeFactor As Double*, [out] dSteeringWheelLen As Double*, [out] dwLoadProps As ULong*, [out] dLoadSymSpacing As Double*, [out] dLoadSymSize As Double*)` | `void` | Get various option parameter values from existing load. |
| `SetThermalLoadOptions(eLoadType As FEALoadTypeEnum_Auto, dLoadValue As Double, dLoadValueAngAcceln As Double, eLoadDir As LoadSymbDirOptsEnum_Auto, x As Double, y As Double, z As Double, xx As Double, yy As Double, zz As Double, colorLoadSymbol As ULong, colorLoadSymbolAngAcc As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwLoadProps As ULong, dLoadSymSpacing As Double, dLoadSymSize As Double, dAmbientTemp As Double, dSurfEmissivity As Double, dSurfAbsorptivity As Double, dViewFactor As Double, dCavity As Int)` | `void` | Set/modify parameters like load value, symbol spacing, symbol size, ambient temperature, view factor etc of an existing Thermal load object. |
| `GetThermalLoadOptions([out] eLoadType As FEALoadTypeEnum_Auto*, [out] dLoadValue As Double*, [out] dLoadValueAngAcceln As Double*, [out] eLoadDir As LoadSymbDirOptsEnum_Auto*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] xx As Double*, [out] yy As Double*, [out] zz As Double*, [out] colorLoadSymbol As ULong*, [out] colorLoadSymbolAngAcc As ULong*, [out] dSpacingFactor As Double*, [out] dSizeFactor As Double*, [out] dSteeringWheelLen As Double*, [out] dwLoadProps As ULong*, [out] dLoadSymSpacing As Double*, [out] dLoadSymSize As Double*, [out] dAmbientTemp As Double*, [out] dSurfEmissivity As Double*, [out] dSurfAbsorptivity As Double*, [out] dViewFactor As Double*, [out] dCavity As Int*)` | `void` | Get various option parameter values from existing Thermal load. |
| `SetFunction(pFunction As Object)` | `void` | Sets function to load. |
| `GetFunction([out] ppFunction As Object*)` | `void` | Gets function from load. |
| `RemoveFunction()` | `void` | Removes function from load. |
| `SetHydrostaticPressureLoadOptions(freeSpacePointX As Double, freeSpacePointY As Double, freeSpacePointZ As Double, dHydroGravityValue As Double, eLoadGravityDirectionType As LoadSymbDirOptsEnum_Auto, dLoadGravityDirX As Double, dLoadGravityDirY As Double, dLoadGravityDirZ As Double, dFluidDensity As Double, colorLoadSymbol As ULong, colorLoadSymbolAngAcc As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwLoadProps As ULong, dLoadSymSpacing As Double, dLoadSymSize As Double)` | `void` | Set/modify parameters like free space selection, gravity value, density value, symbol spacing, symbol size of an existing hydrostatic pressure load object. |
| `GetHydrostaticPressureLoadOptions([out] dHydroLoadHighValue As Double*, [out] dHydroLoadLowValue As Double*, [out] freeSpacePointX As Double*, [out] freeSpacePointY As Double*, [out] freeSpacePointZ As Double*, [out] dHydroGravityValue As Double*, [out] eLoadGravityDirectionType As LoadSymbDirOptsEnum_Auto*, [out] dLoadGravityDirX As Double*, [out] dLoadGravityDirY As Double*, [out] dLoadGravityDirZ As Double*, [out] dFluidDensity As Double*, [out] colorLoadSymbol As ULong*, [out] colorLoadSymbolAngAcc As ULong*, [out] dSpacingFactor As Double*, [out] dSizeFactor As Double*, [out] dSteeringWheelLen As Double*, [out] dwLoadProps As ULong*, [out] dLoadSymSpacing As Double*, [out] dLoadSymSize As Double*)` | `void` | Get various option parameter values from existing hydrostatic pressure load. |
