<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / AssemblyTrimTubeFeature

## AssemblyTrimTubeFeature

*dispinterface* · `{95D03764-CB9D-4960-8D9F-4D000E9AFBDE}`

Represents an occurrence of an Assembly Tube Trim Feature in an Assembly document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `GetPrimaryTube()` | `Object` | Returns the current Primary Tube for the referenced Assembly Tube Trim Feature object. |
| `SetPrimaryTube(pPrimaryTube As Object)` | `void` | Replaces the Primary Tube parameter of a Assembly Tube Trim Feature object. |
| `GetSecondaryTubes([out] NumSecondaryTubes As Long*, [out] pSecondaryTubes As SAFEARRAY(Object)*)` | `void` | Returns the current secondary Tubes for the referenced Assembly Tube Trim Feature object. |
| `SetSecondaryTubes(NumSecondaryTubes As Long, pSecondaryTubes As SAFEARRAY(Object))` | `void` | Replaces the secondary Tube parameters of a Assembly Tube Trim Feature object. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
