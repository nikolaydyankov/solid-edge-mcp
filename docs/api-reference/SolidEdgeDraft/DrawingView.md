<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / DrawingView

## DrawingView

*dispinterface* · `{61F55450-5269-11CE-9CFE-08003637FB01}`

A 2-D representation of a 3-D part or assembly model.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `ScaleFactor` | `Double` | read/write | Sets and returns the scale factor between the referenced object and its source document. |
| `DrawingViewType` | [DrawingViewTypeConstants](enums.md#drawingviewtypeconstants) | read-only | Returns the view type for the referenced DrawingView object. |
| `CropLeft` | `Double` | read/write | Sets and returns the distance from the origin of the referenced object to the left side of the frame or view. |
| `CropRight` | `Double` | read/write | Sets and returns the distance from the origin of the referenced object to the right side of the frame or view. |
| `CropTop` | `Double` | read/write | Sets and returns the distance from the origin of the referenced object to the top of the frame or view. |
| `CropBottom` | `Double` | read/write | Sets and returns the distance from the origin of the referenced object to the bottom of the frame or view. |
| `Crop` | `Boolean` | read/write | Specifies whether or not the contents of the referenced object are to be cropped. |
| `Caption` *(hidden)* | `String` | read/write | Sets and returns the caption of the referenced object. |
| `Suffix` *(hidden)* | `String` | read-only | Sets and returns the suffix text that is to be added to the caption. |
| `Description` | `String` | read/write | Returns the description of the refererenced object. |
| `DisplayCaption` | `Boolean` | read/write | Specifies whether or not the referenced drawing view's primary and secondary captions are displayed. Returns True if primary caption or secondary caption is shown. |
| `DisplaySuffix` | `Boolean` | read/write | Specifies whether or not the suffix is added to the display of the caption. |
| `DisplayScale` | `Boolean` | read/write | Specifies whether or not the scale is displayed. |
| `DisplayAnnotation` | `Boolean` | read/write | Specifies whether or not the annotation geometry is to be displayed.  The annotation is typically either the DetailEnvelope object or the ViewPlane object. |
| `Annotation` | `Object` | read-only | Returns the DetailEnvelope object, the ViewPlane object, or the CuttingPlane object for the referenced DrawingView, if one exists. |
| `Sheet` | `Object` | read/write | Sets and returns the drawing view sheet.  All drawing view geometry objects (e.g. DVxxx objects) are contained by the drawing view sheet. |
| `DisplayWindow` | `Boolean` | read/write | Specifies whether or not the edit window is displayed. |
| `ModelLink` | `Object` | read-only | Returns the ModelLink object for the referenced object. |
| `IsUpToDate` | `Boolean` | read-only | Specifies whether or not the drawing view is up to date with respect to the 3d model it references. |
| `TextFont` | `String` | read/write | Sets and returns the text font of the caption of the referenced object. |
| `TextFontStyle` | [DimTextFontStyleConstants](../SolidEdgeFrameworkSupport/enums.md#dimtextfontstyleconstants) | read/write | Sets and returns the text font style of the caption of the referenced object. |
| `TextHeight` | `Double` | read/write | Sets and returns the text height of the caption of the referenced object. |
| `TextRatio` | `Double` | read/write | Sets and returns the text ratio of the caption of the referenced object. |
| `TextColor` | `Long` | read/write | Sets and returns the color of the text for the caption of the referenced object. |
| `StyleName` | `String` | read/write | Sets and returns the name of the style that is applied to the referenced object. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name([Recurse As Variant])` | `String` | read-only | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `ZOrder` | `Long` | read-only | Specifies the front-to-back order in which an object is displayed relative to other objects. |
| `Key([Recurse As Variant])` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `CoordinateSystems2d` | [CoordinateSystems2d*](CoordinateSystems2d.md) | read-only | Returns the CoordinateSystems2d object for the referenced DrawingView object. |
| `ModelMembers` | [ModelMembers*](ModelMembers.md) | read-only | Returns the ModelMember collection of the Drawing View. |
| `GraphicMembers` | [GraphicMembers*](GraphicMembers.md) | read-only | Returns the GraphicMember collection of the Drawing View. |
| `ShowEdgesHiddenByOtherParts` | `Boolean` | read/write | Specifies whether edges hidden by other parts are to be displayed. |
| `ProcessPartIntersections` | `Boolean` | read/write | Specifies whether part intersections are to be processed. |
| `DVLines2d` | [DVLines2d*](DVLines2d.md) | read-only | Returns the DVLine2d collection of the Drawing View. |
| `DVArcs2d` | [DVArcs2d*](DVArcs2d.md) | read-only | Returns the DVArc2d collection of the Drawing View. |
| `DVBSplineCurves2d` | [DVBSplineCurves2d*](DVBSplineCurves2d.md) | read-only | Returns the DVBSplineCurve2d collection of the Drawing View. |
| `DVCircles2d` | [DVCircles2d*](DVCircles2d.md) | read-only | Returns the DVCircle2d collection of the Drawing View. |
| `DVEllipses2d` | [DVEllipses2d*](DVEllipses2d.md) | read-only | Returns the DVEllipse2d collection of the Drawing View. |
| `DVLineStrings2d` | [DVLineStrings2d*](DVLineStrings2d.md) | read-only | Returns the DVLineString2d collection of the Drawing View. |
| `DVEllipticalArcs2d` | [DVEllipticalArcs2d*](DVEllipticalArcs2d.md) | read-only | Returns the DVEllipticalArc2d collection of the Drawing View. |
| `DVPoints2d` | [DVPoints2d*](DVPoints2d.md) | read-only | Returns the DVPoint2d collection of the Drawing View. |
| `Configuration` | `String` | read/write | Specifies the configuration for an assembly Drawing View. |
| `ViewType` | `Long` | read-only | Returns an integer to indicate the model options on the DV: 0 = Design body, 1 = Simplified body, 2 = Flat sheet metal or Simplified by config. |
| `MatchConfiguration` | `Boolean` | read/write | Specifies whether show/hide settings in the drawing view match the configuration. |
| `ScaleDimensionsAndAnnotations` | `Boolean` | read/write | Enables display of dimensions and annotations at drawing view scale. |
| `GetReferenceToGraphicMember2(GraphicMember As Object)` | [Reference*](../SolidEdgeFramework/Reference.md) | read-only | Generates a Reference object to user-drawn 2D graphics and creates a dimension to them by passing the Reference to the method that creates the dimension.  Use this method with Microsoft Visual Basic.NET. |
| `Shading` | `Boolean` | read/write | Specifies whether view shading is enabled for the referenced drawing view. |
| `ShadingQuality` | [DrawingViewShadingQualityConstants](enums.md#drawingviewshadingqualityconstants) | read/write | Specifies the shading quality for the referenced drawing view. |
| `ShadingAllowAssemblyOverrides` | `Boolean` | read/write | Specifies whether assembly override colors are shown in the referenced drawing view. |
| `ShadingAllowPartFaceColors` | `Boolean` | read/write | Specifies whether part face colors are shown in the referenced drawing view. |
| `ShadingShowVisibleEdges` | `Boolean` | read/write | Specifies whether visible edges are shown in the referenced drawing view. |
| `ShadingGrayscale` | `Boolean` | read/write | Specifies whether grayscale is shown in the referenced drawing view. |
| `ShadingFlat` | `Boolean` | read/write | Specifies whether flat colors are used in the referenced drawing view. |
| `ShadingTextures` | `Boolean` | read/write | Specifies whether textures are shown in the referenced drawing view. |
| `ShadingReflections` | `Boolean` | read/write | Specifies whether reflections colors are shown in the referenced drawing view. |
| `IsSnapShot` | `Boolean` | read/write | Specifies whether the referenced view is a Draft Quality view. |
| `SnapShotQuality` | [DrawingViewSnapShotQualityConstants](enums.md#drawingviewsnapshotqualityconstants) | read/write | Specifies the snapshot quality. |
| `VHL_ToleranceOverrideQuality` | [DrawingViewVHL_ToleranceOverrideQualityConstants](enums.md#drawingviewvhl_toleranceoverridequalityconstants) | read/write | Sets and returns the VHL tolerance override value for the referenced drawing view. |
| `IsBroken` | `Boolean` | read-only | Specifies whether the referenced view is a broken view. |
| `Snapshot` | `Boolean` | read/write | Gets whether or not a view is a Draft Quality view.  If set to FALSE, then the Draft Quality view will be converted to a High Quality View. |
| `TangencyTolerance` | `Double` | read/write | Gets or sets the tangency tolerance, in degrees.  0.0 means use the default; otherwise the tolerance in degrees is > 0.0 but <= 5.0 |
| `ThreadAxisTolerance` | `Double` | read/write | Gets or sets the thread axis tolerance, in degrees.  0.0 means use the default; otherwise the tolerance in degrees is > 0.0 but <= 5.0 |
| `BsplineSimplification` | [DrawingViewBsplineSimplificationConstants](enums.md#drawingviewbsplinesimplificationconstants) | read/write | Gets or sets the level of simplification to use when representing 3D bspline edges in drawing views. |
| `IntersectionProcessing` | [DrawingViewIntersectionProcessingConstants](enums.md#drawingviewintersectionprocessingconstants) | read/write | Gets or sets the level of interference edge processing computed for the drawing view. |
| `Defaults_ShowSectionHatch` | `Boolean` | read/write | Specifies whether to display cross hatching by default for a new part added to an assembly for the next drawing view update. |
| `Defaults_DeriveSectionHatchStyleNameFromPart` | `Boolean` | read/write | Specifies whether to derive the cross hatching style name from the part model for a new part added to an assembly for the next drawing view update. |
| `Defaults_SectionHatchStyleName` | `String` | read/write | Specifies the default cross hatching style name for a new part added to an assembly for the next drawing view update. |
| `Defaults_VisibleEdgeStyleName` | `String` | read/write | Specifies the default visible edge style name for a new part added to an assembly for the next drawing view update. |
| `Defaults_ShowHiddenEdges` | `Boolean` | read/write | Specifies whether to display hidden edges by default for a new part added to an assembly for the next drawing view update. |
| `Defaults_HiddenEdgeStyleName` | `String` | read/write | Specifies the default hidden edge style name for a new part added to an assembly for the next drawing view update. |
| `Defaults_ShowEdgesHiddenByOtherParts` | `Boolean` | read/write | Specifies whether to display edges hidden by other parts by default for a new part added to an assembly for the next drawing view update. |
| `Defaults_ShowTangentEdges` | `Boolean` | read/write | Specifies whether to display tangent edges by default for a new part added to an assembly for the next drawing view update. |
| `Defaults_TangentEdgeStyleName` | `String` | read/write | Specifies the default tangent edge style name for a new part added to an assembly for the next drawing view update. |
| `Defaults_ShowTubeCenterlines` | `Boolean` | read/write | Specifies whether to display tube centerlines by default for a new part added to an assembly for the next drawing view update. |
| `Defaults_TubeCenterlineStyleName` | `String` | read/write | Specifies the default tube centerline style name for a new part added to an assembly for the next drawing view update. |
| `Defaults_ShowEdgesHiddenTangentEdgesSelfHidden` | `Boolean` | read/write | Specifies whether tangent edges that are hidden should be displayed by default for a new part added to an assembly for the next drawing view update. This setting can be set to TRUE only if ShowHiddenEdges is set to TRUE. |
| `Defaults_ShowEdgesHiddenTangentEdgesHiddenByOtherParts` | `Boolean` | read/write | Specifies whether tangent edges that are hidden by other parts should be displayed by default for a new part added to an assembly for the next drawing view update. This setting can be set to TRUE only if ShowEdgesHiddenByOtherParts is set to TRUE. |
| `CroppedVHL` | `Boolean` | read/write | Specifies whether to generate only edges inside or overlapping the cropping boundary of the drawing view. |
| `PMIModelView` | `String` | read/write | Gets or sets the model view associated with this drawing view. |
| `IncludePMIDimensions` | `Boolean` | read/write | Specifies whether or not PMI dimensions are included when a PMI model view is specified |
| `CroppedBoundaryStyle` | `String` | read/write | Specifies the default style name for the drawing view's cropped boundary. The cropped boundary shows only the portion of the border that is over visible geometry. |
| `DisplayCroppedBoundary` | `Boolean` | read/write | Specifies whether to display the drawing view's cropped boundary. The cropped boundary shows only the portion of the border that is over visible geometry. Set to TRUE to show cropped boundary. Set to FALSE to hide cropped boundary. |
| `DisplayBorder` | `Boolean` | read/write | Specifies whether to display the drawing view's border. Set to TRUE to show the border. Set to FALSE to hide the border. |
| `IncludePMIAnnotations` | `Boolean` | read/write | Specifies whether or not PMI Annotations are included when a PMI model view is specified |
| `EdgesUseModelColor` | `Boolean` | read/write | Specifies whether or not edge and hatch style use model colors |
| `EdgesUsePartBaseColor` | `Boolean` | read/write | Specifies whether or not edge and hatch style use part base colors.  'EdgesUseModelColor' must be true before this option is honored. |
| `EdgesUseAssemblyOverrideColor` | `Boolean` | read/write | Specifies whether or not edge and hatch style use assembly override colors.  'EdgesUseModelColor' must be true before this option is honored. |
| `SectionHatchUseModelColor` | `Boolean` | read/write | Specifies whether or not hatch styles use model colors.  'EdgesUseModelColor' must be true before this option is honored. |
| `IsPerspective` | `Boolean` | read-only | Specifies whether the referenced view is a perspective view. |
| `IsBrokenOutSectionTarget` | `Boolean` | read-only | Returns true if the view is the target view of a broken out section |
| `IsCut` | `Boolean` | read-only | Returns true if the view is a section or revolved section view, target view of a broken out section, or has a model section applied |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `LockView` | `Boolean` | read/write | Specifies whether to Lock/Unlock the drawing view.Set to TRUE for Lock.Set to FALSE to Unlock the Drawing View. |
| `HatchRibsInSectionViews` | `Boolean` | read/write | Specifies whether sectioned ribs should be hatched. |
| `DisplayBreakLinesInBrokenState` | `Boolean` | read/write | Specifies whether or not break lines are displayed when the drawing view is in the broken state. |
| `CaptionDefinitionTextPrimary` | `String` | read/write | Sets and returns the definition text for the primary caption. Definition text can contain codes for Property Text and Symbols. |
| `CaptionDisplayedTextPrimary` | `String` | read-only | Returns the text for the primary caption as displayed after processing Property Text and Symbols. |
| `DisplayCaptionPrimary` | `Boolean` | read/write | Specifies whether or not the referenced drawing view's primary caption is displayed. |
| `CaptionDefinitionTextSecondary` | `String` | read/write | Sets and returns the definition text for the secondary caption. Definition text can contain codes for Property Text and Symbols. |
| `CaptionDisplayedTextSecondary` | `String` | read-only | Returns the text for the secondary caption as displayed after processing Property Text and Symbols. |
| `DisplayCaptionSecondary` | `Boolean` | read/write | Specifies whether or not the referenced drawing view's secondary caption is displayed. |
| `SuffixDefinitionText` | `String` | read/write | Sets and returns the definition text for the Suffix. |
| `ScaleDefinitionText` | `String` | read/write | Sets and returns the definition text for the Scale. |
| `SourceDrawingView` | [DrawingView*](DrawingView.md) | read-only | Returns the DrawingView object from which the detail drawing view is derived. |
| `Zone` | `String` | read/write | Sets and returns the assembly zone associated with the view. |
| `SimplifiedAssemblyOption` | [DrawingViewSimplifiedAssemblyOptionConstants](enums.md#drawingviewsimplifiedassemblyoptionconstants) | read/write | Sets and returns the simplified assembly option associated with the view. |
| `SimplifiedPartOption` | [DrawingViewSimplifiedPartOptionConstants](enums.md#drawingviewsimplifiedpartoptionconstants) | read/write | Sets and returns the simplified part option associated with the view. |
| `AnnotationSheetNumberDefinitionText` | `String` | read/write | Sets and returns the definition text for the AnnotationSheetNumber (%LN) property. |
| `DisplayAnnotationSheetNumber` | `Boolean` | read/write | Specifies whether or not the referenced drawing view's AnnotationSheetNumber (%LN) property is displayed in the caption. |
| `RotationAngleDefinitionText` | `String` | read/write | Sets and returns the definition text for the RotationAngle (%VR) property. |
| `DisplayRotationAngle` | `Boolean` | read/write | Specifies whether or not the referenced drawing view's RotationAngle (%VR) property is displayed in the caption. |
| `PrimaryCaptionFont` | `String` | read/write | Sets and returns the name of the font. |
| `PrimaryCaptionFontStyle` | [DimTextFontStyleConstants](../SolidEdgeFrameworkSupport/enums.md#dimtextfontstyleconstants) | read/write | Sets and returns the style of the font for the text of the referenced object. |
| `PrimaryCaptionColor` | `Long` | read/write | Sets and returns the color of the text for the caption of the referenced object. |
| `PrimaryCaptionTextSize` | `Double` | read/write | Sets and returns the text height of the caption of the referenced object. |
| `PrimaryCaptionTextAlignment` | [DrawingViewCaptionTextAlignment](../SolidEdgeFrameworkSupport/enums.md#drawingviewcaptiontextalignment) | read/write | Sets and returns the horizontal and vertical justification of the text for the referenced TextBox object. |
| `SecondaryCaptionFont` | `String` | read/write | Sets and returns the name of the font. |
| `SecondaryCaptionFontStyle` | [DimTextFontStyleConstants](../SolidEdgeFrameworkSupport/enums.md#dimtextfontstyleconstants) | read/write | Sets and returns the style of the font for the text of the referenced object. |
| `SecondaryCaptionColor` | `Long` | read/write | Sets and returns the color of the text for the caption of the referenced object. |
| `SecondaryCaptionTextSize` | `Double` | read/write | Sets and returns the text height of the caption of the referenced object. |
| `SecondaryCaptionTextAlignment` | [DrawingViewCaptionTextAlignment](../SolidEdgeFrameworkSupport/enums.md#drawingviewcaptiontextalignment) | read/write | Sets and returns the horizontal and vertical justification of the text for the referenced TextBox object. |
| `ShowPrimarySecondayCaptionSeparator` | `Boolean` | read/write | Sets and returns the display status of the separator line between the primary and secondary captions. |
| `CaptionLocation` | [DimViewCaptionLocationConstants](../SolidEdgeFrameworkSupport/enums.md#dimviewcaptionlocationconstants) | read/write | Sets and returns the caption location of the drawing view. |
| `ReferenceComponentsByConfigurations` | `Boolean` | read/write | Specifies whether show/hide settings are applied to reference components, e.g. ref planes, when using a configuration on this drawing view. |
| `Defaults_SolidFillSectionWeldBeads` | `Boolean` | read/write | Specifies whether to display solid fill style by default for a new sectioned weld bead added to an assembly for the next drawing view update. |
| `Defaults_EnableAlternatingHatchSpacing` | `Boolean` | read/write | Specifies whether to show alternating hatch spacing display by default for a new part added to an assembly for the next drawing view update. |
| `Defaults_EnableAlternatingHatchAngle` | `Boolean` | read/write | Specifies whether to show alternating hatch angle display by default for a new part added to an assembly for the next drawing view update. |
| `PrimaryMember` | `String` | read/write | Specifies the name of the primary member of the alternate position assembly drawing view. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `SectionOnly` | `Boolean` | read/write | Specifies whether or not the view should be a section only view. |
| `CuttingPlanes` | [CuttingPlanes*](CuttingPlanes.md) | read-only | Returns the collection of cutting plane lines defined on this view. |
| `BrokenOutSectionProfiles` | [BrokenOutSectionProfiles*](BrokenOutSectionProfiles.md) | read-only | Returns the collection of broken out section profiles defined on this view. |
| `DetailEnvelopes` | [DetailEnvelopes*](DetailEnvelopes.md) | read-only | Returns the collection of detail envelopes defined on this view. |
| `CroppingBoundaryProfile` | [DraftProfile*](DraftProfile.md) | read-only | Returns the profile associated with the parent object. |
| `HighlightDrawingViewMembers` | [HighlightDrawingViewMembers*](HighlightDrawingViewMembers.md) | read-only | Returns the HighlightDrawingViewMembers which can be used to highlight members. |
| `LastUpdateSEVersion` | `String` | read-only | Returns the Solid Edge version of the last update. |
| `LastUpdateDate` | `Variant` | read-only | Returns the date the last update was performed. |
| `LastUpdateUsername` | `String` | read-only | Returns the username of the user who performed the last update. |
| `LastUpdateTimeToUpdate` | `Double` | read-only | Returns the elapsed time of the last update. |
| `Defaults_CoordinateSystemEdgeStyleName` | `String` | read/write | Gets or sets the default Center of Mass and Coordinate System edge style name for a new part added to an assembly for the next drawing view update. |
| `IsReferencePartTransparent` | `Boolean` | read/write | Reference Parts Transparent. |
| `RetrieveDimOnUpdate` | `Boolean` | read/write |  |
| `BreakLinePairs` | [BreakLinePairs*](BreakLinePairs.md) | read-only | Returns the collection of break line pairs defined on this view. |
| `DepthPlaneOffset` | `Double` | read/write | Gets or sets the offset from the model origin of the plane that defines the display depth of a drawing view. |
| `SectionFullModel` | `Boolean` | read/write | Gets or sets whether a section of section view should ignore the previous sections |
| `RevolvedSection` | `Boolean` | read/write | Gets or sets Revolved Section property of section view |
| `ShowNewComponentsAddedtoAssembly` | `Boolean` | read/write | Gets or sets whether show new components added to assembly drawing view. |
| `ShadingDecals` | `Boolean` | read/write | Specifies whether decals are shown in the referenced drawing view. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetOrigin([out] x As Double*, [out] y As Double*)` | `void` | Returns the origin for the referenced object. |
| `SetOrigin(x As Double, y As Double)` | `void` | Redefines the offset between the lower left corner of the window and the object's origin. |
| `SheetToView(xSheet As Double, ySheet As Double, [out] xView As Double*, [out] yView As Double*)` | `void` | Converts a specified position from Sheet coordinates to Drawing View coordinates. |
| `ViewToSheet(xView As Double, yView As Double, [out] xSheet As Double*, [out] ySheet As Double*)` | `void` | Converts a specified position from View coordinates to Sheet coordinates. |
| `Drop()` | `Object` | Converts the current DrawingView to an igUserView type containing simple geometry and disassociates the drawing view from the source 3d Model. |
| `Update()` | `void` | Updates an out-of-date drawing view. |
| `Copy()` | `void` | Places a copy of the referenced object on the clipboard. |
| `Cut()` | `void` | Moves the referenced object to the system clipboard. |
| `Delete()` | `void` | Deletes the referenced object. |
| `BringToFront()` | `void` | Changes the display order of the referenced object by moving it in front of all other overlapping objects. |
| `BringForward()` | `void` | Changes the display order of the referenced object by moving it in front of the first object that obscures it. |
| `SendToBack()` | `void` | Changes the display order of visible objects by moving the referenced object behind all overlapping objects. |
| `SendBackward()` | `void` | Changes the display order of visible objects by moving the referenced object so that it is in back of the first object behind it. |
| `Select()` | `void` | Selects the referenced object in the active window. |
| `Range([out] min_x As Double*, [out] min_y As Double*, [out] max_x As Double*, [out] max_y As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `GetActiveCoordinateSystem([[out] CoordinateSystem2d As Variant*], [[out] AlignmentAxis As Variant*])` | `void` | Returns the active coordinate system for the referenced DrawingView object. |
| `SetActiveCoordinateSystem([CoordinateSystem2d As Variant], [AlignmentAxis As Variant])` | `void` | Defines an active coordinate system for the referenced DrawingView object. |
| `CheckConfiguration([out] UpToDate As Boolean*)` | `void` | Check to see if the Drawing View is up to date with the current configuration. |
| `GetReferenceToGraphicMember(GraphicMember As Object, [out] Reference As Reference**)` | `void` | Generates a Reference object to user-drawn 2D graphics and creates a dimension to them by passing the Reference to the method that creates the dimension.  Use this method with Microsoft Visual Basic version 6. |
| `GetRotationAngle([out] dRotAngle As Double*)` | `void` | Returns the rotation angle for the specified object. |
| `SetRotationAngle(dRotAngle As Double)` | `void` | Sets the rotation angle for the specified object. |
| `GetListOfHiddenLayers([out] NumLayers As Long*, [in,out] HiddenLayers As SAFEARRAY(String)*)` | `void` | Gets a list of hidden layers for the specified object. |
| `HideLayer(LayerName As String)` | `void` | Hides the specified layer. |
| `ShowLayer(LayerName As String)` | `void` | Shows the specified layer. |
| `IsLayerHidden(LayerName As String)` | `Boolean` | Returns True if the specified layer is hidden. |
| `RetrieveDimensions([IsRetrieve As Boolean = True], [DimensionStyleName As String], [TypeLinear As Boolean = True], [TypeRadial As Boolean = True], [TypeAngular As Boolean = True], [TypeAnnotation As Boolean = True], [TypeCenterMark As Boolean = True], [GetDuplicatedRadial As Boolean = False], [GetDimensionToHiddenLines As Boolean = False], [ProjectCenterMark As Boolean = False], [ConnectCenters As Boolean = False], [GetCenterMarkToCircle As Boolean = True], [GetCenterMarkToArc As Boolean = False])` | `void` | Retrieves dimensions for the referenced object. |
| `RetrieveCenterLinesCenterMarks([IsRetrieve As Boolean = True], [DimensionStyleName As String], [TypeCenterLine As Boolean = True], [TypeCenterMark As Boolean = True], [ProjectCenterMark As Boolean = False], [ConnectCenters As Boolean = False], [GetCenterLineToFullCylinder As Boolean = True], [GetCenterLineToPartialCylinder As Boolean = True], [GetCenterMarkToCircle As Boolean = True], [GetCenterMarkToArc As Boolean = True], [GetCenterMarkToEllipse As Boolean = True], [GetCenterMarkToPartialEllipse As Boolean = True], [EnableCenterMarkRangeCheck As Boolean = True], [EnableCenterLineRangeCheck As Boolean = True], [dCenterLineMinRadius As Double = 0.0], [dCenterLineMaxRadius As Double = 0.0], [dCenterMarkMinRadius As Double = 0.0], [dCenterMarkMaxRadius As Double = 0.0])` | `void` |  |
| `ModelToView(xModel As Double, yModel As Double, zModel As Double, [out] xView As Double*, [out] yView As Double*)` | `void` | Converts a specified position from Model coordinates to View coordinates. |
| `ViewOrientation([out] ViewVector_X As Double*, [out] ViewVector_Y As Double*, [out] ViewVector_Z As Double*, [out] LocalXVector_X As Double*, [out] LocalXVector_Y As Double*, [out] LocalXVector_Z As Double*, [out] Orientation As ViewOrientationConstants*)` | `void` | Returns orientation of the drawing view. |
| `ConvertToIndependentDetailView()` | `void` | Convert the current detail view to an independent detail view.  Only applies to detail views. |
| `SetPerspectiveOn(FocalLength As Double)` | `void` | Specifies the focal length for a perspective drawing view. |
| `SetPerspectiveOff()` | `void` | Turns off the perspective on a drawing view. |
| `SetPerspectiveFromNamedView(ViewName As String)` | `void` | Specifies the view to use for a perspective drawing view. The specified view must have perspective defined. |
| `SetViewOrientation(ViewVector_X As Double, ViewVector_Y As Double, ViewVector_Z As Double, LocalXVector_X As Double, LocalXVector_Y As Double, LocalXVector_Z As Double)` | `void` | Sets orientation of the drawing view. |
| `SetViewOrientationStandard(Orientation As ViewOrientationConstants)` | `void` | Sets the specified standard orientation of the drawing view. |
| `SetViewOrientationFromNamedView(NamedView As String, [UsePerspective As Boolean = True])` | `void` | Sets the view orientation from the specified named view. |
| `ForceUpdate()` | `void` | Updates the drawing view even if it is not out-of-date. |
| `GetCaptionPosition([out] x As Double*, [out] y As Double*)` | `void` | Returns the x and y co-ordinates of the drawing view's caption in sheet space. |
| `SetCaptionPosition(x As Double, y As Double)` | `void` | Sets the x and y co-ordinates of the drawing view's caption in sheet space. |
| `ExecuteQuery(QueryName As String)` | [ModelMembers*](ModelMembers.md) | Executes query and returns ModelMembers that match the query criteria. |
| `GetAlternateMembers([out] NumMembers As Long*, [in,out] Members As SAFEARRAY(String)*)` | `void` | Returns the number and names of alternate members displayed in the alternate position assembly drawing view. |
| `GetAlternatePositionMemberCandidates([out] NumMembers As Long*, [in,out] Members As SAFEARRAY(String)*)` | `void` | Returns the number and names of alternate position members available in the associated assembly model. |
| `AddAlternateMember(Member As String)` | `void` | Adds the specified alternate member. A drawing view update will be required to see the new member in the view. |
| `RemoveAlternateMember(Member As String)` | `void` | Removes the specified alternate member. A drawing view update will be required to completely remove the member from the view. |
| `AddConnectedDimensionsToSelectSet()` | `void` | Adds dimensions to select set which are connected to drawing view. |
| `AddConnectedAnnotationsToSelectSet()` | `void` | Adds annotations to select set which are connected to drawing view. |
| `ClearEdgeOverrides()` | `void` | Clears all user edge overrides on the drawing view. |
| `SetBrokenState()` | `void` | Sets the state of the break line pairs defined on this view to broken |
| `SetUnBrokenState()` | `void` | Sets the state of the break line pairs defined on this view to unbroken |
| `RemoveDepthPlane()` | `void` | Removes previously defined display depth plane. |
| `AddBreakAxisForBreakLines(pElement1 As IUnknown, KeyPointIndex1 As KeypointIndexConstants, pElement2 As IUnknown, KeyPointIndex2 As KeypointIndexConstants)` | `void` | Adds Break Axis for Break Lines |
| `SetCenterForDetailView(x As Double, y As Double)` | `void` | Sets the center point for detail view at given position |
| `GetCenterForDetailView([out] x As Double*, [out] y As Double*)` | `void` | Gets the center point for detail view |
| `RetrieveSlotCenterLinesCenterMarks([IsRetrieve As Boolean = True], [DimensionStyleName As String], [TypeCenterLine As Boolean = True], [TypeCenterMark As Boolean = True], [ProjectCenterMark As Boolean = False], [GetSlotCenterLines As Boolean = True], [GetStrikePointCenterMarks As Boolean = True], [GetEndPointCenterMarks As Boolean = True], [GetCenterofArcProjectionLines As Boolean = True], [EnableCenterMarkRangeCheck As Boolean = False], [EnableCenterLineRangeCheck As Boolean = False], [dCenterLineMinRadius As Double = 0.0], [dCenterLineMaxRadius As Double = 0.0], [dCenterMarkMinRadius As Double = 0.0], [dCenterMarkMaxRadius As Double = 0.0])` | `void` |  |
| `GetEdgeOrFaceID(pGraphicDVObj As Object, [out] pEntityId As Long*, [out] pIsEdge As Boolean*)` | `void` | Gets respective individual Edge or Face parasolid ID from graphic DrawingView object |
| `SetBendCenterlineStyleAndDisplay([bendUpCenterlineStyle As StyleConstants], [bendDownCenterlineStyle As StyleConstants])` | `void` | Sets the Bend up and Bend down centerline style on DrawingView object and display it on user interface |
| `GetModelSections([out] psaModelSections As SAFEARRAY(String)*)` | `void` | Gets Model Sections to be applied to drawing views |
| `SetModelSectionsToApply(psaModelSections As SAFEARRAY(String)*)` | `void` | Sets Model Sections to be applied to drawing views |
| `UnsetAppliedModelSections(psaModelSections As SAFEARRAY(String)*)` | `void` | Unsets applied Model sections from drawing views |
