<!-- DDMSEAPILib (ddmseapi.tlb) -->
[DDMSEAPILib](README.md) / IDDMFunction

## IDDMFunction

*dispinterface* · `{AE1C6E5C-43D6-11D5-BFB4-009027DFCC3E}`

IDDMFunction Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `type` | [DDMFunctionType](enums.md#ddmfunctiontype) | read-only | property Type |
| `SplineID` | `Long` | read-only | property SplineID |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `LoadDataPoints(DDMFunctionType As Long*, fileName As String)` | `void` | method LoadDataPoints |
| `SetExpression(expr As String)` | `void` | method SetExpression |
| `GetExpression(expr As String*)` | `void` | method GetExpression |
| `SetConstant(constant As Double)` | `void` | method SetConstant |
| `GetConstant(constant As Double*)` | `void` | method GetConstant |
| `SetStepParams(params As SAFEARRAY(Double)*)` | `void` | method SetStepParams |
| `GetStepParams(params As SAFEARRAY(Double)*)` | `void` | method GetStepParams |
| `SetHarmonicParams(params As SAFEARRAY(Double)*)` | `void` | method SetHarmonicParams |
| `GetHarmonicParams(params As SAFEARRAY(Double)*)` | `void` | method GetHarmonicParams |
| `GetDataPoints(type As Long*, numPoints As Long*, xVals As SAFEARRAY(Double)*, yVals As SAFEARRAY(Double)*)` | `void` | method GetDataPoints |
| `SetDataPoints(type As Long, numPoints As Long, xVals As SAFEARRAY(Double)*, yVals As SAFEARRAY(Double)*)` | `void` | method SetDataPoints |
