<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PartFilletWelds

## PartFilletWelds

*dispinterface* · `{FA40549D-91C0-45C2-98DE-4B30A1268005}`

Represents a collection of PartFilletWeld objects.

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
| `Item(index As Variant)` | [PartFilletWeld*](PartFilletWeld.md) | The items in a collection. |
| `Add(NumberOfBaseFaces As Long, BaseFaces As SAFEARRAY(Object)*, NumberOfTargetFaces As Long, TargetFaces As SAFEARRAY(Object)*, LabelWeldDataObject As LabelWeldData*, FilletSetbackMethod As FilletWeldSetbackConstants, FilletBaseWidthOrThickness As Double, FilletTargetWidth As Double)` | [PartFilletWeld*](PartFilletWeld.md) | Adds an occurrence of the referenced object. |
