<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / FeatureControlFrame

## FeatureControlFrame

*dispinterface* · `{2EBB2A92-C806-11CE-BB17-080036776C02}`

A graphic object used for conveying the acceptable tolerance or variation allowd on a feature or dimension.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Style` | [DimStyle*](DimStyle.md) | read-only | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `BoxAlignment` | `Boolean` | read/write | Sets and returns the status of the alignment of a feature control frame.  	 Note: This is a multi-level feature control option. if it's set true value, all first and second box would align and text move to the center of box. |
| `CompositeFrame` *(hidden)* | `Boolean` | read/write | Sets and returns the status of the datum information section of a feature control frame. |
| `Plane` | `Object` | read-only | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `FCFAllAround` | `Boolean` | read/write | Specifies whether or not an all around symbol is to be applied to the Leader of the referenced object. |
| `PrimaryFrame` | `String` | read/write | Sets and returns the primary frame text. |
| `SecondaryFrame` | `String` | read/write | Sets and returns the secondary frame text for the referenced FeatureControlFrame object. |
| `ProjectedToleranceFrame` *(hidden)* | `String` | read/write | Sets and returns the projected tolerance frame. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `BreakLineDistance` | `Double` | read/write | Sets and returns the length along the x axis that the break line traverses. |
| `BreakLine` | `Boolean` | read/write | Specifies whether or not a breakline is added between the leader line and the referenced dimensioning object. |
| `BreakLineDirection` | `Boolean` | read/write | Sets and returns the direction (left or right) in which the break line runs along the x axis. |
| `Leader` | `Boolean` | read/write | Specifies whether or not the referenced object has a leader line. |
| `VertexCount` | `Long` | read-only | Returns the number of vertices in the referenced object. |
| `KeyPointCount` | `Long` | read-only | Returns the number of keypoints/handles that are supported by the referenced object. |
| `RotationAngle` | `Double` | read/write |  |
| `TextScale` | `Double` | read/write | Sets and returns the text scale of the object. |
| `Layer` | `String` | read/write |  |
| `PMIPlane` | `Object` | read-only |  |
| `PMITrackDistance` | `Double` | read/write |  |
| `HidePMI` | `Boolean` | read/write | Show or Hide the referenced PMI Feature Control Frame object. |
| `FCFAllOver` | `Boolean` | read/write | Specifies whether or not an all over symbol is to be applied to the Leader of the referenced object. |
| `TertiaryFrame` | `String` | read/write | Sets and returns the tertiary frame text. |
| `QuaternaryFrame` | `String` | read/write | Sets and returns the quaternary frame text. |
| `CompositePrimaryAndSecondaryText` | `Boolean` | read/write | Sets and returns the composite status of primary and secondary text. |
| `CompositeSecondaryAndTertiaryText` | `Boolean` | read/write | Sets and returns the composite status of secondary and tertiary text. |
| `CompositeTertiaryAndQuaternaryText` | `Boolean` | read/write | Sets and returns the composite status of tertiary and quaternary text. |
| `Orientation` | [DimFCFOrientationConstants](enums.md#dimfcforientationconstants) | read/write | Sets and returns the orientation of feature control frame. |
| `LeaderTextConnectionPoint` | [DimFCFLeaderTextConnectionPointConstants](enums.md#dimfcfleadertextconnectionpointconstants) | read/write | Sets and returns the connection point of FCF text with leader or breakline. |
| `FCFBorderPointCount` | `Long` | read-only | Returns the number of border points on the object. |
| `PMIName` | `String` | read/write | Get and set the name of reference PMI annotation object. |
| `IsTerminatorAttachedToEntity` | `Boolean` | read-only | Returns TRUE if the referenced object has a terminator element. |
| `FCFSubscript` | `String` | read/write | Sets and returns the subscript text. |
| `FCFSuperscript` | `String` | read/write | Sets and returns the superscript text. |
| `FCFSuffix1` | `String` | read/write | Sets and returns the suffix 1 text. |
| `FCFSuffix2` | `String` | read/write | Sets and returns the suffix 2 text. |
| `FCFSuffix3` | `String` | read/write | Sets and returns the suffix 3 text. |
| `FCFSuffix4` | `String` | read/write | Sets and returns the suffix 4 text. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetTerminator(TerminatorObj As Object, x As Double, y As Double, z As Double, keyPoint As Boolean)` | `void` | Specifies a new object and/or connect point for the terminal end of an annotatino object's leader. |
| `GetTerminator([out] TerminatorObj As Object*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] keyPoint As Boolean*)` | `void` | Returns the object to which the terminal end of a dimensioning or annotation object's leader connects. |
| `SetFreeSpacePoint(x As Double, y As Double, z As Double)` | `void` | Specifies the coordinates of the terminal connect point for a leader line belonging to the referenced dimensioning object. |
| `GetFreeSpacePoint([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the coordinates of the terminal connect point for a leader line that belongs to the active dimensioning object. |
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Move(XFrom As Double, YFrom As Double, XTo As Double, YTo As Double)` | `void` | Moves the referenced object. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Duplicate([XDistance As Variant], [YDistance As Variant])` | `Object` | Copies the referenced object to a specified location, creating a new instance of the object with the same property values as the original. |
| `BringToFront()` | `void` | Changes the display order of the referenced object by moving it in front of all other overlapping objects. |
| `BringForward()` | `void` | Changes the display order of the referenced object by moving it in front of the first object that obscures it. |
| `SendToBack()` | `void` | Changes the display order of visible objects by moving the referenced object behind all overlapping objects. |
| `SendBackward()` | `void` | Changes the display order of visible objects by moving the referenced object so that it is in back of the first object behind it. |
| `Select()` | `void` | Selects the referenced object in the active window. |
| `GetVertices([out] VertexCount As Long*, [in,out] Vertices As SAFEARRAY(Double)*)` | `void` | Returns an array of vertex coordinates in a dimensioning object. |
| `SetVertices(VertexCount As Long, Vertices As SAFEARRAY(Double)*)` | `void` | Creates vertices in a dimensioning object from an array of x-y coordinates. |
| `GetVertex(Index As Long, [out] x As Double*, [out] y As Double*, z As Double*)` | `void` | Returns the coordinates of the referenced object based on a specified index. |
| `SetVertex(Index As Long, x As Double, y As Double, z As Double)` | `void` | Sets the coordinates of an existing vertex of the referenced object. |
| `InsertVertex(Index As Long, x As Double, y As Double, z As Double)` | `void` | Adds a vertex at a specified index causing indices of following vertices to increment by one. |
| `AddVertex(x As Double, y As Double, z As Double)` | `void` | Creates a vertex at the end of the object. |
| `RemoveVertex(Index As Long)` | `void` | Removes a vertex at a specified index, causing indices of following vertices to decrement by one. |
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
| `SetKeyPoint(Index As Long, x As Double, y As Double, z As Double)` | `void` | Sets the position for a specified key point. |
| `FCFBorderPointAtIndex(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the coordinates of a border point. |
| `GetDisplayData()` | [DisplayData*](DisplayData.md) |  |
| `PromoteToCurrentVersion()` | `void` | Promotes feature control frame to the latest version behavior, the same as if placing a new object. |
| `SetAlignmentShape(AlignmentShapeObj As Object, x As Double, y As Double)` | `void` | Connects annotation to alignment shape at specified point. |
| `GetAlignmentShape([out] AlignmentShapeObj As Object*, [out] x As Double*, [out] y As Double*)` | `void` | Returns alignment shape and alignment shape point |
| `TransformToModelCoordinates(InputX As Double, InputY As Double, InputZ As Double, [out] ModelX As Double*, [out] ModelY As Double*, [out] ModelZ As Double*)` | `void` | Transforms input XY coordinates to model coordinates. |
| `GetReferencedGeometry([out] ReferencedGeometries As SAFEARRAY(Object)*)` | `void` | Gets the referenced geometries set on PMI annotation. |
| `SetReferencedGeometry(ReferencedGeometries As SAFEARRAY(Object)*)` | `void` | Sets the referenced geometries on PMI annotation. |
| `GetReferencedObjectInfo([out] ReferencedObjects As SAFEARRAY(Object)*, [out] ReferencedObjectTypes As SAFEARRAY(ReferencedObjectTypeConstants)*)` | `void` | Return referred objects and their types on all the objects which can refer to other objects |
