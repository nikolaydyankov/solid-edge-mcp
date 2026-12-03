<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / UserDefinedSet

## UserDefinedSet

*dispinterface* · `{1AF1B287-C6E9-4B99-B3DC-87825FA7E36B}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | `IUnknown` |  |
| `Dissolve()` | `void` |  |
| `AddItems(NumOfItems As Long, ItemArray As SAFEARRAY(IUnknown)*)` | `void` |  |
