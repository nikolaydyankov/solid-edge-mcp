<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Balloon

## Balloon

*dispinterface* · `{4A603C12-E750-11CE-BB40-080036776C02}`

An annotation object that consists of text contained within a closed shape.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Style` | [DimStyle*](DimStyle.md) | read-only | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `BalloonType` | [DimBalloonTypeConstants](enums.md#dimballoontypeconstants) | read/write | Sets and returns the shape of the referenced Balloon object. |
| `BalloonSides` | `Int` | read/write | Sets and returns the number of sides for an N-sided balloon. |
| `BalloonDirection` | [DimBalloonDirTypeConstants](enums.md#dimballoondirtypeconstants) | read/write | Sets and returns the orientation of the referenced Balloon object. |
| `BalloonSize` | `Double` | read/write | Sets and returns the size of the referenced Balloon object. |
| `BalloonText` | `String` | read/write | Sets and returns the text string that is displayed in the referenced Balloon object. |
| `DisplayByItemNumber` | `Boolean` | read/write | Specifies whether or not the display of the referenced Balloon object is by item number. |
| `Plane` | `Object` | read-only | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `Callout` | `Long` | read/write | Specifies whether or not a callout is to be used with the referenced Balloon object. |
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
| `BalloonTextLower` | `String` | read/write |  |
| `BalloonTextPrefix` | `String` | read/write |  |
| `BalloonTextSuffix` | `String` | read/write |  |
| `LinkToPartsList` | `Boolean` | read/write |  |
| `DisplayItemCount` | `Boolean` | read/write |  |
| `RotationAngle` | `Double` | read/write |  |
| `TextScale` | `Double` | read/write | Sets and returns the text scale of the object. |
| `Layer` | `String` | read/write |  |
| `BalloonDisplayedText` | `String` | read-only |  |
| `BalloonDisplayedTextLower` | `String` | read-only |  |
| `BalloonDisplayedTextPrefix` | `String` | read-only |  |
| `BalloonDisplayedTextSuffix` | `String` | read-only |  |
| `PMIPlane` | `Object` | read-only |  |
| `PMITrackDistance` | `Double` | read/write |  |
| `CalloutAllAround` | `Boolean` | read/write | Display all around symbol for Callout at the connect point of the leader line and break line. |
| `HidePMI` | `Boolean` | read/write | Show or Hide the referenced PMI Balloon object. |
| `CalloutAllOver` | `Boolean` | read/write | Display all over symbol for Callout at the connect point of the leader line and break line. |
| `CalloutBorder` | `Boolean` | read/write | Callout border displays the border around callout text. Use TRUE to turn ON callout border. |
| `CalloutBorderHorizontalGap` | `Double` | read/write | Callout border horizontal gap. This gap will decide the horizontal spacing between callout border and text on both side and it will override dimension style parameter 'Text clearance gap'. |
| `CalloutBorderVerticalGap` | `Double` | read/write | Callout border vertical gap. This gap will decide the vertical spacing between callout border and text on both side and it will override dimension style parameter 'Vertical box gap'. |
| `CalloutTextWidth` | `Double` | read/write | Specifies the width of the callout text. Only used when CalloutWidthFixedAutoAspectRatio or CalloutWidthFixedWrapText is TRUE. |
| `CalloutTextAspectRatio` | `Double` | read/write | Callout text aspect ratio. It will be override dimension style parameter for ‘Callout text aspect ratio’. |
| `CalloutTextWidthMode` | [DimCalloutTextWidthModeConstants](enums.md#dimcallouttextwidthmodeconstants) | read/write | Gets or sets the text width mode on the callout. CalloutTextWidth should be defined prior to setting to FixedAutoAspectRatio or FixedWrapText. |
| `CalloutHorizontalAlignment` | [TextJustificationConstants](enums.md#textjustificationconstants) | read/write | Sets and returns the horizontal alignment of callout text. |
| `CalloutLeaderTextConnectionPoint` | [DimCalloutLeaderTextConnectionPointConstants](enums.md#dimcalloutleadertextconnectionpointconstants) | read/write | Sets and returns the connection point of the leader or breakline to the callout. |
| `BalloonLeaderTextConnectionPoint` | `Int` | read/write | Sets and returns the connection point of the leader or breakline to the balloon.  Point 0 is at the center, 1 is default left, 2 is default right, 3 and higher are the next points in the clockwise direction from default left. |
| `CalloutBalloonBreaklineDirection` | [DimCalloutBalloonBreaklineDirectionConstants](enums.md#dimcalloutballoonbreaklinedirectionconstants) | read/write | Sets and returns the breakline direction for callout and balloon. |
| `FSBalloonOverridePrefixText` | `String` | read/write | Gets or sets the overridden prefix text of individual balloon in FS balloon stack. |
| `FSBalloonOverrideSuffixText` | `String` | read/write | Gets or sets the overridden suffix text of individual balloon in FS balloon stack. |
| `CalloutParallel` | `Boolean` | read/write | Get and set the parallel text property for callout. If true then callout text will be parallel to the connected element. |
| `PMIName` | `String` | read/write | Get and set the name of reference PMI annotation object. |
| `IsTerminatorAttachedToEntity` | `Boolean` | read-only | Returns TRUE if the referenced object has a terminator element. |
| `LinkToFOAPartsList` | `Boolean` | read/write |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetTerminator(TerminatorObj As Object, x As Double, y As Double, z As Double, keyPoint As Boolean)` | `void` | Specifies a new object and/or connect point for the terminal end of an annotatino object's leader. |
| `GetTerminator([out] TerminatorObj As Object*, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] keyPoint As Boolean*)` | `void` | Returns the object to which the terminal end of a dimensioning or annotation object's leader connects. |
| `SetFreeSpacePoint(x As Double, y As Double, z As Double)` | `void` | Specifies the coordinates of the terminal connect point for a leader line belonging to the referenced dimensioning object. |
| `GetFreeSpacePoint([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the coordinates of the terminal connect point for a leader line that belongs to the active dimensioning object. |
| `SetItemNumber(ulItemNumber As Long)` | `void` | Sets the item number for the referenced Balloon object. |
| `GetItemNumber([out] pulItemNumber As Long*)` | `void` | Returns the item number for the referenced Balloon object. |
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Move(XFrom As Double, YFrom As Double, XTo As Double, YTo As Double)` | `void` | Moves the referenced object. |
| `Scale(Factor As Double)` *(hidden)* | `void` | Scales the referenced object by a specified factor. |
| `Rotate(Angle As Double, x As Double, y As Double)` *(hidden)* | `void` | Rotates the referenced object about the point specified by the angle in radians. |
| `Range([out] XMinimum As Double*, [out] YMinimum As Double*, [out] XMaximum As Double*, [out] YMaximum As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Duplicate([XDistance As Variant], [YDistance As Variant])` | `Object` | Copies the referenced object to a specified location, creating a new instance of the object with the same property values as the original. |
| `Mirror(x1 As Double, y1 As Double, x2 As Double, y2 As Double, [BooleanCopyFlag As Variant])` *(hidden)* | `Object` | Copies the referenced object about an axis. |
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
| `AddFSStackBalloon(Direction As DimBalloonDirTypeConstants)` | `void` | Add Fastener System stack to existing balloon |
| `RemoveFSStackBalloon()` | `void` | Removes the Fastener System stack |
| `BalloonHorizontalAlignment(Alignment As TextHorizontalAlignmentConstants)` | `void` | Align undeline vertically stacked balloon text |
| `GetDisplayData()` | [DisplayData*](DisplayData.md) |  |
| `FSBalloonClearOverrides()` | `void` | Clears all individual overrides made to prefix and/or suffix text of balloons in FS balloon stack and sets earlier prefix and/or suffix text of entire FS stack to all balloons. |
| `PromoteToCurrentVersion()` | `void` | Promotes balloon or callout to the latest version behavior, the same as if placing a new object. |
| `SetAlignmentShape(AlignmentShapeObj As Object, x As Double, y As Double)` | `void` | Connects annotation to alignment shape at specified point. |
| `GetAlignmentShape([out] AlignmentShapeObj As Object*, [out] x As Double*, [out] y As Double*)` | `void` | Returns alignment shape and alignment shape point |
| `TransformToModelCoordinates(InputX As Double, InputY As Double, InputZ As Double, [out] ModelX As Double*, [out] ModelY As Double*, [out] ModelZ As Double*)` | `void` | Transforms input XY coordinates to model coordinates. |
| `GetReferencedGeometry([out] ReferencedGeometries As SAFEARRAY(Object)*)` | `void` | Gets the referenced geometries set on PMI annotation. |
| `SetReferencedGeometry(ReferencedGeometries As SAFEARRAY(Object)*)` | `void` | Sets the referenced geometries on PMI annotation. |
| `GetReferencedObjectInfo([out] ReferencedObjects As SAFEARRAY(Object)*, [out] ReferencedObjectTypes As SAFEARRAY(ReferencedObjectTypeConstants)*)` | `void` | Return referred objects and their types on all the objects which can refer to other objects |
