<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / SectionView

## SectionView

*dispinterface* · `{BAD9AA0F-6C17-4B46-8EBA-96F9E7D8AEB2}`

Automation object for a section view in a Part or Assembly document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Caption` | `String` | read/write | Caption of the SectionView. |
| `Name` | `String` | read/write | Sets and returns name of the section view. |
| `Style` | `String` | read/write | Sets and returns dimension style for annotation related to the section and cutting plane. |
| `CuttingPlaneColor` | `Long` | read/write | Sets and returns the face color of the cutting plane. |
| `CuttingPlaneEdgeColor` | `Long` | read/write | Sets and returns the edge color of the cutting plane. |
| `Opacity` | `Double` | read/write | Sets and returns the opacity of the cutting plane. |
| `ThroughAllExtent` | `Double` | read/write | Sets and returns the display length of the cutting plane, not of the cut. |
| `CutHardware` | `Long` | read/write | Determines whether hardware parts, such as bolts, nuts, and washers, are to be cut or not. |
| `SectionDisplayMode` | [PMISectionDisplayModeConstants](enums.md#pmisectiondisplaymodeconstants) | read/write | Sets and returns the section display mode of section view. |
| `ShowCuttingPlane` | `Long` | read/write | Used to show or hide the cutting plane of section view. |
| `PlaneExtentType` | [SectionViewPlaneExtentTypeConstant](enums.md#sectionviewplaneextenttypeconstant) | read/write | Allows user to get/set the Section view by plane's extent type. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `IsCutByPlane` | `Long` | read-only | Gets if cut is created by section by plane command. |
| `IsShown` | `Boolean` | read-only | Gets if cut is shown or hidden. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Show(bShowSectionView As Boolean)` | `void` | Used to show or hide a SectionView. |
| `Delete()` | `void` | Used to delete a section view. |
| `AddToModelView(ModelView As IUnknown)` | `void` | Adds referenced section view to given PMI model view object. |
| `RemoveFromModelView(ModelView As IUnknown)` | `void` | Removes referenced section view from given PMI model view object. |
| `EditByPlane(nNumPlanes As Long, pPlanes As SAFEARRAY(Object)*, PlaneCutDirections As SAFEARRAY(Long)*, eExtentType As SectionViewPlaneExtentTypeConstant, bCutHardwareParts As Long)` | `void` | Allows editing a section view by plane object.  Upto 3 planes can be input; each plane's cut direction have to be FeaturePropertyConstants, igNormal or igReverseNormal. |
| `EditByPlaneEx(nNumPlanes As Long, pPlanes As SAFEARRAY(Object)*, PlaneCutDirections As SAFEARRAY(Long)*, SectionViewPlaneTypes As SAFEARRAY(SectionViewPlaneType)*, eExtentType As SectionViewPlaneExtentTypeConstant, bCutHardwareParts As Boolean)` | `void` | Allows editing a section view by plane object.  Specify a plane type of igDynamic or igAssociative.  Each dynamic plane's cut direction have to be FeaturePropertyConstants, igNormal or igReverseNormal. Specify igReverseNormal for associative planes. |
