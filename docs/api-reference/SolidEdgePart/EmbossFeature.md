<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / EmbossFeature

## EmbossFeature

*dispinterface* · `{42F6DACE-EF0C-4CB4-8F30-1DC0E6E8DCEB}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `ShowDimensions` | `Boolean` | read/write | Controls the display of dimensions for the feature object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by a specified vector. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Clearance` | `Double` | read/write |  |
| `Thicken` | `Boolean` | read/write |  |
| `Thickness` | `Double` | read/write |  |
| `Side` | `Boolean` | read/write |  |
| `DieRounding` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `PunchSideRounding` | [FeaturePropertyConstants](enums.md#featurepropertyconstants) | read/write |  |
| `DieRadius` | `Double` | read/write |  |
| `PunchSideRadius` | `Double` | read/write |  |
| `EmbossTarget` | `Object` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `GetEmbossToolBodies([in,out] NumberOfTools As Long*, [in,out] ToolBodies As SAFEARRAY(Object)*)` | `void` |  |
| `SetEmbossToolBodies(NumberOfTools As Long, [in,out] ToolBodies As SAFEARRAY(Object)*)` | `void` |  |
| `Edit(TargetBody As Object, nNumTools As Long, ToolsArray As SAFEARRAY(Object)*, ThickenOn As Boolean, DefaultSide As Boolean, dClearance As Double, dThickness As Double, [DieRoundOption As FeaturePropertyConstants], [PunchCornerRoundOption As FeaturePropertyConstants], [dDieSideRadius As Double], [dPunchSideRadius As Double])` | `void` |  |
