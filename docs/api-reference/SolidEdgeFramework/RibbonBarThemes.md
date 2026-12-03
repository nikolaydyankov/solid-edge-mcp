<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / RibbonBarThemes

## RibbonBarThemes

*dispinterface* · `{6C140BA1-E93A-4D4A-8B07-CEE1578A2F0B}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Parent` | [Customization*](Customization.md) | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [RibbonBarTheme*](RibbonBarTheme.md) | Returns an item in the collection. Valid inputs are a positive or negative integer index or the string name of the item. |
| `Create(BasedOffTheme As Variant)` | [RibbonBarTheme*](RibbonBarTheme.md) | Creates a new RibbonBarTheme from an existing RibbonBarTheme. Accepts a string or RibbonBarTheme as input. |
| `Commit()` | `void` | Commits all pending changes to all RibbonBarThemes and child items. |
| `Remove(Theme As Variant)` | `void` | Removes the theme from this collection. |
| `ActivateTheme(Theme As Variant)` | `void` | Activates a particular ribbon bar theme. |
