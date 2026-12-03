<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Iteration

## Iteration

*dispinterface* · `{5983E8B0-366C-40B8-98DA-579885F72443}`

Iteration Interface

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetResultsOwner([out] pFEAResultsOwner As Object*)` | `void` | Get ResultsOwner Object. |
| `ShowGeometry()` | `void` | Show Geometry |
| `GetDesignObjective([out] Name As String*, [out] eObjectivType As FEADesObjType_Auto*, [out] eObjectiveActionType As FEADesObjAction_Auto*, [out] eObjectiveValueType As FEADesObjValueType_Auto*, [out] dTargetValue As Double*, [out] dCurrentValue As Double*)` | `void` | Get Design Objective values for the Iteration |
| `GetNumberOfDesignVariables([out] ulDesVariables As ULong*)` | `void` | Get Number of Design Variables |
| `GetDesignVariable(index As ULong, [out] Name As String*, [out] dLowerDesVarVal As Double*, [out] dUpperDesVarVal As Double*, [out] eVarType As FEADesignVarType_Auto*, [out] eVarUpperBoundType As FEADesBoundType_Auto*, [out] eVarLoweBoundType As FEADesBoundType_Auto*, [out] dCurrentValue As Double*)` | `void` | Get Design Variables values for the Iteration |
| `GetNumberOfDesignLimits([out] ulDesLimits As ULong*)` | `void` | Get Number of Design Limits |
| `GetDesignLimit(index As ULong, [out] Name As String*, [out] dLowerLimitVal As Double*, [out] dUpperLimitVal As Double*, [out] eLimitType As FEADesObjType_Auto*, [out] eLimitLowerBoundType As FEADesBoundType_Auto*, [out] eLimitUpperBoundType As FEADesBoundType_Auto*, [out] eLimitValueType As FEADesObjValueType_Auto*, [out] dCurrentValue As Double*)` | `void` | Get Design Limits values for the Iteration |
