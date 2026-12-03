<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SplitFaces

## SplitFaces

*dispinterface* · `{C613A6D6-4797-483C-B5CA-DC4DBCC41179}`

A collection of SplitFace objects.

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
| `Item(index As Variant)` | [SplitFace*](SplitFace.md) | The items in a collection. |
| `Add(NumberOfTargets As Long, TargetsArray As SAFEARRAY(Object)*, NumberOfTools As Long, ToolsArray As SAFEARRAY(Object)*)` | [SplitFace*](SplitFace.md) | Adds an occurrence of the referenced object. |
| `AreValidTargets(NumberOfTargets As Long, TargetsArray As SAFEARRAY(Object)*)` | `Boolean` | Returns True if the specified target elements are valid input for a SplitFace feature. |
| `IsValidTool(NumberOfTargets As Long, TargetsArray As SAFEARRAY(Object)*, pTool As Object)` | `Boolean` | Returns True if the specified splitting element is valid for the specified target surfaces. |
