<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FilletWelds

## FilletWelds

*dispinterface* · `{C75B9D6A-D6DC-11D4-A455-0004AC96A939}`

Represents a collection of FilletWeld objects.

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
| `Item(index As Variant)` | [FilletWeld*](FilletWeld.md) | The items in a collection. |
| `Add(NumberOfBaseFaces As Long, BaseFaces As SAFEARRAY(Object)*, NumberOfTargetFaces As Long, TargetFaces As SAFEARRAY(Object)*, LabelWeldDataObject As LabelWeldData*, FilletSetbackMethod As FilletWeldSetbackConstants, FilletBaseWidthOrThickness As Double, FilletTargetWidth As Double)` | [FilletWeld*](FilletWeld.md) | Adds an occurrence of the referenced object. |
