<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / CoordinateSystem

## CoordinateSystem

*dispinterface* · `{A71C54E7-F998-11D2-BEE5-080036B4D502}`

Represents an occurrence of a user-defined coordinate system in a Part or Sheet Metal document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `CoordinateSystemType` | [CoordinateSystemTypeConstants](enums.md#coordinatesystemtypeconstants) | read-only | Returns the type of the Coordinate System. |
| `RotationType` | [CoordinateSystemRotationTypeConstants](enums.md#coordinatesystemrotationtypeconstants) | read/write | Rotate about Self or Global |
| `OffsetType` | [CoordinateSystemOffsetTypeConstants](enums.md#coordinatesystemoffsettypeconstants) | read-only | Offset about Global or Relative to other Coordinate System |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Axis(AxisType As CoordinateSystemFeatureConstants)` | `Object` | read-only | Sets and returns the Axis object about which the referenced object revolves. |
| `Plane(PlaneType As CoordinateSystemFeatureConstants)` | `Object` | read-only | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `Style` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetOrientation([[out] XOffset As Variant*], [[out] YOffset As Variant*], [[out] ZOffset As Variant*], [[out] XRotation As Variant*], [[out] YRotation As Variant*], [[out] ZRotation As Variant*], [RelativeToParent As Variant], [ZFirstRotation As Variant])` | `void` | Returns the offsets and angular orientations about the axes of the base coordinate system for the referenced CoordinateSystem object. |
| `SetOrientation([XOffset As Variant], [YOffset As Variant], [ZOffset As Variant], [XRotation As Variant], [YRotation As Variant], [ZRotation As Variant])` | `void` | Sets the offsets and angular orientations about the axes of the base coordinate system for the referenced CoordinateSystem object. |
| `SetByGeometry([FirstAxisType As CoordinateSystemFeatureConstants], [FirstAxisEdgeOrFaceProxy As Object], [FirstAxisDirection As FeaturePropertyConstants], [SecondAxisType As CoordinateSystemFeatureConstants], [SecondAxisEdgeOrFaceProxy As Object], [SecondAxisDirection As FeaturePropertyConstants], [AnyEdgeToDefineOrigin As Object], [KeyPointFlags As KeyPointType], [XOffset As Variant], [YOffset As Variant], [ZOffset As Variant])` | `void` | Sets the coordinate geometry by the geometry |
| `EditRelativeToCoordinateSystem(MakeThisCoordSysNonRelative As Boolean, [RelativeToCoordSystem As CoordinateSystem*], [AnyEdgeToDefineOrigin As Object], [KeyPointFlags As KeyPointType], [XOffset As Variant], [YOffset As Variant], [ZOffset As Variant], [XRotation As Variant], [YRotation As Variant], [ZRotation As Variant])` | `void` | Edit the RelativeTo Coordinate System. |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
