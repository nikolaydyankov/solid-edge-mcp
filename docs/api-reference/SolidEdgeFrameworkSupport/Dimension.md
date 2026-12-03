<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Dimension

## Dimension

*dispinterface* · `{3F12B760-2211-11CE-9B15-08003601CEDF}`

Stores characteristics such as size, distance, and angle.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Value` | `Double` | read/write | Sets or returns the value of the referenced Dimension object. |
| `Style` | [DimStyle*](DimStyle.md) | read/write | Sets and returns the active style on dimension |
| `DimensionType` | [DimTypeConstants](enums.md#dimtypeconstants) | read-only | Sets and returns the type of dimension for the referenced object. |
| `Constraint` | `Boolean` | read/write | Sets and returns the Constraint property for the referenced dimension object. |
| `Leader` | `Boolean` | read-only | Specifies whether or not the referenced object has a leader line. |
| `Jogged` | `Boolean` | read/write | Specifies whether or not the referenced Dimension object is jogged. |
| `TerminatorPosition` | `Boolean` | read/write | Determines the position (inside or outside of the projection lines) of the terminator for the referenced Dimension object. |
| `OffsetLeader` | `Boolean` | read-only | Specifies whether or not the referenced Dimension object has the offset leader line. |
| `BreakPosition` | [DimBreakPositionConstants](enums.md#dimbreakpositionconstants) | read/write | Sets and returns the break position for the referenced Dimension object. |
| `BreakDistance` | `Double` | read/write | Sets and returns the break distance for the referenced Dimension object. |
| `MeasurementAxis` *(hidden)* | `Boolean` | read/write | Specifies whether the referenced Dimension object determines the measurement axis from the object it measures or from the default axis view. |
| `MeasurementAxisDirection` | `Boolean` | read/write | Specifies the direction in which the linear distance is measured for the referenced Dimension object. |
| `ProjectionLineDirection` | `Boolean` | read/write | Specifies the projection line direction. |
| `ProjectionArc` | [DimProjArcConstants](enums.md#dimprojarcconstants) | read/write | Sets and returns the projection arc for the referenced Dimension object. |
| `OriginLineDirection` | `Boolean` | read/write | Specifies the orientation of the origin line for coordinate dimensions. |
| `MeasureLineDirection` | `Boolean` | read/write | Determines the direction of measurement for coordinate dimensions. |
| `AngleClockwise` | `Boolean` | read/write | Returns True if the referenced Dimension object measures the angle clockwise. |
| `TrackDistance` | `Double` | read/write | Sets and returns the track distance of the referenced Dimension object. |
| `LeaderDistance` | `Double` | read/write | Sets and returns the leader distance of the referenced Dimension object. |
| `PrefixString` | `String` | read/write | Sets and returns the prefix string to be displayed along with the dimension text. |
| `SuffixString` | `String` | read/write | Sets and returns the suffix string to be displayed along with the dimension text. |
| `SubfixString` | `String` | read/write | Sets and returns the subfix text to be displayed along with the dimension text. |
| `SuperfixString` | `String` | read/write | Sets and returns the superfix text to be displayed along with the dimension text. |
| `OverrideString` | `String` | read/write | Sets and returns the override value set on the referenced Dimension object. |
| `PrimaryUpperTolerance` | `String` | read/write | Sets and returns the text for the primary upper tolerance value. |
| `PrimaryLowerTolerance` | `String` | read/write | Sets and returns the text for the primary lower tolerance value. |
| `PrimaryToleranceSymbol` | `String` | read/write | Sets and returns the text for the primary tolerance symbol of the referenced Dimension object. |
| `SecondaryUpperTolerance` | `String` | read/write | Sets and returns the text for the secondary upper tolerance value. |
| `SecondaryLowerTolerance` | `String` | read/write | Sets and returns the text for the secondary lower tolerance value. |
| `SecondaryToleranceSymbol` *(hidden)* | `String` | read/write | Sets and returns the text for the secondary tolerance symbol of the referenced Dimension object. |
| `DisplayType` | [DimDispTypeConstants](enums.md#dimdisptypeconstants) | read/write | Sets and returns the display type for the referenced object. |
| `TrackAngle` | `Double` | read/write | Sets and returns the angle between the referenced Dimension object and the object it measures. |
| `TextScale` | `Double` | read/write | Sets and returns the text scale of the object. |
| `AngleCompliment` | `Boolean` | read/write | Specifies whether or not the referenced dimension measures the compliment value. |
| `DisplayHalf` | `Boolean` | read/write | Sets and returns the Display Half flag for symmetrical and radial diameter dimensions. |
| `DisplayByName` *(hidden)* | `Boolean` | read/write | Specifies whether or not the referenced Dimension object is displayed by its name. |
| `Inspection` | `Boolean` | read/write | Determines whether or not an inspection bubble is applied to the referenced Dimension object. |
| `Plane` *(hidden)* | `Object` | read-only | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `Axis` | `Object` | read/write | Sets and returns the object used as the axis for the referenced object. It must be a line. |
| `PrefixInside` | `Boolean` | read/write | Specifies whether or not prefix text for the referenced Dimension object is placed inside the associated basic dimension or inspection box. |
| `StatusOfDimension` | [DimStatusConstants](enums.md#dimstatusconstants) | read-only | Returns the status(Detached, Error, Driving, Driven) of the referenced dimension object. |
| `GroupMemberType` | [DimGroupMemberTypeConstants](enums.md#dimgroupmembertypeconstants) | read-only | Returns the type of group(Stack, Chain, Coordinate or Not a Group) to which referenced dimension object belongs. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `SecondValue` | `Double` | read/write | Returns the chamfer dimension angle. |
| `OverrideChamferAngleString` | `String` | read/write | Returns the chamfer dimension angle override string. |
| `ChamferDimensionMode` | [DimChamferModeConstants](enums.md#dimchamfermodeconstants) | read-only | Returns the mode of chamfer dimension (along axis, callout perpendicular, or callout parallel). |
| `VariableTableName` | `String` | read/write | Returns the name used in the variable table. |
| `MeasurementAxisEx` | [DimAxisModeConstants](enums.md#dimaxismodeconstants) | read/write | Sets and returns the axis mode of a Dimension. |
| `ProjectionLineAngle1` | `Double` | read-only |  |
| `ProjectionLineAngle2` | `Double` | read-only |  |
| `Formula` | `String` | read/write |  |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `Expose` | `Long` | read/write |  |
| `ExposeName` | `String` | read/write |  |
| `SubfixString2` | `String` | read/write | Sets and returns the subfix2 text to be displayed along with the dimension text. |
| `SubfixAlignment` | [SubfixAlignmentConstants](enums.md#subfixalignmentconstants) | read/write |  |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `AbsoluteTrackDistance` | `Double` | read-only |  |
| `PMIPlane` | `Object` | read-only |  |
| `PMITrackDistance` | `Double` | read/write |  |
| `UseStandardLimitAndFitTolerance` | `Boolean` | read/write | Extract tolerances from standards tables when TRUE. Use user-defined tolerances when FALSE. When TRUE, use appropriate DisplayType and use HoleClass and/or ShaftClass properties. |
| `HoleClassString` | `String` | read/write | Hole Class String. This string must match a class in the standards table, e.g. H7. |
| `ShaftClassString` | `String` | read/write | Shaft Class String. This string must match a class in the standards table, e.g. h7. |
| `InhibitZeroToleranceDisplay` | `Boolean` | read/write | Inhibit display of zero tolerance value |
| `HidePMI` | `Boolean` | read/write | Show or Hide the referenced PMI Dimension object. |
| `PrefixDisplayedText` | `String` | read-only | Returns the evaluated Prefix text. |
| `SuperfixDisplayedText` | `String` | read-only | Returns the evaluated Superfix text. |
| `SuffixDisplayedText` | `String` | read-only | Returns the evaluated Suffix text. |
| `SubfixDisplayedText` | `String` | read-only | Returns the evaluated Subfix text. |
| `Subfix2DisplayedText` | `String` | read-only | Returns the evaluated Subfix2 text. |
| `RadialExtensionDistance` | `Double` | read/write | Sets and returns the extension distance of radial and half displayed diameter dimensions. Negative is away from the terminator. |
| `True3DSketchDimension` | `Boolean` | read/write | Sets and returns the True3DSketchDimension property for the referenced dimension object. |
| `UnitsType` | `Int` | read/write | Sets and returns units type on dimension object. |
| `IsReadOnly` | `Boolean` | read-only | Returns whether the dimension is read only. |
| `EnablePrefix` | `Boolean` | read/write | Sets and Returns the display status of prefix data |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetJogPoint1Distance(Value As Double)` | `void` | Sets the JogPoint1 distance for the jogged line in a Dimension. |
| `GetJogPoint1Distance([out] Value As Double*)` | `void` | Returns the JogPoint1 distance for the jogged line in a Dimension. |
| `SetJogPoint2(x As Double, y As Double)` | `void` | Sets the JogPoint2 distance for the jogged line in a Dimension. |
| `GetJogPoint2([out] x As Double*, [out] y As Double*)` | `void` | Returns the JogPoint2 distance for the jogged line in a Dimension. |
| `SetJogPoint3Distance(Value As Double)` | `void` | Sets the JogPoint3 distance for the jogged line in a Dimension. |
| `GetJogPoint3Distance([out] Value As Double*)` | `void` | Sets the JogPoint3 distance for the jogged line in a Dimension. |
| `SetTextOffsets(x As Double, y As Double)` | `void` | Sets the offsets for the dimension text of the referenced Dimension object. |
| `GetTextOffsets([out] x As Double*, [out] y As Double*)` | `void` | Returns the offsets for the dimension text of the referenced Dimension object. |
| `GetRelatedCount([out] Count As Long*)` | `void` | Returns the number of objects to which the referenced Dimension is related. |
| `GetRelated(Index As Long, [out] GraphicObject As Object*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] keyPoint As Boolean*)` | `void` | Returns the related object at the specified index. |
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Move(XFrom As Double, YFrom As Double, XTo As Double, YTo As Double)` *(hidden)* | `void` | Moves the referenced object. |
| `Scale(Factor As Double)` *(hidden)* | `void` | Scales the referenced object by a specified factor. |
| `Rotate(Angle As Double, x As Double, y As Double)` *(hidden)* | `void` | Rotates the referenced object about the point specified by the angle in radians. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Duplicate([XDistance As Variant], [YDistance As Variant])` *(hidden)* | `Object` | Copies the referenced object to a specified location, creating a new instance of the object with the same property values as the original. |
| `Mirror(x1 As Double, y1 As Double, x2 As Double, y2 As Double, [BooleanCopyFlag As Variant])` *(hidden)* | `Object` | Copies the referenced object about an axis. |
| `BringToFront()` | `void` | Changes the display order of the referenced object by moving it in front of all other overlapping objects. |
| `BringForward()` | `void` | Changes the display order of the referenced object by moving it in front of the first object that obscures it. |
| `SendToBack()` | `void` | Changes the display order of visible objects by moving the referenced object behind all overlapping objects. |
| `SendBackward()` | `void` | Changes the display order of visible objects by moving the referenced object so that it is in back of the first object behind it. |
| `Select()` | `void` | Selects the referenced object in the active window. |
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
| `SetKeyPoint(Index As Long, x As Double, y As Double, z As Double)` | `void` | Sets the position for a specified key point. |
| `GetDisplayData()` | [DisplayData*](DisplayData.md) |  |
| `AddProjectionLineBreaks()` | `void` |  |
| `ClearProjectionLineBreaks()` | `void` |  |
| `GetBreakingDimensionsCount()` *(hidden)* | `Long` |  |
| `SetPMIEditDirection(editDirectionConst As PMIEditDirectionConstants)` | `void` | Set the edit direction of the PMI dimension. The input constant determines which direction to move on edit value. |
| `GetDiscreteValues([out] pnumDiscreteValues As Int*, [out] DiscreteValues As SAFEARRAY(Double)*)` | `void` | Returns discrete values and number of discrete values of the referenced dimension object. |
| `SetDiscreteValues(numDiscreteValues As Int, DiscreteValues As SAFEARRAY(Double)*)` | `void` | Sets discrete values to the referenced dimension object. |
| `GetMultipleJogPoints([out] numJogPoints As Int*, [out] initialYOffset As Double*, [out] XOffsets As SAFEARRAY(Double)*, [out] YOffsets As SAFEARRAY(Double)*, [out] DistBet2Jogs As SAFEARRAY(Double)*)` | `void` | Sets and returns number and offsets of jog points of the referenced dimension object. |
| `SetMultipleJogPoints(numJogPoints As Int, initialYOffset As Double, XOffsets As SAFEARRAY(Double)*, YOffsets As SAFEARRAY(Double)*, DistBet2Jogs As SAFEARRAY(Double)*)` | `void` | Sets and returns number and offsets of jog points of the referenced dimension object. |
| `GetComment()` | `String` |  |
| `SetComment(Comment As String)` | `void` |  |
| `UpdateStatus()` | [DimStatusConstants](enums.md#dimstatusconstants) | Updates the reference dimension object and returns its status after update. |
| `RemoveFromAlignmentSet()` | `void` | Removes the dimension from alignment set |
| `BreakAlignmentSet()` | `void` | Breaks the alignment set alllowing the dimensions to move independently |
| `ReattachToDrawingView(DrawingView As Object)` | [DimReattachStatusConstants](enums.md#dimreattachstatusconstants) | Reattaches the referenced dimension to a specified drawing view and returns the status after reattach. |
| `GetValueDiscreteValues([out] DiscreteValues As SAFEARRAY(Double)*)` | `void` | Sets and returns discrete values on dimension object as double. |
| `SetValueDiscreteValues(DiscreteValues As SAFEARRAY(Double)*)` | `void` | Sets and returns discrete values on dimension object as double. |
| `AddDiscreteValue(DiscreteValue As Double)` | `void` | Adds new discrete value to existing list of discrete values of dimension object. |
| `RemoveDiscreteValue(DiscreteValue As Double)` | `void` | Removes discrete value from existing list of discrete values of dimension object. |
| `SetValueRangeValues(LowValue As Double, Condition As Int, HighValue As Double)` | `void` | Sets and returns value range of dimension object. |
| `GetValueRangeValues([out] LowValue As Double*, [out] Condition As Int*, [out] HighValue As Double*)` | `void` | Sets and returns value range of dimension object. |
| `GetValueRangeHighValue([out] pdHighValue As Double*)` | `void` | Sets and returns high value from value range of dimension object. |
| `SetValueRangeHighValue(dHighValue As Double)` | `void` | Sets and returns high value from value range of dimension object. |
| `GetValueRangeLowValue([out] pdHighValue As Double*)` | `void` | Sets and returns low value from value range of dimension object. |
| `SetValueRangeLowValue(dHighValue As Double)` | `void` | Sets and returns low value from value range of dimension object. |
| `ClearLimitsOrDiscreteValues()` | `void` | Clears limits or discrete values on dimension object. |
| `GetValueOutOfRange()` | `Double` | Returns out of range value on the dimension object. |
| `GetValueEx([out] pdValue As Double*, seUnitsType As seUnitsTypeConstants)` | `void` | Sets and returns dimension value in document units or database units as double. |
| `SetValueEx(dValue As Double, seUnitsType As seUnitsTypeConstants)` | `void` | Sets and returns dimension value in document units or database units as double. |
| `AutoScaleSketch(dValue As Double, [out] Value As Boolean*)` | `void` | Sets the value of Dimension object and applies scale of change to the entire sketch |
| `SetValueAndUpdateCache(dValue As Double, seUnitsType As seUnitsTypeConstants)` | `void` | sets the value and updates assembly solve cache |
| `SetOrientation(Value As DimensionOrientationConstants)` | `void` | Sets horizontal or vertical orientation |
| `SetQuadrant(Value As AngularDimensionQuadrantConstants)` | `void` | Sets quadrant |
