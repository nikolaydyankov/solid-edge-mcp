<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / PMIModelView

## PMIModelView

*dispinterface* · `{14FC1A6E-80BC-49FA-8B69-B2021B224327}`

A PMI Model View object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Sets and returns the name of referenced object. |
| `RenderMode` | [PMIRenderModeConstants](enums.md#pmirendermodeconstants) | read/write | Sets and returns the render mode of referenced object. |
| `SectionDisplayMode` | [PMISectionDisplayModeConstants](../SolidEdgeFramework/enums.md#pmisectiondisplaymodeconstants) | read/write | Sets and returns the section display mode of section view in referenced PMI model view object. |
| `ShowCuttingPlane` | `Long` | read/write | Sets and returns whether the cutting plane is shown for section view in referenced PMI model view object. |
| `DimensionItem(Index As Variant)` | [Dimension*](Dimension.md) | read-only | The item in PMI model view dimension collection. |
| `AnnotationItem(Index As Variant)` | `Object` | read-only | The item in PMI model view annotation collection. |
| `SectionItem(Index As Variant)` | [SectionView*](../SolidEdgeFramework/SectionView.md) | read-only | The item in PMI model view section collection. |
| `DimensionCount` | `Long` | read-only | Returns the number of dimension objects in the referenced PMI model view object. |
| `AnnotationCount` | `Long` | read-only | Returns the number of annotation objects in the referenced PMI model view object. |
| `SectionCount` | `Long` | read-only | Returns the number of section objects in the referenced PMI model view object. |
| `IncludeIn3dPdfPublish` | `Boolean` | read/write | Sets and returns whether or not to include the PMI model view object in 3D PDF Publish. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetShowHidePMISections(bShowPMISections As Long)` | `void` | Show or hide the PMI section views in referenced PMI model view object. |
| `SetShowHideDimensions(bShowDimensions As Long)` | `void` | Show or hide the dimensions in referenced PMI model view object. |
| `SetShowHideAnnotations(bShowAnnotations As Long)` | `void` | Show or hide the annotations in referenced PMI model view object. |
| `AddDimAnnotOrSectionToView(DimAnnotOrSection As IUnknown)` | `void` | Adds dimension or annotation or section view object to referenced PMI model view object. |
| `RemoveDimAnnotOrSectionFromView(DimAnnotOrSection As IUnknown)` | `void` | Removes dimension or annotation or section view object from referenced PMI model view object. |
| `Delete()` | `void` | Deletes the referenced PMI Model View object. |
| `Apply()` | `void` | Apply the referenced PMI Model View object. |
| `SetViewOrientationToCurrentView()` | `void` | Sets the view orientation for referenced PMI Model View object. |
| `AnnotationItemType(Index As Variant)` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | Specifies the type of annotation object being referenced. |
| `SetShowHideComponentsToCurrentView(ComponentUnknown As IUnknown, bShow As Long)` | `void` | Show or hide the components (like parts, reference planes, coordinate systems etc.) in referenced PMI model view object. |
| `Update()` | `void` | Updates the PMI model view object. |
