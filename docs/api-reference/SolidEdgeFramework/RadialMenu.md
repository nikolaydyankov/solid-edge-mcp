<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / RadialMenu

## RadialMenu

*dispinterface* · `{48BF6A82-1E35-4679-9315-C3345BFD819A}`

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
| `Commit()` | `void` | Commits all pending changes to all RadialMenu and child items. |
| `Remove(Theme As Variant)` | `void` | Removes the theme from this collection. |
| `LoadPallets(strConfigFilename As String*)` | `void` | Loads the Radial Menu Pallets. |
| `SavePallets(strConfigFilename As String*)` | `void` | Saves the Radial Menu Pallets. |
| `DumpPallets(strLogfileName As String*)` | `void` | Dumps the Radial Menu Pallets to the given logfile. |
| `DumpPallet(strEnvironmentName As String*, strLogfileName As String*)` | `void` | Dumps the Radial Menu Pallet for the given environment to the given logfile. |
| `SetCommand(strEnvironmentName As String*, ring As Int, wedge As Int, cmdID As Int, imageID As Int)` | `void` | Set the command on the given wedge of the given ring of the Radial Menu Pallet for the given environment. |
| `RemoveCommand(strEnvironmentName As String*, ring As Int, wedge As Int)` | `void` | Removes the command on the given wedge of the given ring of the Radial Menu Pallet for the given environment. |
| `SwapCommands(strEnvironmentName As String*, ring1 As Int, wedge1 As Int, ring2 As Int, wedge2 As Int)` | `void` | Swaps the commands on the given wedges of the given rings of the Radial Menu Pallet for the given environment. |
