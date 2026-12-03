<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ProfileSet

## ProfileSet

*dispinterface* · `{A54FFB93-F42E-11CE-8BB6-080036ACF801}`

Acts as the owner of a Profiles collection object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Profiles` | [Profiles*](Profiles.md) | read-only | Returns the Profiles collection object. |
| `IsUnderDefined` | `Boolean` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `SketchRecomputeEvents` | [SketchRecomputeEvents*](../SolidEdgeFramework/SketchRecomputeEvents.md) | read-only | Returns the SketchRecomputeEvents object for the referenced ProfileSet/Sketch object. |
| `MovetoSketchAllowed` | `Boolean` | read-only | Returns True if the ProfileSet is allowed to move the geometry to a sketch |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `MovetoSketch(MoveDependentProfilesOfFeature As Boolean)` | [Sketch*](Sketch.md) | Creates new sketch by Moving the ProfileSet geometry and includes that Sketch geometry to ProfileSet. |
