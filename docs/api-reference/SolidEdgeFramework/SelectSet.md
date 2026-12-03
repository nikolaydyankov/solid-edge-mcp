<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / SelectSet

## SelectSet

*dispinterface* · `{F9293970-4812-11CE-9647-0800367E0502}`

A temporary grouping of one or more selected objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Type` | [ObjectType](enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Add(Dispatch As Object)` | `void` | Adds an occurrence of the referenced object. |
| `Remove(Index As Variant)` | `void` | Removes a specified object from the referenced collection. |
| `RemoveAll()` | `void` | Removes all objects from the referenced object. |
| `Item(Index As Variant)` | `Object` | The items in a collection. |
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `AddAll()` | `void` | Enables you to select all the objects on the active sheet. |
| `CopyProfile()` | `void` |  |
| `CutProfile()` | `void` |  |
| `SuspendDisplay()` | `void` | Suspends select set display. |
| `ResumeDisplay()` | `void` | Resumes select set display. |
| `RefreshDisplay()` | `void` | Refreshes the select set display. |
