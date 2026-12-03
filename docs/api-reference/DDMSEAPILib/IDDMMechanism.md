<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMMechanism

## IDDMMechanism

*dispinterface* · `{AE1C6E3A-43D6-11D5-BFB4-009027DFCC3E}`

IDDMMechanism Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Elements` | `Object` | read-only | property Elements |
| `Plots` | `Object` | read-only | property Plots |
| `Simulation` | `Object` | read-only | property Simulation |
| `Integrator` | `Object` | read-only | property Integrator |
| `Gravity` | `Object` | read-only | property Gravity |
| `ForceUnits` | [DDMForceUnits](enums.md#ddmforceunits) | read/write | property ForceUnits |
| `TimeUnits` | [DDMTimeUnits](enums.md#ddmtimeunits) | read/write | property TimeUnits |
| `Simulated` | `Long` | read-only | property Simulated |
| `UseStoredMasses` | `Long` | read/write | property UseStoredMasses |
| `Fea` | `Object` | read-only | property Fea |
| `Joints` | `Object` | read-only | property Joints |
| `Assembly` | `Object` | read-only | property Assembly |
| `MaterialDensity(MatID As Long)` | `Double` | read-only | property MaterialDensity |
| `MaterialElasticity(MatID As Long)` | `Double` | read-only | property MaterialElasticity |
| `MaterialPoissonRatio(MatID As Long)` | `Double` | read-only | property MaterialPoissonRatio |
| `MaterialYieldStress(MatID As Long)` | `Double` | read-only | property MaterialYieldStress |
| `BrowserVisible` | `Long` | read-only | property BrowserVisible |
| `PreciseGeometryFor3DContact` | `Long` | read/write | property PreciseGeometryFor3DContact |
| `SolverMessageType` | [DDMMessageType](enums.md#ddmmessagetype) | read/write | property SolverMessageType |
| `EnableFlexibleJoints` | `Long` | read/write | property EnableFlexibleJoints |
| `StaticSimulation` | `Long` | read/write | property StaticSimulation |
| `AnimateWhileSolve` | `Long` | read/write | property AnimateWhileSolve |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetElementsOfType(type As Long, elems As Object*)` | `void` | method GetElementsOfType |
| `GetElementByID(id As Long, elem As Object*)` | `void` | method GetElementByID |
| `GetElementByName(name As String, elem As Object*)` | `void` | method GetElementByName |
| `GetPartBySource(source As Object, part As Object*)` | `void` | method GetPartBySource |
| `AddJoint(name As String, type As Long, partI As Object, partJ As Object, joint As Object*)` | `void` | method AddJoint |
| `AddForceActionOnly(name As String, type As Long, part As Object, relativePart As Object, force As Object*)` | `void` | method AddForceActionOnly |
| `AddForceActionReaction(name As String, type As Long, partI As Object, partJ As Object, force As Object*)` | `void` | method AddForceActionReaction |
| `AddSpring(name As String, type As Long, partI As Object, partJ As Object, spring As Object*)` | `void` | method AddSpring |
| `AddDamper(name As String, type As Long, partI As Object, partJ As Object, damper As Object*)` | `void` | method AddDamper |
| `AddImpact(name As String, partI As Object, partJ As Object, impact As Object*)` | `void` | method AddImpact |
| `AddPointCurve(name As String, partI As Object, partJ As Object, ptcv As Object*)` | `void` | method AddPointCurve |
| `AddCurveCurve(name As String, partI As Object, partJ As Object, cvcv As Object*)` | `void` | method AddCurveCurve |
| `AddCoupler(name As String, joint1 As Object, joint2 As Object, coup As Object*)` | `void` | method AddCoupler |
| `AddTracePath(name As String, part As Object, relPart As Object, tPath As Object*)` | `void` | method AddTracePath |
| `AddMotionOnPart(name As String, partI As Object, partJ As Object, motion As Object*)` | `void` | method AddMotionOnPart |
| `DeleteElement(elem As Object)` | `void` | method DeleteElement |
| `Simulate(time As Double, frames As Long)` | `void` | method Simulate |
| `CalculateDegreeOfFreedom(dof As Long*)` | `void` | method CalculateDegreeOfFreedom |
| `DeleteSimulation([showDialog As Long = 0])` | `void` | method DeleteSimulation |
| `ExportADAMSModelFile(fileName As String)` | `void` | method ExportADAMSModelFile |
| `ExportADAMSCommandFile(fileName As String)` | `void` | method ExportADAMSCommandFile |
| `AddContact3D(name As String, contact As Object*)` | `void` | method AddContact3D |
| `AddPlot(result As DDMPlotResult, component As DDMResultsComponent, elemID As Long, plot As Object*)` | `void` | method AddPlot |
| `Update(updateMass As Long, includeNewParts As Long)` | `void` | method Update |
| `CreatePlot(xvalues As SAFEARRAY(Double)*, yvalues As SAFEARRAY(Double)*, titles As SAFEARRAY(String)*, partptr As Object, [out] pVal As Object*)` | `void` | method CreatePlot |
| `DefineBearingSurfacePart(PartIds As SAFEARRAY(Int))` | `void` | property DefineBearingSurfacePart |
| `StorePlots(ownerid As Long, pUnk As IUnknown)` | `void` | method StorePlots |
| `LoadPlots(ownerid As Long, pUnk As IUnknown)` | `void` | method LoadPlots |
| `AddBushing(name As String, partI As Object, partJ As Object, bushing As Object*)` | `void` | method AddBushing |
| `AddLinearDisplacement(name As String, partI As Object, partJ As Object, linDisp As Object*)` | `void` | method AddLinearDisplacement |
| `AddAngularDisplacement(name As String, partI As Object, partJ As Object, angDisp As Object*)` | `void` | method AddAngularDisplacement |
| `AddLinearVelocity(name As String, partI As Object, linVel As Object*)` | `void` | method AddLinearVelocity |
| `AddLinearAcceleration(name As String, partI As Object, linAccn As Object*)` | `void` | method AddLinearAcceleration |
| `AddReactionForces(partI As Object, forces As Object*)` | `void` | method AddReactionForces |
| `GetPhysicalSimulationLoads(sldworks As Object, stream As IUnknown, status As DDMStatusType*)` *(hidden)* | `void` | method GetPhysicalSimulationLoads |
| `Abort()` *(hidden)* | `void` | method Abort |
| `GetCurveLength(curveid As Int, partid As Int, clength As Double*, isclosed As Long*)` *(hidden)* | `void` | method GetCurveLength |
| `EvaluateCurve(curveid As Int, partid As Int, eparam As Double, oResults As SAFEARRAY(Double)*)` *(hidden)* | `void` | method EvaluateCurve |
| `InitCurveEvaluator(maxcurves As Int)` *(hidden)* | `void` | method InitCurveEvaluator |
| `TerminateCurveEvaluator()` *(hidden)* | `void` | method TerminateCurveEvaluator |
| `AddCurveToEvaluator(curveid As Int, name As String)` *(hidden)* | `void` | method AddCurveToEvaluator |
