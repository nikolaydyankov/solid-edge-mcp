<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / WireRun

## WireRun

*dispinterface* · `{E6D8B4BC-FDFF-4373-85AC-C189E3C031F9}`

An occurrence of a wire run.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `WirePaths` | [WireRunPaths*](WireRunPaths.md) | read-only | Returns the WirePaths collection object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Occurrence` | [Occurrence*](Occurrence.md) | read-only | Returns the Occurrence object for the referenced relationship object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddWirePath(WirePath As WirePath*)` | `void` | Adds a wire path. |
| `RemoveWirePath(WirePath As WirePath*)` | `void` | Removes a wire path. |
| `IsFrozen([out] bFrozen As Boolean*)` | `void` |  |
| `IsLinked([out] bLinked As Boolean*)` | `void` |  |
| `Freeze()` | `void` |  |
| `Thaw()` | `void` |  |
| `BreakLink()` | `void` |  |
