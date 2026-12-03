<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Group

## Group

*dispinterface* · `{C1430B82-CE5D-11CE-9472-0800361C0602}`

An object in the Groups object collection.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Style` | `Object` | read-only | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `Dimensions` | [Dimensions*](Dimensions.md) | read-only | Returns the Dimensions collection object for the referenced Group. |
| `Leaders` | [Leaders*](Leaders.md) | read-only | Returns the Leaders collection object for the referenced Group. |
| `Balloons` | [Balloons*](Balloons.md) | read-only | Returns the Balloons collection object for the referenced Group. |
| `Lines2d` | [Lines2d*](Lines2d.md) | read-only | Returns the Lines2d collection object for the referenced Group. |
| `Circles2d` | [Circles2d*](Circles2d.md) | read-only | Returns the Circles2d collection object for the referenced Group. |
| `Arcs2d` | [Arcs2d*](Arcs2d.md) | read-only | Returns the Arcs2d collection object for the referenced Group. |
| `Ellipses2d` | [Ellipses2d*](Ellipses2d.md) | read-only | Returns the Ellipses2d collection object for the referenced Group. |
| `BSplineCurves2d` | [BSplineCurves2d*](BSplineCurves2d.md) | read-only | Returns the BsplineCurves2d collection object for the referenced Group. |
| `Points2d` | [Points2d*](Points2d.md) | read-only | Returns the Points2d collection object for the referenced Group. |
| `EllipticalArcs2d` | [EllipticalArcs2d*](EllipticalArcs2d.md) | read-only | Returns the EllipticalArcs2d collection object for the referenced Group. |
| `Curves2d` | [Curves2d*](Curves2d.md) | read-only | Returns the Curves2d collection object for the referenced Group. |
| `LineStrings2d` | [LineStrings2d*](LineStrings2d.md) | read-only | Returns the LineStrings2d collection object for the referenced Group. |
| `ComplexStrings2d` | [ComplexStrings2d*](ComplexStrings2d.md) | read-only | Returns the ComplexStrings2d collection object for the referenced Group. |
| `Boundaries2d` | [Boundaries2d*](Boundaries2d.md) | read-only | Returns the Boundaries2d collection object for the referenced Group. |
| `TextBoxes` | [TextBoxes*](TextBoxes.md) | read-only | Returns the TextBoxes collection object for the referenced Group. |
| `TextProfiles` | [TextProfiles*](TextProfiles.md) | read-only | Returns the TextProfiles collection object for the referenced Group. |
| `DatumFrames` | [DatumFrames*](DatumFrames.md) | read-only | Returns the DatumFrames collection object for the referenced Group. |
| `FeatureControlFrames` | [FeatureControlFrames*](FeatureControlFrames.md) | read-only | Returns the FeatureControlFrames collection object for the referenced Group. |
| `SurfaceFinishSymbols` | [SurfaceFinishSymbols*](SurfaceFinishSymbols.md) | read-only | Returns the SurfaceFinishSymbols collection object for the referenced Group. |
| `WeldSymbols` | [WeldSymbols*](WeldSymbols.md) | read-only | Returns the WeldSymbols collection object for the referenced Group. |
| `CenterMarks` | [CenterMarks*](CenterMarks.md) | read-only | Returns the CenterMarks collection object for the referenced Group. |
| `CenterLines` | [CenterLines*](CenterLines.md) | read-only | Returns the CenterLines collection object for the referenced Group. |
| `DatumTargets` | [DatumTargets*](DatumTargets.md) | read-only | Returns the DatumTargets collection object for the referenced Group. |
| `DatumPoints` | [DatumPoints*](DatumPoints.md) | read-only | Returns the DatumPoints collection object for the referenced Group. |
| `CornerAnnotations` | [CornerAnnotations*](CornerAnnotations.md) | read-only | Returns the CornerAnnotations collection object for the referenced Group. |
| `BoltHoleCircles` | [BoltHoleCircles*](BoltHoleCircles.md) | read-only | Returns the BoltHoleCircles collection object for the referenced object. |
| `Connectors` | [Connectors*](Connectors.md) | read-only |  |
| `Symbols` | `Object` | read-only | Returns the Symbols collection object for the referenced Group. |
| `Groups` | [Groups*](Groups.md) | read-only | Returns the Groups collection object in the referenced Group. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Visible` | `Boolean` | read/write | Controls the display of the referenced object. |
| `Locatable` | `Boolean` | read/write | Sets and returns the referenced Occurrence object's locatable state. If Locatable is True, the object can be located. |
| `Editable` | `Boolean` | read/write | Specifies whether or not the referenced Group object can be edited. |
| `UserDefinedName` | `String` | read/write | Sets and returns the user-defined name for the referenced Group object. |
| `DrawingViews` | `Object` | read-only | Returns the DrawingViews collection object for the referenced Group. |
| `LayoutElementType` *(hidden)* | [LayoutElementTypeConstants](enums.md#layoutelementtypeconstants) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Ungroup()` | `void` | Ungroups the referenced Group object. |
| `AddToGroup([NumObjects As Variant], [Objects As Variant])` | `void` | Adds a selected element to the referenced Group object. |
| `RemoveFromGroup([NumObjects As Variant], [Objects As Variant])` | `void` | Removes a nested Group object from its parent group and attaches it to the associated Sheet object. |
| `Item(Index As Variant)` | `Object` | The items in a collection. |
| `IsNested()` | `Long` | Specifies whether or not the referenced Group object is nested under another Group object. |
| `HasNested()` | `Long` | Specifies whether or not the referenced Group object contains nested Group objects. |
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Move(XFrom As Double, YFrom As Double, XTo As Double, YTo As Double)` | `void` | Moves the referenced object. |
| `Scale(Factor As Double)` | `void` | Scales the referenced object by a specified factor. |
| `Rotate(Angle As Double, x As Double, y As Double)` | `void` | Rotates the referenced object about the point specified by the angle in radians. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Duplicate([XDistance As Variant], [YDistance As Variant])` | `Object` | Copies the referenced object to a specified location, creating a new instance of the object with the same property values as the original. |
| `Mirror(x1 As Double, y1 As Double, x2 As Double, y2 As Double, [BooleanCopyFlag As Variant])` | `Object` | Copies the referenced object about an axis. |
| `BringToFront()` | `void` | Changes the display order of the referenced object by moving it in front of all other overlapping objects. |
| `BringForward()` | `void` | Changes the display order of the referenced object by moving it in front of the first object that obscures it. |
| `SendToBack()` | `void` | Changes the display order of visible objects by moving the referenced object behind all overlapping objects. |
| `SendBackward()` | `void` | Changes the display order of visible objects by moving the referenced object so that it is in back of the first object behind it. |
| `Select()` | `void` | Selects the referenced object in the active window. |
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
| `SetKeyPoint(Index As Long, x As Double, y As Double, z As Double)` | `void` | Sets the position for a specified key point. |
