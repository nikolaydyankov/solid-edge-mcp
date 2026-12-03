<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / DraftFilePreferences

## DraftFilePreferences

*dispinterface* · `{61BBF651-53F0-4D0A-AC29-545EECF6FA8D}`

Get and set file level preferences.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `DVShowHiddenEdgesInOrthographicViews` | `Boolean` | read/write |  |
| `DVShowHiddenEdgesInPictorialViews` | `Boolean` | read/write |  |
| `DVShowTangentEdgesInOrthographicViews` | `Boolean` | read/write |  |
| `DVShowTangentEdgesInPictorialViews` | `Boolean` | read/write |  |
| `DVShowHiddenOtherEdgesInOrthographicViews` | `Boolean` | read/write |  |
| `DVShowHiddenOtherEdgesInPictorialViews` | `Boolean` | read/write |  |
| `DVShowHiddenEdgesInSectionViews` | `Boolean` | read/write |  |
| `DVShowHiddenTangentEdges` | `Boolean` | read/write |  |
| `DVShowHiddenOtherTangentEdges` | `Boolean` | read/write |  |
| `DVShowThreadsInSectionOnlyViews` | `Boolean` | read/write |  |
| `DVHatchRibsInSectionViews` | `Boolean` | read/write |  |
| `DVShowCenterlines` | `Boolean` | read/write |  |
| `DVShowFlowlines` | `Boolean` | read/write |  |
| `DVShowDetailViewBorders` | `Boolean` | read/write |  |
| `DVRetrieveDimensionsOnViewCreation` | `Boolean` | read/write |  |
| `DVShowTubeCenterlines` | `Boolean` | read/write |  |
| `DVShowFillStyleInSectionViews` | `Boolean` | read/write |  |
| `DVDeriveFillStyleFromPart` | `Boolean` | read/write |  |
| `DVCroppedEdgeProcessing` | `Boolean` | read/write |  |
| `DVConfigChangesMakeViewsOutOfDate` | `Boolean` | read/write |  |
| `DVDeriveReferenceFromAssembly` | `Boolean` | read/write |  |
| `DVShowEdgesOfCuttingPlaneVertices` | `Boolean` | read/write |  |
| `DVIncludePMIDimensions` | `Boolean` | read/write |  |
| `DVIncludePMIAnnotations` | `Boolean` | read/write |  |
| `DVShowBoundaryEdges` | `Boolean` | read/write |  |
| `DVDetailEnvelopeDisplayAsCircle` | `Boolean` | read/write |  |
| `DVShowDeformationFeatureProfiles` | `Boolean` | read/write |  |
| `DVShowDeformationFeatureOrigins` | `Boolean` | read/write |  |
| `DVDeriveBendDirectionFromView` | `Boolean` | read/write |  |
| `DVProjectionAngle` | [DrawingViewProjectionAngleConstants](enums.md#drawingviewprojectionangleconstants) | read/write |  |
| `DVThreadDisplayMode` | [DVThreadDisplayModeConstants](enums.md#dvthreaddisplaymodeconstants) | read/write |  |
| `ViewerDataIncludeWorkingSheets` | `Boolean` | read/write |  |
| `ViewerDataInclude2DModelSheet` | `Boolean` | read/write |  |
| `ViewerDataIncludeBackgroundSheets` | `Boolean` | read/write |  |
| `DVReferenceComponentsByConfigurations` | `Boolean` | read/write | Specifies whether show/hide settings are applied to reference components, e.g. ref planes, in drawing views using a configuration. |
| `DVShowFillStyleInSectionWeldBeads` | `Boolean` | read/write |  |
| `DVSolidFillSectionWeldBeads` | `Boolean` | read/write |  |
| `DVEnableAlternatingHatchSpacing` | `Boolean` | read/write |  |
| `DVEnableAlternatingHatchAngle` | `Boolean` | read/write |  |
| `DVShowHiddenEdgesInConnectorViews` | `Boolean` | read/write | Specifies whether hidden edges in nailboard connector drawing views are shown by default. |
| `DVEnableMultiCoreDrawingViewProcessing` | `Boolean` | read/write |  |
| `DVNailboardSetDisplayWhiteWiresAs` | `Int` | read/write | Specifies the color for displaying white wires in nailboard drawing views. |
| `DVStyleNameFromTable(Element As DrawingViewStyleMappingElementType)` | `String` | read/write | Gets/Sets the drawing view style name for a given element type in the drawing view style mapping table. |
| `NumberSheetGroupsSeparately` | `Boolean` | read/write | Specifies whether sheet numbering is relative to all working sheets or to each sheet group. |
| `GRIDDisplayGridMode` | [GridDisplayOptionsConstants](enums.md#griddisplayoptionsconstants) | read/write | Specifies whether grid is displayed as points or lines. |
| `GRIDSnapToGridMode` | [GridSnapOptionsConstants](enums.md#gridsnapoptionsconstants) | read/write | Specifies whether to snap to points or lines. |
| `GRIDAngle` | `Double` | read/write | Specifies the grid angle. |
| `GRIDMajorLine` | `Double` | read/write | Specifies the grid major line spacing. |
| `GRIDMinorSpaces` | `Int` | read/write | Specifies the number of minor spaces per major grid space. |
| `DVEdgeStyleName(Element As DrawingViewEdgeStyleMappingEdgeType)` | `String` | read/write | Gets or sets the drawing view edge styles for the specified edge type. |
| `CenterOfMassBlockName` | `String` | read/write | Gets or sets the block used for center of mass. Use empty string to clear this property. |
| `CoordinateSystemBlockName` | `String` | read/write | Gets or sets the block used for coordinate system. Use empty string to clear this property. |
| `BendUpString` | `String` | read/write | Gets or sets the string used for bend up. |
| `BendDownString` | `String` | read/write | Gets or sets the string used for bend down. |
| `MaintainAssociativityForRetrievedDimensions` | `Boolean` | read/write | Sets and returns the option for Maintain Associativity for retrieved dimensions and annotations. |
| `ShowEmptyCalloutsAndTextBoxesStatus` | `Boolean` | read/write |  |

