<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / SymbolicPMI

## SymbolicPMI

*dispinterface* · `{1D0F4888-D931-45A9-9F9C-BD18EBCD8D27}`

Specifies all unique GOST weld types necessary in the fabrication of the weldment.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `HidePMI` | `Boolean` | read/write | Show or Hide the referenced PMI Gost Weld Symbol object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Select()` | `void` | Selects the referenced object in the active window. |
