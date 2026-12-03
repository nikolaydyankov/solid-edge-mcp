<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / UnitsOfMeasure

## UnitsOfMeasure

*dispinterface* · `{431DF110-2D0D-11CF-9442-08003601E047}`

Allows you to convert internal measurement units to user-specified measurement units.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `ParseUnit(Index As Int, UnitString As String)` | `Variant` | Accepts a valid unit string as input and returns the corresponding value in database units. |
| `FormatUnit(Index As Int, Dbus As Double, [PrecisionConstant As Variant])` | `Variant` | Accepts a value in database units as input and returns a string in the user-specified unit and precision. |
| `Item(Index As Variant)` | [UnitOfMeasure*](UnitOfMeasure.md) | The items in a collection. |
