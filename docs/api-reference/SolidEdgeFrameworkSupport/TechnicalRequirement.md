<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / TechnicalRequirement

## TechnicalRequirement

*dispinterface* · `{A627E691-8D0C-4583-96B2-05E883F3DDA7}`

A Technical Requirements object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `NumberingFormat` | [TextNumberFormatConstants](enums.md#textnumberformatconstants) | read/write | Sets and returns the Numbering format used in Technical Requirement object. |
| `NumberType` | [TextNumberTypeConstants](enums.md#textnumbertypeconstants) | read/write | Sets and returns the Numbering type used in Technical Requirement object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `GetOrigin([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the origin for the referenced object. |
| `SetOrigin(x As Double, y As Double, z As Double)` | `void` | Redefines the offset between the lower left corner of the window and the object's origin. |
| `GetDisplayedDetails()` | `Variant` | Gets displayed details from Technical Requirement object. This will return map of Text and Number. |
| `GetDisplayedTitle()` | `String` | Gets displayed title of Technical Requirement object. |
| `GetReferencedObjectInfo([out] ReferencedObjects As SAFEARRAY(Object)*, [out] ReferencedObjectTypes As SAFEARRAY(ReferencedObjectTypeConstants)*)` | `void` | Return referred objects and their types on all the objects which can refer to other objects |
