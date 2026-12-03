<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / CurvesByTables

## CurvesByTables

*dispinterface* · `{CAE0366C-61AC-46B8-8EF0-B6683703E5D9}`

Represents a collection of CurveByTable objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [CurveByTable*](CurveByTable.md) | The items in a collection. |
| `Add(FilePath As String, [CoordinateSystem As Variant], [CurveType As Variant], [dTolerance As Variant], [Closure As Variant], [ClosureType As Variant], [UnitType As Variant])` | [CurveByTable*](CurveByTable.md) | Adds an occurrence of the referenced object. |
