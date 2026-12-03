<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / TechnicalRequirements

## TechnicalRequirements

*dispinterface* · `{207DE73E-967E-489D-904E-64EDDD8D1D1F}`

A collection of Technical Requirements objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [TechnicalRequirement*](TechnicalRequirement.md) | The items in a collection. |
| `Add(x1 As Double, y1 As Double, z1 As Double, techDetails As Variant, [NumberType As TextNumberTypeConstants], [numberFormat As TextNumberFormatConstants], [title As String])` | [TechnicalRequirement*](TechnicalRequirement.md) | Adds an occurrence of the referenced object. |
