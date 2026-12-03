<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ConstraintOwner

## ConstraintOwner

*dispinterface* · `{222FB896-6114-4EA0-BD9B-FB6706A635E6}`

Study Owner Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Long` | read-only | Returns number of Constraints |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [FEAConstraint*](FEAConstraint.md) | Get constraint object from constriantowner. The count strats from 1. |
| `AddConstraint(arrStudyGeomeProxies As SAFEARRAY(Object)*, eConstraintType As FEAConstraintTypeEnum_Auto, eConstraintDir As LoadSymbDirOptsEnum_Auto, x As Double, y As Double, z As Double, xx As Double, yy As Double, zz As Double, colorConstraintSymbol As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwConstraintProps As ULong, dwConstraintSymSpacing As Double, dConstraintSymSize As Double, [out] ppConstraints As Object*, [dwDOF As ULong], [pCoordSysObj As Object])` | `void` | Create a new constraint. |
| `EditConstraint(arrStudyGeomeProxies As SAFEARRAY(Object)*, eConstraintType As FEAConstraintTypeEnum_Auto, eConstraintDir As LoadSymbDirOptsEnum_Auto, x As Double, y As Double, z As Double, xx As Double, yy As Double, zz As Double, colorConstraintSymbol As ULong, dSpacingFactor As Double, dSizeFactor As Double, dSteeringWheelLen As Double, dwConstraintProps As ULong, dwConstraintSymSpacing As Double, dConstraintSymSize As Double, ppConstraints As Object, [dwDOF As ULong], [pCoordSysObj As Object])` | `void` | Edit existing constraint by modifying parameters like constraint type, properties, symbol size/spacing etc. |
