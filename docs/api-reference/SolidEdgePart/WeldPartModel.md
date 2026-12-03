<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WeldPartModel

## WeldPartModel

*dispinterface* · `{44006E96-43D4-11D4-A429-0004AC96A939}`

Represents a collection of the geometry (excluding weld beads) in a weldment document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Body` | `Object` | read-only | Returns the Body object for the referenced object. |
| `HoleGeometries` | [HoleGeometries*](HoleGeometries.md) | read-only | Returns the collection of HoleGeometry objects |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `FileName` | `String` | read-only | Returns the file name of the referenced document. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SaveBody(FileName As String, [NewDocumentType As Variant], [ParasolidVersion As Variant])` | `void` | Saves the body of this model to the specified document in the specified format |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
