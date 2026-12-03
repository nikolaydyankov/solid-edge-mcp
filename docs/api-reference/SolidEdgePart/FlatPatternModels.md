<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FlatPatternModels

## FlatPatternModels

*dispinterface* · `{2DFE01A2-B6B8-458A-B628-1B85F2178ABC}`

Flatpattern models collection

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
| `Item(index As Variant)` | [FlatPatternModel*](FlatPatternModel.md) | The items in a collection. |
| `Add(DesignModel As Object)` | [FlatPatternModel*](FlatPatternModel.md) | Creates flat pattern model |
| `AddFlatPatternBodyFeature(ImportFileName As String, DesignModel As Object)` | [Model*](Model.md) | Adds Flat Pattern dumb body feature |
