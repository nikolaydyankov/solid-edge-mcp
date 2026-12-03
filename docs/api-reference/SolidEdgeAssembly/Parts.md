<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Parts

## Parts

*dispinterface* · hidden · `{DDAE90B0-4A6F-11CE-951A-08003601BE52}`

A collection of Part objects.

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
| `Item(Index As Variant)` | [Part*](Part.md) | The items in a collection. |
| `AddByFilename(PartFileName As String)` | [Part*](Part.md) | Adds a part to the active assembly. |
| `AddWithTransform(PartFileName As String, OriginX As Double, OriginY As Double, OriginZ As Double, AngleX As Double, AngleY As Double, AngleZ As Double)` | [Part*](Part.md) | Adds a part to the active assembly using a transformed coordinate system. |
| `AddWithMatrix(PartFileName As String, Matrix As SAFEARRAY(Double)*)` | [Part*](Part.md) | Adds a part to the active assembly using a transformation matrix. |
