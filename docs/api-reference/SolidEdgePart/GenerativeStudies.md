<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / GenerativeStudies

## GenerativeStudies

*dispinterface* · `{A84EF4B7-5954-47E4-8553-D4C64041F766}`

A collection of Generative Design study objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `ActiveStudy` | [GenerativeStudy*](GenerativeStudy.md) | read/write | Returns the active Generative Design study. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [GenerativeStudy*](GenerativeStudy.md) | The items in a collection. |
| `Add()` | [GenerativeStudy*](GenerativeStudy.md) | Adds a Generative Design study. |
