<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / SheetWindow

## SheetWindow

*dispinterface* · `{C7A308CB-428A-11CE-84A7-08003601C5F3}`

A 2-D view type that displays sheets and has a tab user interface.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `ActiveSheet` | [Sheet*](Sheet.md) | read/write | Returns the active Sheet object. |
| `ActiveSection` | [Section*](Section.md) | read/write | Returns the active sheet's Section object.  Sheets are grouped into sections: WorkingSection, BackgroundSection, and 2dModelSection. |
| `ActiveSectionType` | [SheetSectionTypeConstants](enums.md#sheetsectiontypeconstants) | read/write | Specifies the type of Section that the active sheet is a member of. |
| `DisplaySheetTabs` | `Boolean` | read/write | Specifies whether or not sheet tabs for the referenced SheetWindow object are displayed. |
| `DisplaySectionTabs` *(hidden)* | `Boolean` | read/write | Specifies whether or not section tabs for the referenced SheetWindow object are displayed. |
| `TransparentDisplay` | `Boolean` | read/write | Specifies whether or not transparent display is on. |
| `SheetTabRatio` | `Double` | read/write | Sets and returns the ratio of the width of the window sheet tabs to the width of the window horizontal scrollbar. |
| `SectionTabRatio` *(hidden)* | `Double` | read/write | Sets and returns the ratio of the height of the window section tabs to the height of the window vertical scrollbar. |
| `SelectedSheets` | [SelectedSheets*](SelectedSheets.md) | read-only | Returns a collection of all selected sheets in the referenced window. |
| `Zoom` | `Double` | read/write | Sets and returns the display size of the window contents. |
| `UsableHeight` | `Int` | read-only | Returns the height of the usable vertical space in the application window area. |
| `UsableWidth` | `Int` | read-only | Returns the height of the usable vertical space in the application window area. |
| `DisplayHScroll` | `Boolean` | read/write | Specifies whether or not the horizontal scroll bar is displayed. |
| `DisplayVScroll` | `Boolean` | read/write | Specifies whether or not the vertical scroll bar is displayed. |
| `Backdrop` | [BackDrop*](../SolidEdgeFrameworkSupport/BackDrop.md) | read-only | Returns the BackDrop object for the referenced SheetWindow object. |
| `DisplayAsPrinted` | `Boolean` | read/write | Specifies whether or not the objects that belong to the referenced SheetWindow object are displayed as they will print. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Caption` | `String` | read/write | Sets and returns the caption of the referenced object. |
| `Environment` | `String` | read/write | Returns the Environment object for the referenced Window object. |
| `Height` | `Int` | read/write | Returns the height of the referenced object. |
| `hWnd` | `Long` | read-only | Returns the window handle for the referenced object. |
| `Index` | `Int` | read-only | Returns the numeric index for the active object. |
| `Left` | `Int` | read/write | Specifies the distance (in twips) between the internal left edge of an object and the left edge of its container. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `SelectSet` | [SelectSet*](../SolidEdgeFramework/SelectSet.md) | read-only | Returns the current selection set for the referenced document. |
| `Top` | `Int` | read/write | Sets and returns the distance from the top edge of the physical screen to the top edge of the main application window. |
| `Type` | `String` | read-only | Specifies the type of the object being referenced. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Width` | `Int` | read/write | Returns the width of the referenced object. |
| `WindowNumber` | `Int` | read-only | Returns the window number of the referenced Window object. |
| `WindowState` | `Int` | read/write | Sets and returns the state of the referenced window. |
| `Icon` | `Long` | read-only | Returns the collapse icon handle (HICON) for the referenced Window object. |
| `DisplayBackgroundSheetTabs` | `Boolean` | read/write |  |
| `DisplayWorkingSheetTabs` | `Boolean` | read/write |  |
| `Display2DModelSheetTab` | `Boolean` | read/write |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `DeselectSheet(Sheet As Variant)` | `void` | Deselects a given sheet. |
| `Paste()` | `void` | Copies the data from the system clipboard to the referenced object. |
| `WindowToModel(WindowX As Int, WindowY As Int, [out] ModelX As Double*, [out] ModelY As Double*)` | `void` | Tranforms window coordinates to model coordinates. |
| `ModelToWindow(ModelX As Double, ModelY As Double, [out] WindowX As Int*, [out] WindowY As Int*)` | `void` | Tranforms model coordinates to window coordinates. |
| `GetOrigin([out] x As Double*, [out] y As Double*)` | `void` | Returns the origin for the referenced object. |
| `SetOrigin(x As Double, y As Double)` | `void` | Redefines the offset between the lower left corner of the window and the object's origin. |
| `Pan(x As Int, y As Int)` | `void` | Applies a specified offset to the window contents in window coordinates. |
| `SelectSheet(Sheet As Variant, [Replace As Variant])` | `void` | Selects a specified sheet. |
| `ZoomArea(x1 As Int, y1 As Int, x2 As Int, y2 As Int)` | `void` | Changes the viewing area to a range specified in window coordinates. |
| `Fit()` | `void` | Changes the scale of the referenced object to fit within a frame. |
| `Key([Recurse As Variant])` | `Variant` | Returns a key (a string) to find the object relative to its owning parents. |
| `Activate()` | `void` | Makes the referenced object the active one. |
| `ActivateNext()` | `void` | Makes the window after the referenced one the active window. |
| `ActivatePrevious()` | `void` | Makes the window before the referenced one the active window. |
| `Close([SaveChanges As Variant], [FileName As Variant], [RouteWorkbook As Variant])` | `void` | Closes the referenced object. |
| `PrintOut()` | `void` | Prints the contents of the referenced object. |
| `SaveAsImage(FileName As String, [Width As Variant], [Height As Variant], [Resolution As Variant], [ColorDepth As Variant], [ImageQuality As SeImageQualityType], [Invert As Boolean])` | `void` | Saves the current view as an image. |
| `Update()` | `void` | Refreshes the display of the sheet window. |
| `FitEx(FitOption As SheetFitConstants)` | `void` | Fits according to the specified option. |
| `ZoomAreaEx(x1 As Double, y1 As Double, x2 As Double, y2 As Double)` | `void` | Changes the viewing area to a range specified in sheet coordinates. |
| `BeginSheetViewDynamics()` | `void` | Sets up the view for fast display dynamics. |
| `EndSheetViewDynamics()` | `void` | Ends the fast display dynamics. |
