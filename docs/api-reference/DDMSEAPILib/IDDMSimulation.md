<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMSimulation

## IDDMSimulation

*dispinterface* · `{AE1C6E40-43D6-11D5-BFB4-009027DFCC3E}`

IDDMSimulation Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `frames` | `Long` | read-only | property Frames |
| `time` | `Double` | read-only | property Time |
| `CurrentFrame` | `Double` | read/write | property CurrentFrame |
| `SimTime(frame As Long)` | `Double` | read-only | property SimTime |
| `MaxFrame` | `Double` | read/write | property MaxFrame |
| `MinFrame` | `Double` | read/write | property MinFrame |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Play(fwd As Long, incr As Long)` | `void` | method Play |
| `ExportAVIMovie(from As Long, to As Long, inc As Long, fileName As String)` | `void` | method ExportAVIMovie |
| `ExportVRML2File(useTime As Long, time As Double, fileName As String)` | `void` | method ExportVRML2File |
| `ExportADAMSResultsFile(fileName As String)` | `void` | method ExportADAMSResultsFile |
| `GetTranslationalDisplacement(component As DDMResultsComponent, frame As Long, id As Long, csysID As Long, refID As Long, value As Double*)` | `void` | method GetTranslationalDisplacement |
| `GetTranslationalVelocity(component As DDMResultsComponent, frame As Long, id As Long, csysID As Long, refID As Long, value As Double*)` | `void` | method GetTranslationalVelocity |
| `GetTranslationalAcceleration(component As DDMResultsComponent, frame As Long, id As Long, csysID As Long, refID As Long, value As Double*)` | `void` | method GetTranslationalAcceleration |
| `GetAngularVelocity(component As DDMResultsComponent, frame As Long, id As Long, csysID As Long, refID As Long, value As Double*)` | `void` | method GetAngularVelocity |
| `GetAngularAcceleration(component As DDMResultsComponent, frame As Long, id As Long, csysID As Long, refID As Long, value As Double*)` | `void` | method GetAngularAcceleration |
| `GetTotalForceOnPoint(component As DDMResultsComponent, frame As Long, id As Long, csysID As Long, index As Int, value As Double*)` | `void` | method GetTotalForceOnPoint |
| `GetTotalForceAtLocation(component As DDMResultsComponent, frame As Long, id As Long, csysID As Long, index As Int, value As Double*)` | `void` | method GetTotalForceAtLocation |
| `GetTotalTorqueOnPoint(component As DDMResultsComponent, frame As Long, id As Long, csysID As Long, index As Int, value As Double*)` | `void` | method GetTotalTorqueOnPoint |
| `GetTotalTorqueAtLocation(component As DDMResultsComponent, frame As Long, id As Long, csysID As Long, index As Int, value As Double*)` | `void` | method GetTotalTorqueAtLocation |
| `GetPowerConsumption(frame As Long, motionID As Long, index As Int, value As Double*)` | `void` | method GetPowerConsumption |
| `GetPotentialEnergyDelta(frame As Long, partid As Long, value As Double*)` | `void` | method GetPotentialEnergyDelta |
| `GetStrainKineticEnergy(frame As Long, partid As Long, value As Double*)` | `void` | method GetStrainKineticEnergy |
| `GetTranslationalKineticEnergy(frame As Long, partid As Long, value As Double*)` | `void` | method GetTranslationalKineticEnergy |
| `GetAngularKineticEnergy(frame As Long, partid As Long, value As Double*)` | `void` | method GetAngularKineticEnergy |
| `GetKineticEnergy(frame As Long, partid As Long, value As Double*)` | `void` | method GetKineticEnergy |
| `GetTranslationalMomentum(component As DDMResultsComponent, frame As Long, partid As Long, csysID As Long, refID As Long, value As Double*)` | `void` | method GetTranslationalMomentum |
| `GetAngularMomentumAboutCM(component As DDMResultsComponent, frame As Long, partid As Long, csysID As Long, refID As Long, value As Double*)` | `void` | method GetAngularMomentumAboutCM |
| `GetCMPosition(component As DDMResultsComponent, frame As Long, partid As Long, csysID As Long, refID As Long, value As Double*)` | `void` | method GetCMPosition |
| `GetCMVelocity(component As DDMResultsComponent, frame As Long, partid As Long, csysID As Long, refID As Long, value As Double*)` | `void` | method GetCMVelocity |
| `GetCMAcceleration(component As DDMResultsComponent, frame As Long, partid As Long, csysID As Long, refID As Long, value As Double*)` | `void` | method GetCMAcceleration |
| `GetCMAngularVelocity(component As DDMResultsComponent, frame As Long, partid As Long, csysID As Long, refID As Long, value As Double*)` | `void` | method GetCMAngularVelocity |
| `GetCMAngularAcceleration(component As DDMResultsComponent, frame As Long, partid As Long, csysID As Long, refID As Long, value As Double*)` | `void` | method GetCMAngularAcceleration |
| `GetPressureAngle(component As DDMResultsComponent, frame As Long, curvecurveID As Long, csysID As Long, refID As Long, value As Double*)` | `void` | method GetPressureAngle |
| `GetElementForce(component As DDMResultsComponent, frame As Long, elemID As Long, csysID As Long, fromFirst As Long, value As Double*)` | `void` | method GetElementForce |
| `GetElementTorque(component As DDMResultsComponent, frame As Long, elemID As Long, csysID As Long, fromFirst As Long, value As Double*)` | `void` | method GetElementTorque |
