<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / ModelNode

## ModelNode

*dispinterface* · `{50E8A417-2A6D-11D4-A4C3-0004AC9695CB}`

Represents the relationship between a drawing view and a part, assembly, or weld.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `FileName` | `String` | read-only | Sets and Returns the file name of the referenced document. |
| `ModelType` | [ModelNodeTypeConstants](enums.md#modelnodetypeconstants) | read-only | Returns the model type for the referenced ModelLink or ModelNode object. |
| `Visible` | `Boolean` | read-only | Specifies whether or not the referenced object is displayed to the screen. |
| `ItemNumber` | `Long` | read/write | Specifies the item number associated with the referenced ModelNode object. |
| `IncludeInPartsList` | `Boolean` | read/write | Controls whether or not an occurrence is included in physical property calculations. |
| `IsBallooned` | `Boolean` | read-only | Returns True if the referenced ModelNode object is ballooned in any of the drawing views contained in the draft document. |
| `ModelNodes` | [ModelNodes*](ModelNodes.md) | read-only | Returns the ModelNodes collection object for the referenced ModelLink or ModelNode object. |
| `ComponentName` | `String` | read-only |  |
| `CutLength` | `Double` | read-only |  |
| `IsAssemblyContainedPart` | `Boolean` | read-only | Returns True if the referenced ModelNode object is AssemblyContainedPart. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetAssemblyReferenceKey([in,out] ReferenceKey As SAFEARRAY(Byte)*, [[out] KeySize As Variant*])` | `void` | Returns a key than can be used to refer to the corresponding assembly occurrence in the associated assembly document. |
