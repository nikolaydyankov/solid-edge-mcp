<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / AsmGussetPlateCollection

## AsmGussetPlateCollection

*dispinterface* · `{5085FC78-C8E3-4F59-87AC-B474E83A4CE7}`

Gusset Plate Collection

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `CreateGussetPlate(NumberOfBaseFaces As Long, BaseFaces As SAFEARRAY(Object)*, dGussetThickness As Double, dGussetValD1 As Double, dGussetValD2 As Double, [dGussetOffset As Double], [PlanerEntity As Object], [Material As Variant], [eGussetAlignmentType As GussetPlateAlignmentConstants], [eGussetThicknessDirection As GussetPlateThicknessDirConstants], [[out] enumForGussetplateErrorCode As GussetPlateErrorCode*])` | [AsmGussetPlate*](AsmGussetPlate.md) | read-only | Create Gusset Plate |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [AsmGussetPlate*](AsmGussetPlate.md) | The items in a collection. |
