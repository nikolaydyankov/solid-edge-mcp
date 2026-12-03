<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FEAConstraint

## FEAConstraint

*dispinterface* · `{28C4BD5A-AAE3-44CD-A92A-BD6983923260}`

Study Owner Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Suppress` | `Boolean` | read/write | Suppresses the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Delete a perticular constraint. |
| `SetConstraintType(eConstraintType As FEAConstraintTypeEnum_Auto)` | `void` | Set type for a constraint. |
| `GetConstraintType([out] eConstraintType As FEAConstraintTypeEnum_Auto*)` | `void` | Get type of a constraint. |
| `SetGeometries(arrStudyGeomeProxies As SAFEARRAY(Object)*)` | `void` | Set edges/faces/vertices etc as geometry to apply constraint on. |
| `GetGeometries([out] arrStudyGeomeProxies As SAFEARRAY(Object)*)` | `void` | Get an array of geometry objects from existing constraint object. |
| `SetConstraintOptions(eConstraintType As FEAConstraintTypeEnum_Auto, eConstraintDir As LoadSymbDirOptsEnum_Auto, x As Double, y As Double, z As Double, xx As Double, yy As Double, zz As Double, colorConstraintSymbol As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwConstraintProps As ULong, dwConstraintSymSpacing As Double, dConstraintSymSize As Double)` | `void` | Set various options parameters like constraint type, properties, symbol size/spacing etc. |
| `GetConstraintOptions([out] eConstraintType As FEAConstraintTypeEnum_Auto*, [out] eConstraintDir As LoadSymbDirOptsEnum_Auto*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] xx As Double*, [out] yy As Double*, [out] zz As Double*, [out] colorConstraintSymbol As ULong*, [out] dSpacingFactor As Double*, [out] dSizeFactor As Double*, [out] dSteeringWheelLen As Double*, [out] dwConstraintProps As ULong*, [out] dwConstraintSymSpacing As Double*, [out] dConstraintSymSize As Double*)` | `void` | Get values for various options parameters like constraint type, properties, symbol size/spacing etc. |
| `SetDegreesOfFreedom(bSetXTranslation As Long, bSetYTranslation As Long, bSetZTranslation As Long, bSetXRotation As Long, bSetYRotation As Long, bSetZRotation As Long)` | `void` | Set degrees of freedom for user defined constraint. |
| `GetDegreesOfFreedom([out] bGetXTranslation As Long*, [out] bGetYTranslation As Long*, [out] bGetZTranslation As Long*, [out] bGetXRotation As Long*, [out] bGetYRotation As Long*, [out] bGetZRotation As Long*)` | `void` | Get degrees of freedom of a user defined constraint. |
