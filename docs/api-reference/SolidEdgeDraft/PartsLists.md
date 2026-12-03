<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / PartsLists

## PartsLists

*dispinterface* · `{86F045DB-AD81-11D3-A431-0004AC9695CB}`

Represents a collection of PartsList objects.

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
| `Item(Index As Variant)` | [PartsList*](PartsList.md) | The items in a collection. |
| `Add(DrawingView As DrawingView*, SavedSettings As String, AutoBalloon As Long, CreatePartsList As Long)` | [PartsList*](PartsList.md) | Adds an occurrence of the referenced object. |
| `AddEx(DrawingView As DrawingView*, LinkToActive As Long, SavedSettings As String, AutoBalloon As Long, CreatePartsList As Long)` | [PartsList*](PartsList.md) | Adds an occurrence of the referenced object. |
| `AddFamilyOfAssemblyPartsList(DrawingView As DrawingView*, LinkToActive As Long, SavedSettings As String, AutoBalloon As Long, CreatePartsList As Long)` | [PartsList*](PartsList.md) | Adds an occurrence of the referenced object. |
| `AddFromExistingPartsList(pExistingPartsList As PartsList*, AssemblyFileFullPath As String)` | [PartsList*](PartsList.md) | Adds an occurrence of the referenced object. |
