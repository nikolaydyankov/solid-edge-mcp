<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / HoleTable

## HoleTable

*dispinterface* · `{4CCC6305-EE3B-11D4-A556-0004AC9695CB}`

Represents an instance of a Hole Table in an associated DraftDocument object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Holes` | [HTHoles*](HTHoles.md) | read-only | Returns an HTHoles object for the referenced HoleTable object. |
| `SavedSettings` | `String` | write-only | Returns the saved settings for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Update()` | `void` | Updates the referenced object. |
| `Delete()` | `void` | Deletes the referenced object. |
