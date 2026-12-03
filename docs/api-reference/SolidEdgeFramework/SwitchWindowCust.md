<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / SwitchWindowCust

## SwitchWindowCust

*dispinterface* · `{195C0BF2-FB0E-41D3-AA5A-8E084BE95851}`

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
| `Create(BasedOffTheme As Variant)` | [RibbonBarTheme*](RibbonBarTheme.md) | Create. |
| `Commit()` | `void` | Commit. |
| `Remove(Theme As Variant)` | `void` | Remove. |
| `EnumGraphicViews(pNumGraphicViews As Int*)` | `void` | EnumGraphicViews. |
| `NextGraphicView(strTitle As String*, strFullName As String*, fileType As Int*, hWnd As ULong*, bActive As ULong*, bDirty As ULong*)` | `void` | NextGraphicView. |
| `ActivateGraphicView(hWnd As ULong)` | `void` | ActivateGraphicView. |
