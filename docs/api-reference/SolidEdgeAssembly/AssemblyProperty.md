<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyProperty

## AssemblyProperty

*dispinterface* · `{59C0A0E8-E6C9-47B9-B8FC-C808EEC586F3}`

Allows creation and manipulation of wiring attributes.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddPropertyItem(ItemName As String, ItemType As PropertyTypeConstants, ItemValue As Variant)` | `void` | Adds a property item. |
| `DeletePropertyItem(ItemName As String)` | `void` | Deletes a property item. |
| `DeleteAllItems()` | `void` | Deletes all property items. |
| `GetNameByIndex(IndexOfItem As Long)` | `String` | Returns the item name by index. |
| `GetItemValue(ItemName As String)` | `Variant` | Returns the item value. |
| `GetItemType(ItemName As String)` | [PropertyTypeConstants](../SolidEdgePart/enums.md#propertytypeconstants) | Returns the item type. |
| `UpdateItemValue(CurrentItemName As String, CurrentItemType As PropertyTypeConstants, NewItemValue As Variant)` | `void` | Updates the item value. |
| `GetDefaultValues([in,out] NumberOfEntries As Long*, [in,out] DefaultValues As SAFEARRAY(Variant)*)` | `void` |  |
