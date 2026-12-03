<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / PMIModelViews

## PMIModelViews

*dispinterface* · `{69548F7B-81FF-434C-8A6B-58F5967491B8}`

A collection of PMI Model View objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [PMIModelView*](PMIModelView.md) | The items in a collection. |
| `Add(Text As String, RenderMode As PMIRenderModeConstants)` | [PMIModelView*](PMIModelView.md) | Adds an occurrence of the referenced object. |
| `AddByStandardViewOrientation(ViewOrientation As PMIModelViewStandardOrientationConstants, RenderMode As PMIRenderModeConstants, bReplaceExistingModelView As Long)` | [PMIModelView*](PMIModelView.md) | Adds a PMI Model View from a Standard View Orientation |
