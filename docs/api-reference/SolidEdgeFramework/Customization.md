<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Customization

## Customization

*dispinterface* · `{6442B504-1C6A-4C7C-9C49-31A20985A33C}`

An object that is sued to Customize the UI

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Parent` | [Application*](Application.md) | read-only | Returns the parent object for the referenced object. |
| `RibbonBarThemes` | [RibbonBarThemes*](RibbonBarThemes.md) | read-only | Returns the RibbonBarThemes collection object, which is used to customize the ribbon bar layout. |
| `RadialMenu` | [RadialMenu*](RadialMenu.md) | read-only | Returns the RadialMenus collection object, which is used to customize the radial menu layout. |
| `SwitchWindowCust` | [SwitchWindowCust*](SwitchWindowCust.md) | read-only | Returns the SwitchWindow collection object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `BeginCustomization()` | `void` | Must call this method at the start of customization. |
| `EndCustomization()` | `void` | Must call this method at the end of customization to free up resources. |
