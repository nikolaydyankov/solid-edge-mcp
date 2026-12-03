<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FunctionOwner

## FunctionOwner

*dispinterface* · `{0CF94026-A9C1-4D1B-99A6-B4F09C2B4697}`

FEA function owner automation object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Long` | read-only | Returns the number of functions. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [Function*](Function.md) | Gets function object from function owner. The count strats from 1. |
| `AddFunction(eFunctionType As FEAFunctionType_Auto, strFunctionName As String, nNumPoints As ULong, pdArrOfXAxisValue As SAFEARRAY(Double)*, pdArrOfYAxisValue As SAFEARRAY(Double)*, [out] pFunction As Object*)` | `void` | Creates a new function object. |
