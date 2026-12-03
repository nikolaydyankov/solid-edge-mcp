<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / TextBox

## TextBox

*dispinterface* · `{429065F0-98D6-11CE-93F4-080036373002}`

A rectangular element that contains paragraphs of text or symbols.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Edit` | [TextEdit*](TextEdit.md) | read-only | Returns the TextEdit object associated with the referenced TextBox object. |
| `Height` | `Double` | read/write | Returns the height of the referenced object. |
| `Width` | `Double` | read/write | Returns the width of the referenced object. |
| `RotationAngle` | `Double` | read/write | Sets and returns the angle, in radians, at which the object is rotated along its major axis. |
| `BorderType` | [TextBorderTypeConstants](enums.md#textbordertypeconstants) | read/write | Sets and returns the border type for the referenced TextBox object. |
| `BorderLineStyle` | `String` | read/write | Sets and returns the line style used to draw the border line of the referenced TextBox object. |
| `BorderLineWidth` | `Double` | read/write | Sets and returns the color of the border when BorderVisible is True. |
| `BorderLineColor` | `Long` | read/write | Sets and returns the color used to draw the border of the referenced TextBox object. |
| `BorderOffset` | `Double` | read/write | Sets and returns the distance between the border and the text box for the referenced TextBox object. |
| `VerticalAlignment` | [TextVerticalAlignmentConstants](enums.md#textverticalalignmentconstants) | read/write | Sets and returns the vertical alignment of the text within the text box. |
| `Justification` | [TextJustificationConstants](enums.md#textjustificationconstants) | read/write | Sets and returns the horizontal and vertical justification of the text for the referenced TextBox object. |
| `Fill` | `Boolean` | read/write | Specifies whether or not the background of the referenced TextBox is to be filled. |
| `Shadow` | `Boolean` | read/write | Specifies the status of the shadow feature for the referenced TextBox object. |
| `FillColor` | `Long` | read/write | Sets and returns the color with which to fill the background of an object. |
| `ShadowOffset` | `Double` | read/write | Sets and returns the offset of the shadow feature from the border for the referenced TextBox object. |
| `FlowDirection` *(hidden)* | [TextFlowDirectionConstants](enums.md#textflowdirectionconstants) | read/write | Sets and returns the direction of the text flow. |
| `FlowOrientation` | [TextFlowOrientationConstants](enums.md#textfloworientationconstants) | read/write | Sets and returns the orientation of the text flow. |
| `Text` | `String` | read/write | Sets and returns the text within the referenced TextBox object. |
| `PropertyText` | `String` | write-only | Sets and returns the property text within the referenced TextBox object. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `PlacementType` | [TextPlacementTypeConstants](enums.md#textplacementtypeconstants) | read/write | Sets and returns the placement type for the referenced TextBox object. |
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
| `TextScale` | `Double` | read/write | Sets and returns the text scale of the object. |
| `HorizontalAlignment` | [TextHorizontalAlignmentConstants](enums.md#texthorizontalalignmentconstants) | read/write | Sets and returns the horizontal alignment of the text within a paragraph. |
| `TabStopWidth` | `Double` | read/write | Sets and returns the default Tab Stop width for the referenced TextBox object. |
| `MinimumAspectRatio` | `Double` | read/write | Sets and returns the Minimum Aspect Ratio Textbox can have |
| `LineSpacingType` | [TextLineSpacingTypeConstants](enums.md#textlinespacingtypeconstants) | read/write | Sets and returns the Line spacing type for the referenced TextBox object. |
| `TextControlType` | [TextControlTypeConstants](enums.md#textcontroltypeconstants) | read/write | Sets and returns the Text Control type for the referenced TextBox object. |
| `LineSpacing` | `Double` | read/write | Sets and returns the amount of space between two lines in a paragraph for the referenced object. |
| `ActualTextLength` | `Double` | read-only | Returns the length of the character string in the longest line of text. |
| `FillBackgroundColor` | `Boolean` | read/write | Specifies whether or not to fill the referenced TextBox object with background color. |
| `Watermark` | `Boolean` | read/write | Sets the textbox as watermark textbox |
| `ParallelToScreen` | `Long` | read/write | Sets and returns the Parallel to screen property of the referenced Textbox object |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetOrigin(x As Double, y As Double, z As Double)` | `void` | Redefines the offset between the lower left corner of the window and the object's origin. |
| `GetOrigin([out] x As Double*, [out] y As Double*, [out] z As Double*)` | `void` | Returns the origin for the referenced object. |
| `FindAndReplacePropertyText(findText As String, propText As String, ReplaceAll As Boolean)` | `void` | Find and replaces first or all instances of a string with the property text |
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
| `GetKeyPoint(Index As Long, [out] x As Double*, [out] y As Double*, [out] z As Double*, [out] KeypointType As KeyPointType*, [out] HandleType As Long*)` | `void` | Returns information about a specified key point. |
| `SetKeyPoint(Index As Long, x As Double, y As Double, z As Double)` | `void` | Sets the position for a specified key point. |
| `PromoteToCurrentVersion()` | `void` | Promotes text box to the latest version behavior, the same as if placing a new object. |
| `GetReferencedObjectInfo([out] ReferencedObjects As SAFEARRAY(Object)*, [out] ReferencedObjectTypes As SAFEARRAY(ReferencedObjectTypeConstants)*)` | `void` | Return referred objects and their types on all the objects which can refer to other objects |
| `ReplaceTextWithSymbol(Text As String)` | `void` | Replaces text with two letter code with symbol |
| `SaveAsNote(NoteName As String, bNoteOverWrite As Boolean)` | `void` | Saves the referenced Textbox object as Note in the Note Library |
