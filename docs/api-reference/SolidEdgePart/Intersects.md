<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Intersects

## Intersects

*dispinterface* · `{ABE70C87-2BCE-4EBD-B76B-AE233DA4FD64}`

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
| `Item(index As Variant)` | [Intersect*](Intersect.md) | The items in a collection. |
| `Add(nNumTargets As Long, TargetArray As SAFEARRAY(Object)*, nNumTools As Long, ToolsArray As SAFEARRAY(Object)*, TargetDesignBodyOption As SETargetDesignBodyOption, TargetConstructionBodyOption As SETargetConstructionBodyOption)` | [Intersect*](Intersect.md) |  |
