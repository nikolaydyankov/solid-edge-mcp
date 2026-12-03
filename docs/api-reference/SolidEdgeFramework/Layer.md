<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Layer

## Layer

*dispinterface* · `{296B0542-E53B-11CE-9DFA-08003601E012}`

An object in the Layers collection object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `IsEmpty` | `Boolean` | read-only | Specifies whether or not the referenced object is empty. |
| `Key` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Description` | `String` | read/write | Returns a user-specified description of the referenced object. |
| `Show` | `Boolean` | read/write | Specifies whether or not the layer is shown. |
| `Locatable` | `Boolean` | read/write | Specifies whether or not the layer is locatable. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Activate()` | `void` | Makes the referenced object the active one. |
| `ShowInContext(Context As Object)` | `void` | Show on specified sheet. |
| `HideInContext(Context As Object)` | `void` | Hide on specified sheet. |
| `MakeLocatableInContext(Context As Object)` | `void` | Make locatable on specified sheet. |
| `MakeNonLocatableInContext(Context As Object)` | `void` | Make non-locatable on specified sheet. |
| `ActivateInContext(Context As Object)` | `void` | Make active on specified sheet. |
| `IsShownInContext(Context As Object)` | `Boolean` | Specifies whether or not the layer is shown o the specified sheet. |
| `IsLocatableInContext(Context As Object)` | `Boolean` | Specifies whether or not the layer is locatable on the specified sheet. |
| `ShowOnly()` | `void` | Show only this layer and hide all other layers. |
| `ShowOnlyInContext(Context As Object)` | `void` | Show only this layer and hide all other layers on the specified sheet. |
| `DeleteLayerAndObjects()` | `void` | Delete layer and all objects on that layer. |
| `ShowEverywhere()` | `void` | Show layer in all contexts. |
| `HideEverywhere()` | `void` | Hide layer in all contexts except where the layer is active. |
| `MoveAllObjectsToLayer(NewLayerDispatch As Object)` | `void` | Move all objects from one layer to another. |
