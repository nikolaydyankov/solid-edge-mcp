<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / Sections

## Sections

*dispinterface* · `{823E92A0-5EB1-11CE-956A-08003601DFE5}`

Represents a collection of Section objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `WorkingSection` | [Section*](Section.md) | read-only | Returns the Section object associated with the working section. |
| `BackgroundSection` | [Section*](Section.md) | read-only | Returns the Section object associated with the background section. |
| `Get2DModelSheet` | [Sheet*](Sheet.md) | read-only | Returns the 2D Model Sheet. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Add([Name As Variant])` *(hidden)* | [Section*](Section.md) | Adds an occurrence of the referenced object. |
| `Item(Index As Variant)` | [Section*](Section.md) | The items in a collection. |
