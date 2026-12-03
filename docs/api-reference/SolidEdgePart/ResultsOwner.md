<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ResultsOwner

## ResultsOwner

*dispinterface* · `{16ACB20B-91A8-438F-9D23-587C349DC044}`

Study Owner Interface

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [ModesOwner*](ModesOwner.md) | Get Modesowner object. |
| `SetActiveModesOwner(ppActiveModesOwnerUnk As Object)` | `void` | Set a modeowner as active. |
| `GetActiveModesOwner([out] ppActiveModesOwnerUnk As Object*)` | `void` | Get currently active mode owner. |
| `SetProperties(dwProps As ULong)` | `void` | Set result properties. |
| `GetProperties([out] pdwProps As ULong*)` | `void` | Get results properties. |
| `GetErrorData([out] nErrorStatus As ULong*)` | `void` | Get error code. |
