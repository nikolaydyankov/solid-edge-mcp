<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / RefAxis

## RefAxis

*dispinterface* · `{C6B68A90-62ED-11CE-9556-0800361FFA01}`

Defines the axis of conical-based features.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Global` | `Boolean` | read-only | Specifies whether or not the referenced object is a global reference plane. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `StartPoint([in,out] StartPoint As SAFEARRAY(Double)*)` | `void` | Sets the start point of the referenced object. |
| `EndPoint([in,out] EndPoint As SAFEARRAY(Double)*)` | `void` | Sets the end point of the referenced object. |
| `Direction([in,out] Direction As SAFEARRAY(Double)*)` | `void` | Sets the direction of the referenced object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
