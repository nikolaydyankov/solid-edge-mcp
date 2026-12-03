<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / DrawingViews

## DrawingViews

*dispinterface* · `{61F55454-5269-11CE-9CFE-08003637FB01}`

Represents a collecion of DrawingView objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [DrawingView*](DrawingView.md) | The items in a collection. |
| `Add(From As ModelLink*, Orientation As ViewOrientationConstants, Scale As Double, x As Double, y As Double)` *(hidden)* | [DrawingView*](DrawingView.md) | Adds an occurrence of the referenced object. |
| `AddWithConfiguration(From As ModelLink*, Orientation As ViewOrientationConstants, Scale As Double, x As Double, y As Double, ConfigFileName As String, ConfigurationName As String)` *(hidden)* | [DrawingView*](DrawingView.md) | Adds an assembly drawing view based ona configuration. |
| `AddByFold(From As DrawingView*, foldDir As FoldTypeConstants, x As Double, y As Double)` | [DrawingView*](DrawingView.md) | Creates a folded DrawingView object from an existing DrawingView object. |
| `AddByAuxiliaryFold(From As DrawingView*, x1 As Double, y1 As Double, x2 As Double, y2 As Double, x3 As Double, y3 As Double)` | [DrawingView*](DrawingView.md) | Creates an auxiliary DrawingView object and a ViewPlane object from an existing DrawingView object. |
| `AddByDetailEnvelope(From As DrawingView*, x1 As Double, y1 As Double, Radius As Double, Scale As Double, x2 As Double, y2 As Double)` | [DrawingView*](DrawingView.md) | Creates an detail DrawingView object and a DetailEnvelope object from an existing DrawingView object. |
| `AddDraftView(Scale As Double, x1 As Double, y1 As Double)` | [DrawingView*](DrawingView.md) | Adds a scalable draft view to contain only user graphics. |
| `AddByDraftView(From As DrawingView*, Scale As Double, x1 As Double, y1 As Double)` | [DrawingView*](DrawingView.md) | Adds a draft view that references the same user graphics as the input draft view. |
| `Align()` | `void` | Aligns selected principal and/or auxiliary DrawingView objects that are contained in a selection set. |
| `Unalign()` | `void` | Removes the alignment relationship between selected principal and/or auxiliary DrawingView objects that are contained in a selection set. |
| `AddAssemblyView(From As ModelLink*, Orientation As ViewOrientationConstants, Scale As Double, x As Double, y As Double, ViewType As AssemblyDrawingViewTypeConstants, [ConfigurationName As String], [Snapshot As Boolean], [SnapShotQuality As Long])` | [DrawingView*](DrawingView.md) | Adds an assembly drawing view based on the ViewType and an optional configuration name. |
| `AddPartView(From As ModelLink*, Orientation As ViewOrientationConstants, Scale As Double, x As Double, y As Double, ViewType As PartDrawingViewTypeConstants)` | [DrawingView*](DrawingView.md) | Adds a part drawing view based on the ViewType. |
| `AddSheetMetalView(From As ModelLink*, Orientation As ViewOrientationConstants, Scale As Double, x As Double, y As Double, ViewType As SheetMetalDrawingViewTypeConstants)` | [DrawingView*](DrawingView.md) | Adds a sheet metal drawing view based on the ViewType. |
| `AddWeldmentView(From As ModelLink*, Orientation As ViewOrientationConstants, Scale As Double, x As Double, y As Double, ViewType As WeldmentDrawingViewTypeConstants)` | [DrawingView*](DrawingView.md) | Adds a weldment drawing view based on the ViewType. |
| `AddDetailView(From As DrawingView*, x1 As Double, y1 As Double, Radius As Double, Scale As Double, x2 As Double, y2 As Double, Independent As Boolean)` | [DrawingView*](DrawingView.md) | Creates an detail DrawingView object and a DetailEnvelope object from an existing DrawingView object. |
| `Add2dModelView(Scale As Double, x1 As Double, y1 As Double)` | [DrawingView*](DrawingView.md) |  |
| `AddPMIModelView(From As ModelLink*, ModelViewName As String, Scale As Double, x As Double, y As Double, [IncludePMIDimensions As Boolean = True], [UseDraftQuality As Boolean = False], [DraftQuality As Long = 0])` | [DrawingView*](DrawingView.md) | Adds an drawing view based on the specified PMI model view. |
| `AddEmptyView(From As ModelLink*, [CreationDefaults As DrawingViewDefaultsConstants = 0])` | [DrawingView*](DrawingView.md) | Adds an new empty, out-of-date drawing view.  Specify parameters using view properties and then call Update. |
| `AddPartViewByConfiguration(From As ModelLink*, Orientation As ViewOrientationConstants, Scale As Double, x As Double, y As Double, ViewType As PartDrawingViewTypeConstants, ConfigurationName As String)` | [DrawingView*](DrawingView.md) | Adds a part drawing view based on the display configuration. |
| `AddSheetMetalViewByConfiguration(From As ModelLink*, Orientation As ViewOrientationConstants, Scale As Double, x As Double, y As Double, ViewType As SheetMetalDrawingViewTypeConstants, ConfigurationName As String)` | [DrawingView*](DrawingView.md) | Adds a sheet metal drawing view based on the display configuration. |
