<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Function

## Function

*dispinterface* · `{3CA3DE0E-E61D-4001-870F-10AAE663B3B9}`

FEA function automation object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `FunctionType` | [FEAFunctionType_Auto](enums.md#feafunctiontype_auto) | read-only | Returns Function Type. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes a perticular function object. |
| `GetFunctionData([out] pBstrFunctionName As String*, [out] pUlNumPoints As ULong*, [in,out] pdArrOfXAxisValue As SAFEARRAY(Double)*, [in,out] pdArrOfYAxisValue As SAFEARRAY(Double)*)` | `void` | Gets function data. |
| `SetFunctionData(bstrFunctionName As String, ulNumPoints As ULong, pdArrOfXAxisValue As SAFEARRAY(Double)*, pdArrOfYAxisValue As SAFEARRAY(Double)*)` | `void` | Sets function data. |
