<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / WeldSymbol

## WeldSymbol

*dispinterface* · `{1690DD42-E132-11CE-BB3B-080036776C02}`

Specifies all unique weld types necessary in the fabrication of the weldment.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Style` | [DimStyle*](DimStyle.md) | read-only | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `ZSymbol` | `Boolean` | read/write | Specifies whether or not the Z weld symbol modifier is included in the referenced object. |
| `Tail` | [DimWeldTailTypeConstants](enums.md#dimweldtailtypeconstants) | read/write | Specifies whether the less than symbol appears at the end of the breaklline. |
| `DashLine` | [DimWeldDashLineTypeConstants](enums.md#dimwelddashlinetypeconstants) | read/write | Sets and returns the relative position of the dash lines for the referenced weld symbol object. |
| `WeldInField` | `Boolean` | read/write | Specifies whether or not the 'weld in field' display style is included in the referenced object. |
| `OffsetTopBottom` | `Boolean` | read/write | Specifies whether the top and bottom weld types are offset or aligned. |
| `WeldAllAround` | `Boolean` | read/write | Specifies whether or not the 'weld all around' display style is included in the referenced object. |
| `Symmetrical` | `Boolean` | read/write | Specifies whether or not the referenced object is symmetrical. |
| `TopNote1` | `String` | read/write | Sets and returns the Top Note 1 text. |
| `TopNote2` | `String` | read/write | Sets and returns the Top Note 2 text. |
| `TopTreatmentType` | [DimWeldTreatmentTypeConstants](enums.md#dimweldtreatmenttypeconstants) | read/write | Sets and returns the display style to use for the top treatment portion of the referenced object. |
| `TopType` | [DimWeldTypeConstants](enums.md#dimweldtypeconstants) | read/write | Sets and returns the top type for the referenced object. |
| `TopNote3` | `String` | read/write | Sets and returns the Top Note 3 text. |
| `TopNoteZ` | `String` | read/write | Sets and returns the Top Note Z text. |
| `TailNote` | `String` | read/write | Sets and returns the tail note text. |
| `BottomNote1` | `String` | read/write | Sets and returns the Bottom Note 1 text for the referenced object. |
| `BottomNote2` | `String` | read/write | Sets and returns the Bottom Note 2 text for the referenced object. |
| `BottomTreatmentType` | [DimWeldTreatmentTypeConstants](enums.md#dimweldtreatmenttypeconstants) | read/write | Sets and returns the treatment display style to use for the bottom treatment portion of the referenced object. |
| `BottomType` | [DimWeldTypeConstants](enums.md#dimweldtypeconstants) | read/write | Sets and returns the bottom type for the referenced object. |
| `BottomNote3` | `String` | read/write | Sets and returns the Bottom Note 3 text for the referenced object. |
| `BottomNoteZ` | `String` | read/write | Sets and returns the Bottom Note Z text for the referenced object. |
| `Plane` | `Object` | read-only | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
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
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `TailNote2` | `String` | read/write |  |
| `TopNoteCSize` | `String` | read/write |  |
| `BottomNoteCSize` | `String` | read/write |  |
| `TopNoteAngle` | `String` | read/write |  |
| `BottomNoteAngle` | `String` | read/write |  |
| `TopNoteDepth` | `String` | read/write |  |
| `BottomNoteDepth` | `String` | read/write |  |
| `TopPosOffset` | `Int` | read/write |  |
| `BottomPosOffset` | `Int` | read/write |  |
| `TextScale` | `Double` | read/write | Sets and returns the text scale of the object. |
| `Layer` | `String` | read/write |  |
| `PMIPlane` | `Object` | read-only |  |
| `PMITrackDistance` | `Double` | read/write |  |
| `HidePMI` | `Boolean` | read/write | Show or Hide the referenced PMI Weld Symbol object. |
| `TopWeldModifier` | [DimWeldModifierConstants](enums.md#dimweldmodifierconstants) | read/write | Sets and returns the top weld modifier for the referenced object. |
| `BottomWeldModifier` | [DimWeldModifierConstants](enums.md#dimweldmodifierconstants) | read/write | Sets and returns the bottom weld modifier for the referenced object. |
| `PMIName` | `String` | read/write | Get and set the name of reference PMI annotation object. |
| `WeldInFieldFlagDirection` | [WeldSymbolFlagDirectionConstants](enums.md#weldsymbolflagdirectionconstants) | read/write | Sets and returns the 'weld in field' flag direction of the referenced Weld Symbol object. |
| `CenterType` | [DimWeldTypeConstants](enums.md#dimweldtypeconstants) | read/write | Sets and returns the center type for the referenced object. |
| `IsTerminatorAttachedToEntity` | `Boolean` | read-only | Returns TRUE if the referenced object has a terminator element. |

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
| `GetVertices([out] VertexCount As Long*, [in,out] Vertices As SAFEARRAY(Double)*)` | `void` | Returns an array of vertex coordinates in a dimensioning object. |
| `SetVertices(VertexCount As Long, Vertices As SAFEARRAY(Double)*)` | `void` | Creates vertices in a dimensioning object from an array of x-y coordinates. |
| `GetVertex(Index As Long, [out] x As Double*, [out] y As Double*, z As Double*)` | `void` | Returns the coordinates of the referenced object based on a specified index. |
| `SetVertex(Index As Long, x As Double, y As Double, z As Double)` | `void` | Sets the coordinates of an existing vertex of the referenced object. |
| `InsertVertex(Index As Long, x As Double, y As Double, z As Double)` | `void` | Adds a vertex at a specified index causing indices of following vertices to increment by one. |
| `AddVertex(x As Double, y As Double, z As Double)` | `void` | Creates a vertex at the end of the object. |
| `RemoveVertex(Index As Long)` | `void` | Removes a vertex at a specified index, causing indices of following vertices to decrement by one. |
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
| `SetKeyPoint(Index As Long, x As Double, y As Double, z As Double)` | `void` | Sets the position for a specified key point. |
| `GetDisplayData()` | [DisplayData*](DisplayData.md) |  |
| `PromoteToCurrentVersion()` | `void` | Promotes weld symbol to the latest version behavior, the same as if placing a new object. |
| `SetAlignmentShape(AlignmentShapeObj As Object, x As Double, y As Double)` | `void` | Connects annotation to alignment shape at specified point. |
| `GetAlignmentShape([out] AlignmentShapeObj As Object*, [out] x As Double*, [out] y As Double*)` | `void` | Returns alignment shape and alignment shape point |
| `TransformToModelCoordinates(InputX As Double, InputY As Double, InputZ As Double, [out] ModelX As Double*, [out] ModelY As Double*, [out] ModelZ As Double*)` | `void` | Transforms input XY coordinates to model coordinates. |
| `SetCenterTreatmentTypes(AboveType As DimWeldTreatmentTypeConstants, BelowType As DimWeldTreatmentTypeConstants)` | `void` | Sets the top and bottom treatment display styles to use for the center treatment portion of the referenced object. |
| `GetCenterTreatmentTypes([out] AboveType As DimWeldTreatmentTypeConstants*, [out] BelowType As DimWeldTreatmentTypeConstants*)` | `void` | Returns the top and bottom treatment display styles used for the center treatment portion of the referenced object. |
| `GetReferencedGeometry([out] ReferencedGeometries As SAFEARRAY(Object)*)` | `void` | Gets the referenced geometries set on PMI annotation. |
| `SetReferencedGeometry(ReferencedGeometries As SAFEARRAY(Object)*)` | `void` | Sets the referenced geometries on PMI annotation. |
