<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Unions

## Unions

*dispinterface* · `{2B079B74-EB49-46EE-B308-32D3DADD6AB5}`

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
| `Item(index As Variant)` | [Union*](Union.md) | The items in a collection. |
| `Add(nNumTargets As Long, TargetArray As SAFEARRAY(Object)*, nNumTools As Long, ToolsArray As SAFEARRAY(Object)*, TargetDesignBodyOption As SETargetDesignBodyOption, TargetConstructionBodyOption As SETargetConstructionBodyOption)` | [Union*](Union.md) |  |
