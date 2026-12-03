<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Accelerator

## Accelerator

*dispinterface* · `{56271F1E-7387-46C1-A78D-0CA381997917}`

Represents a collection of KeyBinding objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Type` | [AcceleratorTypeConstants](enums.md#acceleratortypeconstants) | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [KeyBinding*](KeyBinding.md) | The items in a collection. |
| `Reset()` | `void` | Clears RoutingSlip and Accelerator objects.  For CommandBar objects, returns the built-in command bar to a default configuration. |
| `Remove(KeyCode As Long)` | `void` | Removes a specified object from the referenced collection. |
| `Add(CommandID As Long, KeyCode As Long)` | [KeyBinding*](KeyBinding.md) | Adds an occurrence of the referenced object. |
| `KeyBinding(KeyCode As Long)` | [KeyBinding*](KeyBinding.md) | Returns a KeyBinding object with the specified key code. |
| `BuildKeyCode(KeyModifier As Long, Key As Long)` | `Long` | Returns the key code (a Long) for the referenced Accelerator object. |
