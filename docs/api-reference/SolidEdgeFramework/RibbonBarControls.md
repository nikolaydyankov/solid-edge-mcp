<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / RibbonBarControls

## RibbonBarControls

*dispinterface* · `{B047921F-A87F-4C17-8152-156802737B4B}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `ParentRibbonBarGroup` | [RibbonBarGroup*](RibbonBarGroup.md) | read-only | Returns the parent object for the referenced object. |
| `ParentRibbonBarControl` | [RibbonBarControl*](RibbonBarControl.md) | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [RibbonBarControl*](RibbonBarControl.md) | Returns an item in the collection. Valid inputs are a positive or negative integer index or the string name of the item. |
| `Insert(Item As Variant, AtItem As Variant, mode As RibbonBarInsertMode)` | [RibbonBarControl*](RibbonBarControl.md) | Returns the inserted item. The type of insert is defined by the mode parameter. For copy mode and move mode the inputs can be an object, a positive or negative integer index, or the string name of an item. For Create mode the first input must be a string. |
| `Remove(Item As Variant)` | `void` | Removes the item. Valid inputs are an item object, a positive or negative integer index, or the string name of the item. |
