<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / RibbonBars

## RibbonBars

*dispinterface* · `{9DF76F46-7386-4AC1-9ECC-2B1BDBF5F74F}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Parent` | [RibbonBarTheme*](RibbonBarTheme.md) | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [RibbonBar*](RibbonBar.md) | Returns an item in the collection. Valid inputs are a positive or negative integer index or the string name of the item. |
