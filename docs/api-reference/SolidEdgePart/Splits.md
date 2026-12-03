<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Splits

## Splits

*dispinterface* · `{FB3A33EF-4E8A-4884-B013-B6474CB38BB5}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [Split*](Split.md) | The items in a collection. |
| `Add(nNumTargets As Long, TargetArray As SAFEARRAY(Object)*, nNumTools As Long, ToolsArray As SAFEARRAY(Object)*, TargetDesignBodyOption As SETargetDesignBodyOption, TargetConstructionBodyOption As SETargetConstructionBodyOption)` | [Split*](Split.md) |  |
