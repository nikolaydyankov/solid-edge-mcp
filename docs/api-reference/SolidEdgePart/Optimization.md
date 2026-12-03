<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Optimization

## Optimization

*dispinterface* · `{4E8F932B-2D94-4250-9238-D1F0A6CC81BB}`

Optimization Interface

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetDesignObjective(Name As String, eObjectivType As FEADesObjType_Auto, eObjectiveActionType As FEADesObjAction_Auto, eObjectiveValueType As FEADesObjValueType_Auto, dTargetValue As Double)` | `void` | Set Design Objective |
| `GetDesignObjective([out] Name As String*, [out] eObjectivType As FEADesObjType_Auto*, [out] eObjectiveActionType As FEADesObjAction_Auto*, [out] eObjectiveValueType As FEADesObjValueType_Auto*, [out] dTargetValue As Double*, [out] dCurrentValue As Double*)` | `void` | Get Design Objective |
| `AddDesignLimit(Name As String, dLowerLimitVal As Double, dUpperLimitVal As Double, eLimitType As FEADesObjType_Auto, eLimitLowerBoundType As FEADesBoundType_Auto, eLimitUpperBoundType As FEADesBoundType_Auto, eLimitValueType As FEADesObjValueType_Auto)` | `void` | Add Design Limit |
| `RemoveDesignLimit(Name As String)` | `void` | Remove Design Limit |
| `GetNumberOfDesignLimits([out] ulDesLimits As ULong*)` | `void` | Get Number of Design Limits |
| `GetDesignLimit(index As ULong, [out] Name As String*, [out] dLowerLimitVal As Double*, [out] dUpperLimitVal As Double*, [out] eLimitType As FEADesObjType_Auto*, [out] eLimitLowerBoundType As FEADesBoundType_Auto*, [out] eLimitUpperBoundType As FEADesBoundType_Auto*, [out] eLimitValueType As FEADesObjValueType_Auto*, [out] dCurrentValue As Double*)` | `void` | Get Design Limit |
| `AddDesignVariable(Name As String, dLowerDesVarVal As Double, dUpperDesVarVal As Double, eVarType As FEADesignVarType_Auto, eVarUpperBoundType As FEADesBoundType_Auto, eVarLoweBoundType As FEADesBoundType_Auto, pVariable As Object)` | `void` | Add Design Variable |
| `RemoveDesignVariable(pVariable As Object)` | `void` | Remove Design Variable |
| `GetNumberOfDesignVariables([out] ulDesVariables As ULong*)` | `void` | Get Number of Design Variables |
| `GetDesignVariable(index As ULong, [out] Name As String*, [out] dLowerDesVarVal As Double*, [out] dUpperDesVarVal As Double*, [out] eVarType As FEADesignVarType_Auto*, [out] eVarUpperBoundType As FEADesBoundType_Auto*, [out] eVarLoweBoundType As FEADesBoundType_Auto*, [out] dCurrentValue As Double*)` | `void` | Get Design Variable |
| `SetDesignControlParameters(nMaxNoOfIterations As Int, nSaveResForAllItrs As Int)` | `void` | Set Design Control Parameters |
| `GetDesignControlParameters([out] nMaxNoOfIterations As Int*, [out] nSaveResForAllItrs As Int*)` | `void` | Get Design Control Parameters |
| `SetDesignConvergenceParameters(dMaxCnstrViolation As Double, dRelativeConvergence As Double, dAbsoluteConvergence As Double, dPerturbationFraction As Double)` | `void` | Set Design Convergence Parameters |
| `GetDesignConvergenceParameters([out] dMaxCnstrViolation As Double*, [out] dRelativeConvergence As Double*, [out] dAbsoluteConvergence As Double*, [out] dPerturbationFraction As Double*)` | `void` | Get Design Control Parameters |
| `GetIterationOwner([out] pFEAIterationOwner As Object*)` | `void` | Get IterationOwner Object |
| `OptimizeModel()` | `void` | Optimize the model. |
| `ShowModifiedGeometry()` | `void` | Show Modified Geometry. |
| `ResetGeometry()` | `void` | Reset Geometry |
