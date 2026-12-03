<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Environment

## Environment

*dispinterface* · `{024091D0-2BDB-11CE-8E45-08003601BBD5}`

The menus and accelerators to a Window object.  Defines the set of commands that can be run while a window associated to an environment is active.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Caption` | `String` | read/write | Sets and returns the caption of the referenced object. |
| `Index` | `Int` | read-only | Returns the numeric index for the active object. |
| `Name` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | [Environments*](Environments.md) | read-only | Returns the parent object for the referenced object. |
| `CommandBars` | [CommandBars*](CommandBars.md) | read-only | Returns the CommandBars object for the referenced Environment object. |
| `Accelerators` | [Accelerators*](Accelerators.md) | read-only | Returns the Accelerators object for the referenced Environment object. |
| `SubTypeName` | `String` | read-only |  |
| `CommandCategories` | [CommandCategories*](CommandCategories.md) | read-only | Returns the Command Categories object for the referenced Environment object. |
| `CATID` | `String` | read-only | Returns the CATID/GUID of the referenced Environment object. |
| `CustomizeDisplayName` | `String` | read-only | Returns the name displayed in the customization dilaog. |
| `CommandInfo(CommandID As Long)` | [CommandInfo*](CommandInfo.md) | read-only | Returns the CommandInfo for the specified command identifier. |

