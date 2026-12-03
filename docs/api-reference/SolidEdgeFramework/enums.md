# SolidEdgeFramework — enums

## AcceleratorTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seExecutable | 1 |  |
| seEmbeded | 2 |  |
| seServerInPlace | 3 |  |
| seContainerInPlace | 4 |  |
| seMainFrame | 5 |  |
| seServerInPlaceLink | 6 |  |
| seContainerInPlaceLink | 7 |  |

## AnimationEventConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Animation Event Constants

| Name | Value | Description |
|---|---|---|
| BeforeTimelineFrameUpdate | 1 | Before an animation timeline frame updates |
| AfterTimelineFrameUpdate | 2 | After an animation timeline frame updates |
| BeforeDragComponentFrameUpdate | 3 | Before a drag component frame updates |
| AfterDragComponentFrameUpdate | 4 | After a drag component frame updates |

## ApplicationActiveFrameSwitchingEvent

*enum* · `{00000000-0000-0000-0000-000000000000}`

Application switching active frame events constants.

| Name | Value | Description |
|---|---|---|
| ApplicationSwitchingToMainFrame | 1 |  |
| ApplicationSwitchingToFloatingFrame | 2 |  |

## ApplicationBeforeDocumentOpenEvent

*enum* · `{00000000-0000-0000-0000-000000000000}`

Fires document open events constants.

| Name | Value | Description |
|---|---|---|
| OpenFromUnknown | 1 |  |
| OpenFromMRU | 2 |  |
| OpenDropTagetApplication | 3 |  |
| OpenDropTargetDocumentView | 4 |  |
| OpenFromAutomation | 5 |  |
| OpenFromClipboardForCopyPasted | 6 |  |

## ApplicationDocumentLoadingEvent

*enum* · `{00000000-0000-0000-0000-000000000000}`

Application document loading events constants.

| Name | Value | Description |
|---|---|---|
| ApplicationWaitingForNextLevel | 1 |  |

## ApplicationGlobalConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Application global constants

| Name | Value | Description |
|---|---|---|
| seApplicationGlobalDisplayQuality | 0 |  |
| seApplicationGlobalDisplayArcQuality | 1 |  |
| seApplicationGlobalColorActive | 2 | The color for active elements |
| seApplicationGlobalColorBackground | 3 | The color for the background |
| seApplicationGlobalColorConstruction | 4 | The color for construction elements |
| seApplicationGlobalColorDisabled | 5 | The color for disabled items |
| seApplicationGlobalColorFailed | 6 | The color for failed items |
| seApplicationGlobalColorHandle | 7 | The color for handles |
| seApplicationGlobalColorHighlight | 8 | The color for highlighted elements |
| seApplicationGlobalColorProfile | 9 | The color for profiles, sketches and layouts |
| seApplicationGlobalColorSelected | 10 | The color for items in the select set |
| seApplicationGlobalColorSheet | 11 | The color for the sheet |
| seApplicationGlobalAutomaticSave | 12 |  |
| seApplicationGlobalAutomaticSaveTime | 13 |  |
| seApplicationGlobalDisplayStatistics | 14 | Enable display timing statistics in the status bar |
| seApplicationGlobalDisplaySectionCaps | 15 | Enable the display of section caps with dynamic sections |
| seApplicationGlobalSoftwareVHL | 16 | Enable software VHL/Disable hardware VHL |
| seApplicationGlobalDynamicTransition | 17 | Dynamic view transition smoothness |
| seApplicationGlobalApplicationDisplay | 18 | Application display mode for new windows |
| seApplicationGlobalDefaultSharpness | 19 | Default sharpness for new windows |
| seApplicationGlobalCheckInOnClose | 20 | Check In On Close |
| seApplicationGlobalLogFilesLocation | 21 | Set LogFilesLocation |
| seApplicationGlobalInsightCacheLocation | 22 | Set InsightCacheLocation |
| seApplicationGlobalInsightFolderMappingFileLocation | 23 | Set InsightFolderMappingFileLocation |
| seApplicationGlobalSearchScope | 24 | Set SearchScope |
| seApplicationGlobalOfflineMode | 25 | Set OfflineMode |
| seApplicationGlobalLookAheadVersion | 26 | LookAheadVersion |
| seApplicationGlobalUploadOnClose | 27 | Upload On Close |
| seApplicationGlobalOverlayColor | 28 | The color for visible edge overlay |
| seApplicationGlobalOverlayColorMode | 29 | The color mode for visible edge overlay [1=Absolute, 2=Relative] |
| seApplicationGlobalEnableThreadedDisplay | 30 | Enable multithreaded displays |
| seApplicationGlobalColorRefPlane | 31 |  |
| seApplicationGlobalOpacityRefPlane | 32 |  |
| seApplicationGlobalRevisionDelimiter | 33 | Sets Revision Delimiter |
| seApplicationGlobalCurvatureCombDensity | 34 |  |
| seApplicationGlobalCurvatureCombMagnitude | 35 |  |
| seApplicationGlobalApplyStatusToLinks | 36 | Apply Status To Links |
| seApplicationGlobalUpdateDraft | 37 | Update draft files also |
| seApplicationGlobalMakeRevisionsObsolete | 38 | Make Revisions Obsolete |
| seApplicationGlobalAvailableRootFolder | 39 | Available Root Folder |
| seApplicationGlobalObsoleteRootFolder | 40 | Obsolete Root Folder |
| seApplicationGlobalInWorkRootFolder | 41 | Obsolete Root Folder |
| seApplicationGlobalReleasedRootFolder | 42 | Released Root Folder |
| seApplicationGlobalInReviewRootFolder | 43 | In Review Root Folder |
| seApplicationGlobalBaselinedRootFolder | 44 | Baselined Root Folder |
| seApplicationGlobalEnableDynamicTolerance | 45 | Enable dynamic tolerancing of facet data |
| seApplicationGlobalSystemInfo | 46 | Retrieve system information [readonly] |
| seApplicationGlobalPrereleaseRootFolder | 47 | Prerelease Root Folder |
| seApplicationGlobalPackagedCollaborationRootFolder | 48 | Packaged Collaboration Root Folder |
| seApplicationGlobalECRRootFolder | 49 | ECR Root Folder |
| seApplicationGlobalECORootFolder | 50 | ECO Root Folder |
| seApplicationGlobalTemplateRootFolder | 51 |  |
| seApplicationGlobalUseDimensionStyleMapping | 52 |  |
| seApplicationGlobalAdminFileLocation | 53 | AdminFileLocation |
| seApplicationGlobalColorManagerUseToolsOptionsColorSettings | 54 |  |
| seApplicationGlobalColorManagerUseIndividualPartStyles | 55 |  |
| seApplicationGlobalColorManagerShowPartFaceColors | 56 |  |
| seApplicationGlobalColorManagerShowAssemblyStyleOverrides | 57 |  |
| seApplicationGlobalColorManagerCopyIndividualFaceColors | 58 |  |
| seApplicationGlobalTeamCenterMode | 59 |  |
| seApplicationGlobalSessionDraftOpenInactive | 60 | Draft inactive mode on open (boolean) |
| seApplicationGlobalHoleSizeFile | 61 |  |
| seApplicationGlobalPipeThreadfsFile | 62 |  |
| seApplicationGlobalCustomSettingFile | 63 |  |
| seApplicationGlobalHideAllComponents | 64 |  |
| seApplicationGlobalApplyActivationOverridesToParts | 65 |  |
| seApplicationGlobalActivateAllParts | 66 |  |
| seApplicationGlobalApplySimplifyOverridesToParts | 67 |  |
| seApplicationGlobalUseAllSimplifiedParts | 68 |  |
| seApplicationGlobalApplySimplifyOverridesToSubAssemblies | 69 |  |
| seApplicationGlobalUseAllSimplifiedSubAssemblies | 70 |  |
| seApplicationGlobalStatusBarZoom | 71 |  |
| seApplicationGlobalStatusBarZoomArea | 72 |  |
| seApplicationGlobalStatusBarFit | 73 |  |
| seApplicationGlobalStatusBarPan | 74 |  |
| seApplicationGlobalStatusBarRotateView | 75 |  |
| seApplicationGlobalStatusBarSpinAbout | 76 |  |
| seApplicationGlobalStatusBarLookAtFace | 77 |  |
| seApplicationGlobalStatusBarCommonViews | 78 |  |
| seApplicationGlobalStatusBarPreviousView | 79 |  |
| seApplicationGlobalStatusBarNamedViews | 80 |  |
| seApplicationGlobalStatusBarViewStyles | 81 |  |
| seApplicationGlobalStatusBarZoomSlider | 82 |  |
| seApplicationGlobalStatusBarZoomTool | 83 |  |
| seApplicationGlobalStatusBarCmdFinder | 84 |  |
| seApplicationGlobalUserType | 85 |  |
| seApplicationGlobalStatusBarSketchView | 86 |  |
| seApplicationGlobalTeamcenterFormula | 87 |  |
| seApplicationGlobalDocumentNameFormula | 88 |  |
| seApplicationGlobalOpenAsReadOnly3DFile | 89 |  |
| seApplicationGlobalOpenAsReadOnlyDftFile | 90 |  |
| seApplicationGlobalColorLiveSectionEdge | 91 |  |
| seApplicationGlobalColorLiveSectionCenterline | 92 |  |
| seApplicationGlobalColorLiveSectionRegion | 93 |  |
| seApplicationGlobalColorLiveSectionOpacity | 94 |  |
| seApplicationGlobalOpenAsReadOnly3DFile_IndirectFiles | 95 |  |
| seApplicationGlobalOpenAsReadOnlyDftFile_IndirectFiles | 96 |  |
| seApplicationGlobalANSIInchToleranceFile | 97 | ANSI Inch Tolerance File |
| seApplicationGlobalANSIMetricToleranceFile | 98 | ANSI Metric Tolerance File |
| seApplicationGlobalISOToleranceFile | 99 | ISO Tolerance File |
| seApplicationGlobalUseISOToleranceTable | 100 | Use ISO Tolerance Table when TRUE. Use ANSI Tolerance Table when FALSE. |
| seApplicationGlobalUseDetailEnvelopeStandard | 101 | Use to set the Detail Envelope Standard Constants. Valid values are defined by enum DetailEnvelopeStandardConstants. |
| seApplicationGlobalUseDetailEnvelopeDisplayAsCircle | 102 | Show Detail Envelope as Circle when TRUE. |
| seApplicationGlobalUseDrawingViewShowCroppingEdges | 103 | Show cropping edges when TRUE. |
| seApplicationGlobalShowUnitsInValueFields | 104 | Shows units of measure in value fields. |
| seApplicationGlobalCommandBarMode | 105 | Displays mode in command bar or quick bar. |
| seApplicationGlobalUseDrawingViewShowEdgesHiddenTangentEdgesSelfHidden | 106 | Show the hidden tangent edges when TRUE. |
| seApplicationGlobalUseDrawingViewShowEdgesHiddenTangentEdgesHiddenByOtherParts | 107 | Show tangent edges that are hidden by other parts when TRUE. |
| seApplicationGlobalZebraFormula | 108 |  |
| seApplicationGlobalZebraFolderMapping | 109 | Set ZebraFolderMapping |
| seApplicationGlobalAutoSharpenLevel | 110 | Automatic sharpen level |
| seApplicationGlobalUseDimensionStyleElementMapLinDim | 111 |  |
| seApplicationGlobalUseDimensionStyleElementMapRadialDim | 112 |  |
| seApplicationGlobalUseDimensionStyleElementMapRadialDiameterDim | 113 |  |
| seApplicationGlobalUseDimensionStyleElementMapCircularDiameterDim | 114 |  |
| seApplicationGlobalUseDimensionStyleElementMapSymmetricDiameterDim | 115 |  |
| seApplicationGlobalUseDimensionStyleElementMapCoordinateDim | 116 |  |
| seApplicationGlobalUseDimensionStyleElementMapAngularDim | 117 |  |
| seApplicationGlobalUseDimensionStyleElementMapAngularCoordinateDim | 118 |  |
| seApplicationGlobalUseDimensionStyleElementMapChamferDim | 119 |  |
| seApplicationGlobalUseDimensionStyleElementMapCenterline | 120 |  |
| seApplicationGlobalUseDimensionStyleElementMapCenterMark | 121 |  |
| seApplicationGlobalUseDimensionStyleElementMapBHC | 122 |  |
| seApplicationGlobalUseDimensionStyleElementMapBalloon | 123 |  |
| seApplicationGlobalUseDimensionStyleElementMapCallouts | 124 |  |
| seApplicationGlobalUseDimensionStyleElementMapLeaders | 125 |  |
| seApplicationGlobalUseDimensionStyleElementMapConnectors | 126 |  |
| seApplicationGlobalUseDimensionStyleElementMapSTSymbols | 127 |  |
| seApplicationGlobalUseDimensionStyleElementMapWeldSymbols | 128 |  |
| seApplicationGlobalUseDimensionStyleElementMapEdgeCondition | 129 |  |
| seApplicationGlobalUseDimensionStyleElementMapDatumFrames | 130 |  |
| seApplicationGlobalUseDimensionStyleElementMapDatumPoints | 131 |  |
| seApplicationGlobalUseDimensionStyleElementMapDatumTargets | 132 |  |
| seApplicationGlobalUseDimensionStyleElementMapFCF | 133 |  |
| seApplicationGlobalUseDimensionStyleElementMapBlockLabels | 134 |  |
| seApplicationGlobalSaveMultiCADDatasettoTC | 135 |  |
| seApplicationGlobalSheetTabDisplayInfo | 136 | Specifies what information is displayed in the sheet tab : 0 = sheet number; 1 = sheet name; 2 = sheet number and sheet name |
| seApplicationGlobalSheetTabDisplayInfoSeparator | 137 | Specifies the separator string used between the sheet number and sheet name when both are displayed in the sheet tabs. |
| seApplicationGlobalColorSheetTab1 | 138 | Specifies the first of two alternating colors for the sheet tabs. |
| seApplicationGlobalColorSheetTab2 | 139 | Specifies the second of two alternating colors for the sheet tabs. |
| seApplicationGlobalChangedPartActivation | 140 |  |
| seApplicationGlobalSectionCurvatureCombDensity | 141 |  |
| seApplicationGlobalSectionCurvatureCombMagnitude | 142 |  |
| seApplicationGlobalUseOnLineHelp | 143 |  |
| seApplicationGlobalOnLineHelpLocation | 144 |  |
| seApplicationGlobalStatusBarRecordVideo | 145 |  |
| seApplicationGlobalStatusBarUploadToYouTube | 146 |  |
| seApplicationGlobalGRID_Draft_ShowGrid | 147 | Specifies whether the grid is shown. |
| seApplicationGlobalGRID_Draft_SnapToGrid | 148 | Specifies whether to snap to the grid. |
| seApplicationGlobalGRID_Draft_ShowReadout | 149 | Specifies whether position readouts are shown. |
| seApplicationGlobalGRID_Draft_ShowAlignmentLines | 150 | Specifies whether alignment lines are shown |
| seApplicationGlobalGRID_Draft_ShowKeyIns | 151 | Specifies whether key-ins are shown. |
| seApplicationGlobalGRID_Draft_MajorLineColor | 152 | Specifies the major line color. |
| seApplicationGlobalGRID_Draft_MinorLineColor | 153 | Specifies the minor line color. |
| seApplicationGlobalGRID_Sync_ShowGrid | 154 | Specifies whether the grid is shown. |
| seApplicationGlobalGRID_Sync_SnapToGrid | 155 | Specifies whether to snap to the grid. |
| seApplicationGlobalGRID_Sync_ShowReadout | 156 | Specifies whether position readouts are shown. |
| seApplicationGlobalGRID_Sync_ShowAlignmentLines | 157 | Specifies whether alignment lines are shown |
| seApplicationGlobalGRID_Sync_ShowKeyIns | 158 | Specifies whether key-ins are shown. |
| seApplicationGlobalGRID_Sync_MajorLineColor | 159 | Specifies the major line color. |
| seApplicationGlobalGRID_Sync_MinorLineColor | 160 | Specifies the minor line color. |
| seApplicationGlobalGRID_Ordered_ShowGrid | 161 | Specifies whether the grid is shown. |
| seApplicationGlobalGRID_Ordered_SnapToGrid | 162 | Specifies whether to snap to the grid. |
| seApplicationGlobalGRID_Ordered_ShowReadout | 163 | Specifies whether position readouts are shown. |
| seApplicationGlobalGRID_Ordered_ShowAlignmentLines | 164 | Specifies whether alignment lines are shown |
| seApplicationGlobalGRID_Ordered_ShowKeyIns | 165 | Specifies whether key-ins are shown. |
| seApplicationGlobalGRID_Ordered_MajorLineColor | 166 | Specifies the major line color. |
| seApplicationGlobalGRID_Ordered_MinorLineColor | 167 | Specifies the minor line color. |
| seApplicationGlobalDraftSaveAsPDFSaveAllColorsBlack | 168 | Save all colors as black |
| seApplicationGlobalDraftSaveAsPDFIncludeGridDisplay | 169 | Include grid display in PDF |
| seApplicationGlobalDraftSaveAsPDFTransparentDVBackgrounds | 170 | Transparent drawing view backgrounds |
| seApplicationGlobalDraftSaveAsPDFPrintQualityDPI | 171 | Print quality DPI |
| seApplicationGlobalDraftSaveAsPDFSheetOptions | 172 | Sheet options |
| seApplicationGlobalDraftSaveAsPDFSheetsRange | 173 | Sheets range |
| seApplicationGlobalDraftSaveAsPDFUseIndividualSheetSizes | 174 | Use individual sheet sizes |
| seApplicationGlobalShowUnitsValueField | 175 | Show units in value field |
| seApplicationGlobalPromptMatmodelDoc | 176 | Prompt for material in new model document |
| seApplicationGlobalStoreGeomPart | 177 | Store geometry in part file |
| seApplicationGlobalRecentlyUsedFilesBool | 178 | Recently used files Bool |
| seApplicationGlobalReferencePlaneSize | 179 | Reference plane size |
| seApplicationGlobalMaximumPrintFileSize | 180 | Maximum print file size |
| seApplicationGlobalFeatureOriginSize | 181 | Feature origin size |
| seApplicationGlobalPartandAsmUndoSteps | 182 | Part and asm undo steps |
| seApplicationGlobalEnableDynamicEditProfiles | 183 | Enable Dynamic Edit of ProfilesSketches |
| seApplicationGlobalRecomputeAssemblySketchEdit | 184 | Recompute assembly during sketch edits |
| seApplicationGlobalEnableValuechangeUsingMouseWheel | 185 | Enable value changes using mouse wheel |
| seApplicationGlobalProfileUndoSteps | 186 | Profile undo steps |
| seApplicationGlobalPaste2dBehaviourConstant | 187 | Paste2d Behaviour |
| seApplicationGlobalIndicateUnderConstraintProfilesPF | 188 | Indicate under constraint profiles in path finder |
| seApplicationGlobalEnableUndoAllProfileSketch | 189 | Enable undo All for profilesketch modifications |
| seApplicationGlobalEnterProfileSketchCreateNewWindow | 190 | Entering Profile Sketch |
| seApplicationGlobalOrientWindowSelectedPlane | 191 | Orient the window to the selected plane |
| seApplicationGlobalPropertyTextError | 192 | Property Text Error |
| seApplicationGlobalRecentlyUsedFilesValue | 193 | Recently used files Value |
| seApplicationGlobalShowOrientationTriad | 194 | Show Orientaion Triad |
| seApplicationGlobal3dInputdevice | 195 | 3d Input Device |
| seApplicationGlobalViewTransitionValue | 196 | View Translation |
| seApplicationGlobalCullingBool | 197 | Culling |
| seApplicationGlobalAutomaticSelection | 198 | Automatic Selection |
| seApplicationGlobalAutoSharpen | 200 | Auto sharpen |
| seApplicationGlobalReferenceScale | 201 | Reference Scale |
| seApplicationGlobalSteeringwheelSize | 202 | Steerinf Wheel Size |
| seApplicationGlobalArcSmoothness | 203 | Arc Smoothness |
| seApplicationGlobalOrientXpressSize | 204 | Orient Xpress Size |
| seApplicationGlobalUseShadingSelection | 205 | Use Shading on Selection |
| seApplicationGlobalAutoPreserveDocBackup | 206 | Auto Preserve doc by Backup |
| seApplicationGlobalUseShadingRefplanes | 207 | Use Shading Reference Plane |
| seApplicationGlobalDimSurroundingComponents | 208 | Dimension Surrounding Components |
| seApplicationGlobalProcesshiddenedges | 209 | Process hidden edges |
| seApplicationGlobalDisplaydropshadows | 210 | Display Drop Shadows |
| seApplicationGlobalDisplayInterPartCopies | 211 | Recently used files Value |
| seApplicationGlobalShowtriangulationbendlines | 212 | Show triangulation bend lines |
| seApplicationGlobalDynamicClipping | 213 | Dynamic Clipping |
| seApplicationGlobalDynamicPreviewFeaturecreation | 214 | Dynamic Preview Feature creation |
| seApplicationGlobalCullingValue | 215 | Culling Value |
| seApplicationGlobalSetBackGroundColor | 216 | Background color |
| seApplicationGlobalSetHighlightColor | 217 | Highlight color |
| seApplicationGlobalSetSelectedColor | 218 | Selected color |
| seApplicationGlobalSetProfileSelectionColor | 219 | Profile Selection color |
| seApplicationGlobalSetGuidePathColor | 220 | Guide Path color |
| seApplicationGlobalSetSketchColor | 221 | Sketch color |
| seApplicationGlobalSetPlaneColor | 222 | Plane color |
| seApplicationGlobalSetPlaneEdgesColor | 223 | Plane Edge color |
| seApplicationGlobalSetPlaneFeatureColor | 224 | Plane Feature Color |
| seApplicationGlobalSetChildFeatureColor | 225 | Child Feature Color |
| seApplicationGlobalSetHandle1Color | 226 | Handle1 Color |
| seApplicationGlobalSetHandle2Color | 227 | Handle2 Color |
| seApplicationGlobalSetHandle3Color | 228 | Handle3 Color |
| seApplicationGlobalSetDrivenColor | 229 | Driven Color |
| seApplicationGlobalSetFailedColor | 230 | Failed Color |
| seApplicationGlobalActivePartColor | 231 | Active Part Color |
| seApplicationGlobalSetInactiveColor | 232 | Inactive Color |
| seApplicationGlobalSetConstructionColor | 233 | Construction Color |
| seApplicationGlobalSetGeneralBodyColor | 234 | General Body Color |
| seApplicationGlobalSetFullyDefinedColor | 235 | Fully Defined Color |
| seApplicationGlobalSetUnderDefinedColor | 236 | User Defined Color |
| seApplicationGlobalSetOverDefinedColor | 237 | Over Defined Color |
| seApplicationGlobalSetInconsistantColor | 238 | Inconsistant Color |
| seApplicationGlobalSetRegionColor | 239 | Region Color |
| seApplicationGlobalSetRegionOpacity | 240 | PriRegionOpacity |
| seApplicationGlobalUseshading2DFence | 241 | Use Shading 2D Fence |
| seApplicationGlobalSet2DSelectionFenceOpacity | 242 | SecRegionOpacity |
| seApplicationGlobalInside | 243 | Inside Color |
| seApplicationGlobalInsideOutside | 244 | InsideOutside Color |
| seApplicationGlobalAutoPreserveDoc | 245 | Auto preserve Document |
| seApplicationGlobalAutoPreserveDocAutoSave | 246 | Auto Preserve doc by Auto Save |
| seApplicationGlobalAutoSaveMinutes | 247 | Auto Save minutes |
| seApplicationGlobalBackupMinutes | 248 | Auto save backup minutes |
| seApplicationGlobalBackupModelfiles | 249 | BAckup Model Files |
| seApplicationGlobalBackupDraftfiles | 250 | Backup Draft files |
| seApplicationGlobalPromptForfileProp | 251 | Prompt for File Properties |
| seApplicationGlobalUpdateAll | 252 | Inter-Part_Genral Update All |
| seApplicationGlobalAllowInterPart | 253 | Allow Inter-Part links |
| seApplicationGlobalInterPartCopyCommand | 254 | Inter Part Copy Command |
| seApplicationGlobalIncludeCommandPartAssemblySketches | 255 | Include Command Part Asm Sketch |
| seApplicationGlobalSketchRelationshipPeerEdges | 256 | Sketch Relationship to peer Edges |
| seApplicationGlobalAssemblyReferencePlanefeature | 257 | Asm Reference Plane in feature |
| seApplicationGlobalAssemblydrivenPartfeatures | 258 | Asm driven Part feature |
| seApplicationGlobalPasteLinkVariableTable | 259 | Paste Link to Variable Table |
| seApplicationGlobalLinkMgmt | 260 | Link Management |
| seApplicationGlobalMacros | 261 | MaAcros |
| seApplicationGlobalPropSeedFile | 262 | Property Seed File |
| seApplicationGlobalReports | 263 | Reports |
| seApplicationGlobalConfigNames | 264 | Config names |
| seApplicationGlobalMatTableFile | 265 | Material Table |
| seApplicationGlobalSheetMetalGage | 266 | Sheet Metal Gage |
| seApplicationGlobalMatTableFolder | 267 | Material Table Folder |
| seApplicationGlobalObsolute | 270 | Obsolute |
| seApplicationGlobalManagedStdParts | 271 | Managed standard parts |
| seApplicationGlobalExternalBom | 272 | External BOM |
| seApplicationGlobalNXNAsternScratch | 273 | NX Nastern Scratch |
| seApplicationGlobalAlwayaUploadToServerCheekedOutToMe | 274 | Always upload to server but leave doc cheeked out to me |
| seApplicationGlobalAlwaysUploadToServerCheckDocIn | 275 | Always upload to server and check document in |
| seApplicationGlobalAutomaticallyReviseDrawingSelected3Ddoc | 276 | Automatically revise drawing that use selected 3D doc |
| seApplicationGlobalAutoMakeSiblingParentRevisionObsolute | 277 | Automatically make sibling and parent revision obsolute |
| seApplicationGlobalAutoSetDraftStatus | 278 | Auto set draft status |
| seApplicationGlobalStopLifeCycleProcess | 279 | Stop life cycle process |
| seApplicationGlobalLimitSearchToSearchServicesScope | 280 | Limit search to this search services |
| seApplicationGlobalEdgeCondition | 282 | Edge Condition |
| seApplicationGlobalLimitsAndFits | 283 | Limits and fits |
| seApplicationGlobalWeldSymbols | 284 | Weld Symbols |
| seApplicationGlobalStudyType | 285 | Study Type |
| seApplicationGlobalGraphicsColorForce | 286 | Force |
| seApplicationGlobalGraphicsColorPressure | 287 | Pressure |
| seApplicationGlobalGraphicsColorGravity | 288 | Gravity Color |
| seApplicationGlobalGraphicsColorTorqueMomnent | 289 | Torque Color |
| seApplicationGlobalGraphicsColorBearing | 290 | Bearing Color |
| seApplicationGlobalGraphicsColorBeamCurve | 291 | Beam Color |
| seApplicationGlobalGraphicsColorNode | 292 | Node Color |
| seApplicationGlobalGraphicsColorRigidLink | 293 | Rigid Link Color |
| seApplicationGlobalGraphicsColorAngVelocity | 294 | Angular Velocity Color |
| seApplicationGlobalGraphicsColorAngAccleration | 295 | Angular Accleration |
| seApplicationGlobalGraphicsColorDisplacement | 296 | Displacement |
| seApplicationGlobalGraphicsColorBodyTemp | 297 | Body Temperature |
| seApplicationGlobalGraphicsColorConstraints | 298 | Constraints |
| seApplicationGlobalGraphicsColorConnectorTarget | 299 | Connector Target |
| seApplicationGlobalGraphicsColorConnectorSource | 300 | Connector Suurce |
| seApplicationGlobalGraphicsColorHeatFlux | 301 | Heat Flux |
| seApplicationGlobalGraphicsColorHeatGen | 302 | Material Table |
| seApplicationGlobalGraphicsColorConvection | 303 | Convection color |
| seApplicationGlobalGraphicsColorRadition | 304 | Radiation color |
| seApplicationGlobalGraphicsColorTemperature | 305 | Temperature color |
| seApplicationGlobalShowStartUpScreen | 306 | Show Start up screen |
| seApplicationGlobalStartUsingTemplate | 307 | Start using template |
| seApplicationGlobalStartLastSaveDoc | 308 | Start with my last saved document |
| seApplicationGlobalStartEnvironmentSyncOrOrdered | 309 | Start part or sheet metal |
| seApplicationGlobalShowCommandTips | 310 | Show command tips |
| seApplicationGlobalShowSensorIndicator | 311 | Show sensor indicator |
| seApplicationGlobalApplicationColorScheme | 312 | Application color scheme |
| seApplicationGlobalShowPFDocView | 313 | Show Path finder in doc view |
| seApplicationGlobalPFAppereance | 314 | Path finder appearance |
| seApplicationGlobalIncreaseButtonsCommandRibbon2x | 315 | Increase buttons on Command Ribbons by 2x |
| seApplicationGlobalCommandUserInterface | 316 | Command user interface |
| seApplicationGlobalUseGesters | 317 | Use gesters |
| seApplicationGlobalShowLiveRules | 318 | Show Live rules |
| seApplicationGlobalMakeLiveRulePanelVertical | 319 | Make live rule panel as vertical |
| seApplicationGlobalUseWebBrowser | 320 | Use my web browser |
| seApplicationGlobalDisperseAsmPlacePart | 321 | Disperse this assembly during Place Part |
| seApplicationGlobalDontCreateNewWndPlacePart | 322 | Do not create new window |
| seApplicationGlobalFastlocateboxDisplayParts | 323 | Fast locate using box display for parts |
| seApplicationGlobalFastlocateBoxDisplayAsm | 324 | Fast locate using box display for assemblies |
| seApplicationGlobalFastlocateOverPathfinder | 325 | Fast locate when over path finder |
| seApplicationGlobalUseformulaPlacementName | 326 | Use formula for placement name |
| seApplicationGlobalUseDefaultPlacementName | 327 | Use default placement name during Replace Part |
| seApplicationGlobalPatternedPartsInherit | 328 | Patterned parts inherit |
| seApplicationGlobalInactiveHiddenUnusedComponents | 329 | Inactive hidden and unused components |
| seApplicationGlobalMaintainRelationships | 330 | Maintain relationships during place part |
| seApplicationGlobalShowPartReference | 331 | Show Part reference |
| seApplicationGlobalUseSimplifiedModels | 332 | Use simplified models |
| seApplicationGlobalAutoHideRelationshipPathfinder | 333 | Auto hide relationship pathfinder |
| seApplicationGlobalAsmOpenas | 334 | Asm open as |
| seApplicationGlobalUsewhenPlacingAsmPartslib | 335 | Use when placing asm from parts lib |
| seApplicationGlobalPartActivationSmallAsm | 336 | Part Activation for small asm |
| seApplicationGlobalPartActivationMediumAsm | 337 | Part Activation for medium asm |
| seApplicationGlobalPartActivationLargeAsm | 338 | Part Activation for large asm |
| seApplicationGlobalPartSimplificationSmallAsm | 339 | Part simplification for small asm |
| seApplicationGlobalPartSimplificationMedAsm | 340 | Part simplification for medium asm |
| seApplicationGlobalPartSimplificationLargeAsm | 341 | Part simplification for large asm |
| seApplicationGlobalSubAsmSimplificationSmallAsm | 342 | Sub asm simplification for small asm |
| seApplicationGlobalSubAsmSimplificationMedAsm | 343 | Sub asm simplification for medium asm |
| seApplicationGlobalSubAsmSimplificationLargeAsm | 344 | Sub asm simplification for large asm |
| seApplicationGlobalMaintainItemNumbers | 345 | Maintain Item numbers |
| seApplicationGlobalUselevelbaseNumbers | 346 | Use level bases numbers |
| seApplicationGlobalExpandWeldmentSubasms | 347 | Streering wheel Medium |
| seApplicationGlobalFramePipingUniquenessCutLength | 348 | Frame Piping Uniqueness Cut Length |
| seApplicationGlobalFramePipingUniquenessMass | 349 | Frame Piping Uniqueness Mass |
| seApplicationGlobalFramePipingUniquenessMiter | 350 | Frame Piping Uniqueness Miter |
| seApplicationGlobalAutoScrollASMPathfinder | 351 | Auto scroll assembly pathfinder |
| seApplicationGlobalHideAllComponentsSmallAsm | 352 | Hide all Components for small asm |
| seApplicationGlobalHideAllComponentsMedAsm | 353 | Hide all Components for medium asm |
| seApplicationGlobalHideAllComponentsLargeAsm | 354 | Hide all Components for large asm |
| seApplicationGlobalActivateChangePartFileSmallAsm | 355 | Activate changed parts on file for small asm |
| seApplicationGlobalActivateChangedPartsFileMedAsm | 356 | Activate changed parts on file for medium asm |
| seApplicationGlobalActivateChangedPartsFileLargeAsm | 357 | Activate changed parts on file for Large asm |
| seApplicationGlobalIncludeDraftViewerData | 358 | Include Draft Viewer data in file |
| seApplicationGlobalSaveColorsBlackWhite | 359 | Save colors as black and white |
| seApplicationGlobalIncludeWorkingSheets | 360 | Include working sheets |
| seApplicationGlobalInclude2DModelSheets | 361 | Include 2D model sheets |
| seApplicationGlobalIncludeBackgroundSheets | 362 | Include background sheets |
| seApplicationGlobalUpdateLinkAutomatically | 363 | Update links automatically |
| seApplicationGlobalDisplayUnitsMeasurement | 364 | Display units of measurement label |
| seApplicationGlobalDoubleClickblock | 365 | Double Click a block |
| seApplicationGlobalDoubleclickEmbeddedObjects | 366 | Double click to open embedded objects |
| seApplicationGlobalCheckModelChanges | 367 | Check for model changes made by another user |
| seApplicationGlobalAsmConfigurationChangesDrawingView | 368 | Asm Configuration changes make drawing view out of date |
| seApplicationGlobalUseConfigOrModelViewShow | 369 | Use configuration or model view show/hide states |
| seApplicationGlobalEnableSheetDistanceDimValue | 370 | Enable sheet distance dimension values |
| seApplicationGlobalDimKeyInValueAuto | 371 | Dimention Keyin values automatically |
| seApplicationGlobalHorizontalScrollBar | 372 | Horizontal scroll bar |
| seApplicationGlobalVerticalScrollBar | 373 | Vertical scroll bar |
| seApplicationGlobalShowDragRectTimeValue | 374 | Show drag rectangle when full display time exceeds |
| seApplicationGlobalZoomToolLeftClick | 375 | Zoom Tool left click |
| seApplicationGlobalZoomToolRightClick | 376 | Zoom Tool right click |
| seApplicationGlobalZoomToolLeftDrag | 377 | Zoom Tool left drag |
| seApplicationGlobalZoomToolRightDrag | 378 | Zoom Tool right drag |
| seApplicationGlobalSheetNoNameSeprator | 379 | Sheet Number and name seprator |
| seApplicationGlobalNumberSheetGroupSeparately | 380 | Number sheet group seprately |
| seApplicationGlobalDisplaySheet | 381 | Display sheet |
| seApplicationGlobalSheetColorDraft | 382 | Sheet Color |
| seApplicationGlobalHighlightColorDraft | 383 | Highlight Color |
| seApplicationGlobalSelElementColorDraft | 384 | Select Element Color |
| seApplicationGlobalDisabledEleColorDraft | 385 | Disabled Color |
| seApplicationGlobalHandle1ColorDraft | 386 | Handle1 Color |
| seApplicationGlobalHandle2ColorDraft | 387 | Handle3 Color |
| seApplicationGlobalHandle3ColorDraft | 388 | Handle3 Color |
| seApplicationGlobalUseShadingDraft | 389 | Use shading in Draft |
| seApplicationGlobalOpacityColorDraft | 390 | Opacity Color in Draft |
| seApplicationGlobalInsideColorDraft | 391 | Inside Color in Draft |
| seApplicationGlobalInsideOutsideColorDraft | 392 | Inside outside color in Draft |
| seApplicationGlobalSheetTab1ColorDraft | 393 | Sheet Tab1 Color in Draft |
| seApplicationGlobalSheetTab2ColorDraft | 394 | Sheet Tab2 Color in Draft |
| seApplicationGlobalDeriveDisplayAsReference | 395 | Derive Display as Reference from Assembly |
| seApplicationGlobalVisibleEdgesStyleFromAsm | 396 | Visible edge style from asm |
| seApplicationGlobalHiddenEdgeStyleFromAsm | 397 | Hidden edge style from asm |
| seApplicationGlobalTangentEdgeStyleFromAsm | 398 | Tangent edge style from asm |
| seApplicationGlobalVisibleEdgeStyle | 399 | Visible edge style |
| seApplicationGlobalHiddenEdgeStyle | 400 | Hidden edge style |
| seApplicationGlobalTangentEdgeStyle | 401 | Tangent edge style |
| seApplicationGlobalOnlyGenerateEdgesInsideOverlappingCroppedBoundaries | 402 | Only generate edges inside and overlapping cropped boundaries |
| seApplicationGlobalShowEdgesByCuttingPlane | 403 | Show Edges by cutting plane |
| seApplicationGlobalSimplifyBSplineEdges | 404 | Simplify BSpline edges |
| seApplicationGlobalPartIntersections | 405 | Part intersections |
| seApplicationGlobalThreadDisplayMode | 406 | Thread Display mode |
| seApplicationGlobalProjectionAngleDraft | 407 | Projection Angle |
| seApplicationGlobalEdgeConditionDraft | 408 | Edge condition |
| seApplicationGlobalWeldSymbolsDraft | 409 | Weld symbols |
| seApplicationGlobalCutHardwareSectionViews | 410 | Cut hardware in section views |
| seApplicationGlobalHatchRibsSectionViews | 411 | Hatch Rib section Views |
| seApplicationGlobalLimitsViewsDraft | 412 | Limits and Views |
| seApplicationGlobalDetailEnvelope | 413 | Detail Envelope |
| seApplicationGlobalDisplayAsCircle | 414 | Display as Circle |
| seApplicationGlobalExplodedFlowLineStyle | 415 | Exploded flow line style |
| seApplicationGlobalBoundaryEdgesStyle | 416 | Boundary edges style |
| seApplicationGlobalShowSheetNumberParentAnnotation | 417 | Show sheet number if parent annotation |
| seApplicationGlobalShowDrawingViewScale | 418 | Show drawing view scale |
| seApplicationGlobalShowRotationAngle | 419 | Show rotation angle |
| seApplicationGlobalBendupCenterlineStyle | 421 | Bend up centerline style |
| seApplicationGlobalBendDownCenterlineStyle | 422 | Bend down centerline style |
| seApplicationGlobalOriginEdgeStyle | 423 | Origin edge style |
| seApplicationGlobalProfileEdgeStyle | 424 | Profile edge style |
| seApplicationGlobalUseDrawingViewWizardModelsDragged | 425 | Use drawing view wizard when models are dragged onto the drawing sheet |
| seApplicationGlobalUseDrawingViewCommandBarDRWcommand | 426 | Use Drawing View Command Bar when the Drawing View Wizard command is run |
| seApplicationGlobalPartDynamicDisplay | 427 | Part Dynamic Display |
| seApplicationGlobalSheetMetalDynamicDisplay | 428 | Sheet Metal Dynamic Display |
| seApplicationGlobalSmallAsmDynamicDisplay | 429 | Small Asm dynamic display |
| seApplicationGlobalMediumAsmDynamicDisplay | 430 | Medium Asm dynamic display |
| seApplicationGlobalLargeAsmDynamicDisplay | 431 | Large Asm dynamic display |
| seApplicationGlobalSmallAsmOccurence | 432 | Small Asm Occurance |
| seApplicationGlobalLargeAsmOccurence | 433 | Large Asm occurance |
| seApplicationGlobalLimitedUpdate | 434 | Limited Update |
| seApplicationGlobalLimitedSave | 435 | Limited Save |
| seApplicationGlobalStatusBarQuickViewCube | 436 | Quick View Cube |
| seApplicationGlobalLimitedUpdateEnable | 437 | Limited Update Enable |
| seApplicationGlobalLimitedSaveEnable | 438 | Limited Save Enable |
| seApplicationGlobalZone | 439 |  |
| seApplicationGlobalConfiguration | 440 |  |
| seApplicationGlobalEnableDotNet2GC | 441 | Enable/Disable DotNet 2 Garbage Collection |
| seApplicationGlobalEnableDotNet4GC | 442 | Enable/Disable DotNet 4 Garbage Collection |
| seApplicationGlobalTemplatePathFolder | 443 |  |
| seApplicationGlobalTextProfileText | 444 | Text Profile text |
| seApplicationGlobalTextProfileSize | 445 | Text Profile size |
| seApplicationGlobalTextProfileLetterSpacing | 446 | Text Profile letter spacing |
| seApplicationGlobalTextProfileLineSpacing | 447 | Text Profile line spacing |
| seApplicationGlobalTextProfileLeftAlignment | 448 | Text Profile left alignment |
| seApplicationGlobalTextProfileCenterAlignment | 449 | Text Profile center alignment |
| seApplicationGlobalTextProfileRightAlignment | 450 | Text Profile right alignment |
| seApplicationGlobalTextProfileSmoothness | 451 | Text Profile smoothness |
| seApplicationGlobalTextProfileMargin | 452 | Text Profile margin |
| seApplicationGlobalTextProfileBoldState | 453 | Text Profile bold state |
| seApplicationGlobalTextProfileItalicState | 454 | Text Profile italic state |
| seApplicationGlobalTextProfileFontName | 455 | Text Profile font name |
| seApplicationGlobalTextProfileScript | 456 | Text Profile script |
| seApplicationGlobalModelingStandard | 457 |  |
| seApplicationGlobalSTEPAdapterKey | 458 | STEP adapter key |
| seApplicationGlobalSimulationToggleSwitch | 459 | Simulation ON or OFF status |
| seApplicationGlobalAntiAliasLevel | 460 | Global anti-alias level |
| seApplicationGlobalAntiAliasActiveLevel | 461 | Global anti-alias level [active] |
| seApplicationGlobalAntiAliasState | 462 | Global anti-alias state [readonly] |
| seApplicationGlobalCustomOccurrencePropertyFile | 463 | Global custom occurrence property file location |
| seApplicationGlobalPopupSwapping | 464 | Enable swapping of command on popup control. |
| seApplicationGlobalStatusBarGhostMode | 465 |  |
| seApplicationGlobalFloorReflectionIntensity | 466 | Global floor reflection intensity (0 to 100) |
| seApplicationGlobalEnableRegionsWithinSketches | 467 | Activate regions Within Sketches |
| seApplicationGlobalCheckOODMaterialOnFileOpen | 468 | Enable and Disable Check Of Out of Date Material Properties on file open |
| seApplicationGlobalDefaultUserLangID | 469 | The Microsoft LANGID of the user's chosen language for the user interface |
| seApplicationGlobalDraftSaveAsPDFAutoRotateSheetsForTextReadability | 470 | Auto rotate sheets for text readability |
| seApplicationGlobalUseShadingHighlight | 475 | Use Shading on Highlight |
| seApplicationGlobalOEMMode | 476 | OEM mode |
| seApplicationGlobalOEMName | 477 | OEM name |
| seApplicationGlobalOEMApplicationName | 478 | OEM application name |
| seApplicationGlobalOEMMajorVersion | 479 | OEM major version |
| seApplicationGlobalOEMBuildVersion | 480 | OEM build version |
| seApplicationGlobalNewDocumentTabPosition | 481 | New document tab position on right (0) or left (1) |
| seApplicationGlobal_AutoScalePreference | 482 | Specifies whether the Auto Scale Sketch preference is ON/OFF. |
| seApplicationGlobalSEDMObsoletePreviousRevision | 483 | Automatically obsolete previous revisions while releasing a file |
| seApplicationGlobalSEDMSetDraftStatusAsPlacedPart | 484 | Automatically set the draft status to match the status of the part placed in the drawing |
| seApplicationGlobalOnLineHelpUseDefaultBrowser | 485 |  |
| seApplicationGlobalDraftCullingEnabled | 486 | Culling State |
| seApplicationGlobalDraftCullingLevel | 487 | Culling Level |
| seApplicationGlobalConceptMode | 489 | Get Concept Mode |
| seApplicationGlobalFramePipingUniquenessAngleOrientation | 490 | Frame Piping Uniqueness AngleOrientation |
| seApplicationGlobalStatusBarYouTube | 491 |  |
| seApplicationGlobalDraftIncludeWatermarkInPdf | 492 | Include Watermark in Pdf |
| seApplicationGlobalStoreGeometryInAssemblyForPreview | 493 | Store Geometry in Assembly File for Preview |
| seApplicationGlobalUsePreviewForLargeAssemblies | 494 | Use Preview For Large Assemblies |
| seApplicationGlobalSWMigrationInProgress | 495 | Migration In Progress |
| seApplicationGlobalSWMigrationModeReq | 496 | Design Environment Required |
| seApplicationGlobalShadedSketches | 497 | Shades the closed Sketches in sketch environment |
| seApplicationGlobalHolesDatabaseFolder | 498 | Holes Database |
| seApplicationGlobalLastPathRegValue | 499 | Last Path |
| seApplicationGlobalLastFilterRegValue | 500 | Last Filter |
| seApplicationGlobalUseGeometricMatchingOnBlockCopy | 501 | Use geometric matching to rebind to block geometry on copy. |
| seApplicationGlobalFenceOption | 502 | Sets Fence option |
| seApplicationGlobalFenceMode | 503 | Sets Fence mode |
| seApplicationGlobalColorTheme | 504 | Current color theme |
| seApplicationGlobalSkinning | 505 | Get or set application skinning |
| seApplicationGlobalStoreSectionGeometryForTranslation | 506 | Get or set option to store section geometry for translation |

## ApplicationLicenseEvent

*enum* · `{00000000-0000-0000-0000-000000000000}`

Application license events constants.

| Name | Value | Description |
|---|---|---|
| ApplicationLicenseCheckin | 1 |  |
| ApplicationLicenseCheckout | 2 |  |
| ApplicationLicenseTransfer | 721082 |  |
| ApplicationLicenseOffline | 721083 |  |
| ApplicationLicenseOnline | 721084 |  |
| ApplicationLicenseServerLost | 721085 |  |

## ApplicationReadyEvent

*enum* · `{00000000-0000-0000-0000-000000000000}`

Fires application ready events constants.

| Name | Value | Description |
|---|---|---|
| ApplicationIsUIReady | 1 |  |
| ActiveDocumentIsUIReady | 2 |  |
| ActiveEnvironmentIsUIReady | 3 |  |

## ArrangeWindowsStyles

*enum* · `{00000000-0000-0000-0000-000000000000}`

Styles for window arrangement.

| Name | Value | Description |
|---|---|---|
| igWindowsTiled | 1 | Tiled styling. |
| igWindowsHorizontal | 2 | Horizontal styling. |
| igWindowsVertical | 4 | Vertical styling. |
| igWindowsCascade | 8 | Cascaded styling. |

## AssemblyChangeEventsConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Assembly Change Event Constants

| Name | Value | Description |
|---|---|---|
| seAssemblyOccurrenceRename | 1 | Assembly Occurrence Rename Constant |
| seAssemblyFeatureRename | 2 | Assembly Feature Rename Constant |
| seAssemblyComponentShow | 3 | Assembly Component Show Constant |
| seAssemblyComponentHide | 4 | Assembly Component Hide Constant |
| seAssemblyOccurrenceAdd | 5 | Assembly Occurrence Add Constant |
| seAssemblyOccurrenceRemove | 6 | Assembly Occurrence Remove Constant |
| seAssemblyOccurrenceTransform | 7 | Assembly Occurrence Matrix Constant |
| seAssemblySketchModify | 8 | Assembly Sketch modify Constant |
| seAssemblyFeatureModify | 9 | Assembly Feature Modify Constant |
| seAssemblyOccurrenceGeomModify | 10 | Assembly Occurrence Geometry Modify Constant |
| seAssemblyComponentSuppress | 11 | Assembly Component Suppress Constant |
| seAssemblyComponentUnSuppress | 12 | Assembly Component UnSuppress Constant |

## AssemblyEventConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Assembly Event constants

| Name | Value | Description |
|---|---|---|
| seAssemblyOccurrenceReplace | 1 |  |

## AttributeTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seByte | 16 |  |
| seInteger | 2 |  |
| seLong | 3 |  |
| seSingle | 4 |  |
| seDouble | 5 |  |
| seCurrency | 6 |  |
| seDate | 7 |  |
| seStringANSI | 8 |  |
| seStringUnicode | 64 |  |
| seBoolean | 11 |  |
| seByteArray | 8209 |  |

## BulkMigrationTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Bulk Migration Type Constants

| Name | Value | Description |
|---|---|---|
| igNoBulkMigration | 0 | No Bulk Migration Type |
| igTDMBulkMigration | 1 | TDM Data Migration Type |
| igProEBulkMigration | 2 | ProE Data Migration Type |
| igNX2DBulkMigration | 3 | NX2D Data Migration Type |
| igMDTBulkMigration | 4 | MDT Data Migration Type |
| igSWBulkMigration | 5 | SW Data Migration Type |

## CapturedRelationshipOffsetTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seFixed | 0 |  |
| seFloating | 1 |  |
| seOffsetNotSupported | 2 |  |

## CapturedRelationshipTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seMate | 0 |  |
| sePlanarAlign | 1 |  |
| seAxialAlign | 2 |  |
| seTangent | 3 |  |
| seConnect | 4 |  |
| seParallel | 5 |  |

## CheckInOptions

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DoNotCheckInOption | 0 |  |
| UploadAndCheckInOption | 1 |  |

## CommandBarHeaderDialogControlIDs

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| CommandBarHeaderDoitButton | 1073 |  |
| CommandBarHeaderOptionsButton | 1074 |  |

## ConfigForForeignFileType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAutoCADConfigFile | 1067709598 |  |

## ConfigResetType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seResetAll | -1801520595 |  |
| seResetGroup | -1957181463 |  |

## CookieDataToGet

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| GET_REVISION_RULE | 0 |  |

## DisplayTypeConstant

*enum* · `{00000000-0000-0000-0000-000000000000}`

Display types for a placeholder object.

| Name | Value | Description |
|---|---|---|
| igNotSpecifiedDisplay | -1 | no specified type to display a placeholder. |
| igContentsDisplay | 0 | placeholder displays the OLE object contents. |
| igIconDisplay | 1 | placeholder displays OLE object icon. |

## DocumentAccess

*enum* · `{00000000-0000-0000-0000-000000000000}`

Document Access Constants

| Name | Value | Description |
|---|---|---|
| igReadWrite | 0 | Document has read-write access |
| igReadOnly | 1 | Document has read-only access |
| igReadExclusive | 2 | Document has exclusive read access |

## DocumentDownloadLevel

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| SEECDownloadAllLevel | 0 |  |
| SEECDownloadFirstLevel | 1 |  |
| SEECDownloadTopLevel | 2 |  |

## DocumentStatus

*enum* · `{00000000-0000-0000-0000-000000000000}`

Document Status Constants

| Name | Value | Description |
|---|---|---|
| igStatusAvailable | 0 | Document is available |
| igStatusInWork | 1 | Document is in work |
| igStatusInReview | 2 | Document is in review |
| igStatusReleased | 3 | Document is released |
| igStatusBaselined | 4 | Document is baselined |
| igStatusObsolete | 5 | Document is obsolete |
| igStatusUnknown | 6 | Document status is unknown |

## DocumentTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Document Type Constants

| Name | Value | Description |
|---|---|---|
| igPartDocument | 1 | Part Document Type |
| igDraftDocument | 2 | Draft Document Type |
| igAssemblyDocument | 3 | Assembly Document Type |
| igSheetMetalDocument | 4 | SheetMetal Document Type |
| igUnknownDocument | 5 | Unknown Document Type |
| igWeldmentDocument | 6 | Weldment Document Type |
| igWeldmentAssemblyDocument | 7 | Weldment Assembly Document Type |
| igSyncPartDocument | 8 | Synchronous Part Document Type |
| igSyncSheetMetalDocument | 9 | Synchronous Sheetmetal Document Type |
| igSyncAssemblyDocument | 10 | Synchronous Assembly Document Type |
| igAssemblyViewerDocument | 11 | Assembly Viewer Document Type |
| igPartViewerDocument | 12 | Part Viewer Document Type |
| igDraftViewerDocument | 13 | Draft Viewer Document Type |

## FileTranslationMode

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seImport | 1493142125 |  |
| seExport | -1720541218 |  |

## GenerateMasterImportListError

*enum* · `{00000000-0000-0000-0000-000000000000}`

Error while generating master import list

| Name | Value | Description |
|---|---|---|
| NoDocsFound | 1 | No any document found to add into master import list |

## GenerateSourceImportListError

*enum* · `{00000000-0000-0000-0000-000000000000}`

Error while generating Source import list

| Name | Value | Description |
|---|---|---|
| GenerateSourceImportListError_NoDocsFound | 1 | No any document found to add into Source import list |

## HatchElementType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Defines the type of hatch element - Linear or Radial

| Name | Value | Description |
|---|---|---|
| igHatchElementTypeUnknown | 0 |  |
| igHatchElementTypeLinear | 1 | Linear hatch element |
| igHatchElementTypeRadial | 2 | Radial hatch element |

## InsightSPUserRights

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAddAndCustomizePages | 262144 | Insight SPV2 User Rights - Add, change, or delete ASPX pages, HTML pages, or Web Part Pages, and edit the Web site using a Windows SharePoint Services-compatible editor |
| seAddDelPrivateWebParts | 268435456 | Insight SPV2 User Rights -Add or remove Web Parts on a personalized Web Part Page |
| seAddListItems | 2 | Insight SPV2 User Rights -Add items to lists, add documents to document libraries, and add Web discussion comments |
| seApplyStyleSheets | 1048576 | Insight SPV2 User Rights -Apply a style sheet (.CSS file) to the Web site |
| seApplyThemeAndBorder | 524288 | Insight SPV2 User Rights -Apply a theme or borders to the entire Web site |
| seBrowseDirectories | 67108864 | Insight SPV2 User Rights -Browse directories in a Web site |
| seBrowseUserInfo | 134217728 | Insight SPV2 User Rights -View information about users. This right is not available through the user interface |
| seCancelCheckout | 256 | Insight SPV2 User Rights -Check in a document without saving the current changes |
| seCreatePersonalGroups | 16777216 | Insight SPV2 User Rights -Create, change, and delete site groups, including adding users to the site groups and specifying which rights are assigned to a site group |
| seCreateSSCSite | 4194304 | Insight SPV2 User Rights -Create a Web site using Self-Service Site Creation |
| seDeleteListItems | 8 | Insight SPV2 User Rights -Delete items from a list, documents from a document library, and Web discussion comments in documents |
| seEditListItems | 4 | Insight SPV2 User Rights -Edit items in lists, edit documents in document libraries, edit Web discussion comments in documents, and customize Web Part Pages in document libraries |
| seManageListPermissions | 1024 | Insight SPV2 User Rights -Grant, deny, or change user permissions to a list |
| seManageLists | 2048 | Insight SPV2 User Rights -Approve content in lists, add or remove columns in a list, and add or remove public views of a list |
| seManagePersonalViews | 512 | Insight SPV2 User Rights -Create, change, and delete personal views of lists |
| seManageRoles | 33554432 | Insight SPV2 User Rights -Create, change, and delete site groups, including adding users to the site groups and specifying which rights are assigned to a site group |
| seManageSubwebs | 8388608 | Insight SPV2 User Rights -Manage or create subsites |
| seManageWeb | 1073741824 | Insight SPV2 User Rights -Manage a site, including the ability to perform all administration tasks for the site and manage contents and permissions |
| seOpenWeb | 65536 | Insight SPV2 User Rights -Open the SharePoint Web site and get metadata related to the site, as well as see the underlying navigation structure (not exposed in the user interface). |
| seUpdatePersonalWebParts | 536870912 | Insight SPV2 User Rights -Update Web Parts to display personalized information |
| seViewListItems | 1 | Insight SPV2 User Rights -View items in lists, documents in document libraries, view Web discussion comments, and set up e-mail alerts for lists |
| seViewPages | 131072 | Insight SPV2 User Rights -View pages in a Web site |
| seViewUsageData | 2097152 | Insight SPV2 User Rights -View reports on Web site usage |

## InterDocumentUpdateMode

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seActiveLevel | 0 |  |
| seAllOpenDocuments | 1 |  |

## KeyPointType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Keypoint Type Constants

| Name | Value | Description |
|---|---|---|
| igKeyPointStart | 1 | Keypoint Type - Start |
| igKeyPointEnd | 2 | Keypoint Type - End |
| igKeyPointCenter | 4 | Keypoint Type - Center |
| igKeyPointMajorAxis | 8 | Keypoint Type - Major Axis |
| igKeyPointMinorAxis | 16 | Keypoint Type - Minor Axis |
| igKeyPointMiddle | 32 | Keypoint Type - Middle |
| igKeyPointPointOnly | 64 | Keypoint Type - Point Only |
| igKeyPointHorizontalSilhouette | 128 | Keypoint Type - Horizontal Silhouette |
| igKeyPointVerticalSilhouette | 256 | Keypoint Type - Vertical Silhouette |
| igKeyPointInteriorNode | 512 | Keypoint Type - Interior Node |
| igKeyPointInteriorPole | 1024 | Keypoint Type - Interior Pole |
| igKeyPointNonDefining | 16384 | Keypoint Type - Non-defining |
| igKeyPointCallback | 32768 | Keypoint Type - Callback |

## LinksUpdateOption

*enum* · `{00000000-0000-0000-0000-000000000000}`

Links Update Options

| Name | Value | Description |
|---|---|---|
| igNoLinksUpdate | 0 | Do not update links |
| igLinksUpdateWithDefpath | 1 | Update links with default path |
| igLinksUpdateWithAltPath | 2 | Update links with alternate path |

## MatTablePropIndexConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Material Property Index Constants

| Name | Value | Description |
|---|---|---|
| seMaterialName | 3 | Material Name |
| seFaceStyle | 20 | Face Style |
| seFillStyle | 21 | Fill Style |
| seVSPlusStyle | 22 | VSPlus Style |
| seDensity | 23 | Density |
| seCoefOfThermalExpansion | 24 | Coef. of Thermal Expansion |
| seThermalConductivity | 25 | Thermal Conductivity |
| seSpecificHeat | 26 | Specific Heat |
| seModulusElasticity | 27 | Modulus of Elasticity |
| sePoissonRatio | 28 | Poisson Ratio |
| seYieldStress | 29 | Yield Stress |
| seUltimateStress | 30 | Ultimate Stress |
| seElongation | 31 | Elongation |

## NotifyOption

*enum* · `{00000000-0000-0000-0000-000000000000}`

Notify Options

| Name | Value | Description |
|---|---|---|
| igNotifyWhenReadable | 0 | Notify when the document can be read |
| igNotifyWhenWriteable | 1 | Notify when the document can be written |
| igNotifyWhenAvailable | 2 | Notify when the document is available |
| igNoNotify | 3 | Do not notify |
| igNotifyWhenExclusive | 4 | Notify when the document is exclusive |

## OLEInsertionTypeConstant

*enum* · `{00000000-0000-0000-0000-000000000000}`

Insertion types for an OLE object into a placeholder.

| Name | Value | Description |
|---|---|---|
| igUseSymbolPreferences | -1 | The OLE object uses the symbol preference settings |
| igOLELinked | 0 | The OLE object is linked to a placeholder |
| igOLEEmbedded | 1 | The OLE object is embedded by a placeholder |
| igOLENone | 3 | None OLE object is related by a placeholder |
| igOLESharedEmbedded | 4 | The OLE object is shared embedded by a placeholder |

## OLEUpdateOptionConstant

*enum* · `{00000000-0000-0000-0000-000000000000}`

Update options of the placeholder when source is modified.

| Name | Value | Description |
|---|---|---|
| igOLEAutomatic | 0 | placeholder is updated each time the OLE object changes. |
| igOLEFrozen | 1 | placeholder is updated when the OLE object is saved. |
| igOLEManual | 2 | placeholder is updated when requested. |

## ObjectType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Object Types

| Name | Value | Description |
|---|---|---|
| igReference | -768828720 | Membassy |
| igHorizontalRelation2d | -280074960 | 2d Horizontal Relation |
| igVerticalRelation2d | -83892864 | 2d Vertical Relation |
| igPointOnRelation2d | 273497200 | 2d Point On Relation |
| igParallelRelation2d | 463670656 | 2d Parallel Relation |
| igPerpendicularRelation2d | 640124384 | 2d Perpendicular Relation |
| igKeyPointRelation2d | 768508992 | 2d Key Point Relation |
| igIntersectRelation2d | 1166881824 | 2d Intersect Relation |
| igSetRelation2d | 769466240 | 2d Set Relation |
| igTangentRelation2d | 709097856 | 2d Tangent Relation |
| igFixRelation2d | -902087584 | 2d Fix Relation |
| igHorizontalAlignRelation2d | -401894992 | 2d Horizontal Align Relation |
| igVerticalAlignRelation2d | -1179755088 | 2d Vertical Align Relation |
| igConcentricRelation2d | 1679388272 | 2d Concentric Relation |
| igSymmetricRelation2d | -1337543808 | 2d Symmetric Relation |
| igOffsetRelation2d | 296913277 | 2d Offset Relation |
| igEqualRelation2d | -1337543803 | 2d Equal Relation |
| igColinearRelation2d | -1337543801 | 2d Colinear Relation |
| igFilletRelation2d | -367594016 | 2d Fillet Relation |
| igChamferRelation2d | 1650559520 | 2d Chamfer Relation |
| igLinkRelation2d | 1650559521 | 2d Link Relation |
| igSheetView | -945616692 | SheetView |
| igDimension | 488188096 | Dimension |
| igLeader | 1421415312 | Leader |
| igDatumFrame | -1727514096 | Datum Frame |
| igFeatureContolFrame | 77832960 | Feature Control Frame |
| igFeatureControlFrame | 77832960 | Feature Control Frame |
| igSurfaceFinishTexture | 1546072208 | Surface Finish Texture |
| igWeldSymbol | -42581280 | Weld Symbol |
| igBalloon | 384307874 | Balloon |
| igCenterMark | 505332096 | Center Mark |
| igCenterLine | 505332097 | Center Line |
| igBoltHoleCircle | -1157564964 |  |
| igDatumTarget | 1370023760 | Datum Target |
| igDatumPoint | -1927130447 | Datum Point |
| igTextBox | 2004510816 | Text Box |
| igTextProfile | 18394125 | Text Profile |
| igSmartFrame2d | 1532309040 | SmartFrame2d |
| igArc2d | -1654322688 | 2d Circular Arc |
| igBsplineCurve2d | -1803336960 | 2d Bspline Curve |
| igCircle2d | -1876241792 | 2d Circle |
| igComplexString2d | 928044128 | 2d Complex String |
| igFittedCurve2d | -822504112 | 2d Fitted Curve |
| igEllipticalArc2d | -566911424 | 2d Elliptical Arc |
| igEllipse2d | -1555480560 | 2d Ellipse |
| igLine2d | 760091584 | 2d Line |
| igLineString2d | -126503776 | 2d Line String |
| igPoint2d | -1728529392 | 2d Point |
| igBoundary2d | 515045920 | 2d Boundary |
| igSymbol2d | 1906059870 | 2d Symbol |
| igHole2d | 82322336 | 2d Hole |
| igRectangularPattern2d | -318384800 | 2d Rectangular Pattern |
| igCircularPattern2d | 161169008 | 2d Circular Pattern |
| igImage2d | 2018227021 | 2d Image |
| igGroundRelation3d | 1959028688 | Assembly Ground Relation3d |
| igAxialRelation3d | 1472929712 | Assembly Axial Relation3d |
| igPlanarRelation3d | -2058948880 | Assembly Planar Relation3d |
| igPointRelation3d | -31813184 | Assembly Point Relation3d |
| igAngularRelation3d | 1290792304 | Assembly Angular Relation3d |
| igTangentRelation3d | 918452310 | Assembly Tangent Relation3d |
| igCamFollowerRelation3d | -1356510324 | Assembly Cam-follower Relation3d |
| igGearRelation3d | -1244417873 | Assembly Gear Relation3d |
| igCenterPlaneRelation3d | -890093169 |  |
| igRigidSetRelation3d | 1917428400 | Assembly Rigid Set Relation3d |
| igPathRelation3d | -1356510323 | Assembly Path Relation3d |
| igCoordinateSystemRelation3d | -1282956375 | Coordinate System Relation3d |
| igPart | -1879909117 | Assembly Part Object |
| igSubAssembly | -1879909116 | Assembly Sub-Assembly Object |
| igDrawingView | 1298446368 | DrawingView |
| igViewPlane | -1454771360 | ViewPlane |
| igCuttingPlane | -987770656 | CuttingPlane |
| igDetailEnvelope | -1650313040 | DetailEnvelope |
| igGroup | -637360432 | Group |
| igSubOccurrence | -1020639365 | Assembly SubOccurrence object |
| igTopologyReference | 1820054840 | Topology Reference object |
| igDividedPart | -1940558319 | Divided Part object |
| igFamilyMember | 640059719 | Family Member object |
| igTube | 1453593158 | Tube object |
| igVariable | 1984425411 | Variable |
| igRefPlane | 732824896 | Reference Plane |
| igRefAxis | -961115504 | Reference Axis |
| igAsmRefPlane | -1442041198 | Assembly Reference Plane |
| igSketch | 1689979564 | Sketch |
| seDVLine2d | 877758166 | DrawingView Derived Line |
| seDVArc2d | -1804156302 | DrawingView Derived Arc |
| seDVBSplineCurve2d | 1550814640 | DrawingView Derived BSplineCurve |
| seDVCircle2d | -2074243498 | DrawingView Derived Circle |
| seDVEllipse2d | -429893932 | DrawingView Derived Ellipse |
| seDVLineString2d | 1720171476 | DrawingView Derived LineString |
| seDVEllipticalArc2d | -1799795820 | DrawingView Derived EllipticalArc |
| seDVPoint2d | 206852904 | DrawingView Derived Point |
| seLineSegment | 1453593156 | Line Segment object |
| seArcSegment | -1796011174 | Arc Segment object |
| seSegmentDirectionRelation3d | 1491687901 |  |
| seSegmentDistanceRelation3d | 1491687902 |  |
| seSegmentRadiusRelation3d | -1607610092 |  |
| seSegmentAngularRelation3d | -1887087796 |  |
| seSegmentPointRelation3d | 1491687900 |  |
| seSegmentTangentRelation3d | 1576341804 |  |
| seOccurrences | -825730197 |  |
| seLayout | 911078209 |  |
| seSelectSet | -586046304 |  |
| seCurveSegment | 1430040056 | Curve Segment object |
| seVirtualComponent | 1890705030 | A virtual component object |
| seVirtualComponentOccurrence | -1170758697 | A virtual component occurrence object |
| igComponentImage2d | -1362100758 |  |
| igComponentSketch | -1272438573 |  |
| seComponentLayout | 2038767277 |  |
| seConfiguration | 2079619202 |  |
| seAssemblyBodies | 1900166059 |  |
| seAssemblyBody | -1873862129 |  |
| seSubassemblyBodies | -794120783 |  |
| seSubassemblyBody | 1233590176 |  |
| seAssemblyGroup | 676108639 |  |
| seAssemblyGroups | -2004545918 |  |
| igGostWeldSymbol | -94114560 | GOST Weld Symbol |
| igConnector | 1859111096 | Connector |
| igProfile | 1584866912 | Profile |
| igProfileSet | -1521484909 | ProfileSet |
| igOccurrence | 1610764741 |  |
| seSimplifiedAssembly | -1840907999 | Simplified Assembly |
| igSketch3D | -2054330988 |  |
| igCircle3D | -1495700349 |  |
| igArc3D | 2034152404 |  |
| igLine3D | 940686830 |  |
| igBSplineCurve3D | 1245532886 |  |
| igCornerAnnotation | 815208865 | Corner Annotation |
| igPoint3D | 1870596239 |  |
| igMeasureVariable | 922931924 | Measure Variable |
| igConic2d | 1525194611 | 2d Conic |

## OpenNonSolidEdgeFileContext

*enum* · `{00000000-0000-0000-0000-000000000000}`

Context flag for opening non Solid Edge files.

| Name | Value | Description |
|---|---|---|
| OpenImage | 1 |  |
| OpenPointCloud | 2 |  |
| OpenDecal | 3 |  |
| OpenViewBackground | 4 |  |
| OpenViewReflection | 5 |  |
| OpenFaceStyleTexture | 6 |  |
| OpenFaceStyleBumpMap | 7 |  |
| OpenFaceStyleReflection | 8 |  |
| OpenStyleOrganizerStyle | 9 |  |

## OverWriteFilesOption

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| NoToAll | 0 |  |
| YesToAll | 1 |  |

## PMISectionDisplayModeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

PMI Section Display Mode

| Name | Value | Description |
|---|---|---|
| sePMISectionDisplayShowOnlyCutFaces | 0 | PMI Section Display Mode Show Only Cut Faces |
| sePMISectionDisplayShowCutFacesAndCutBodies | 1 | PMI Section Display Mode Show Cut Faces and Cut Bodies |
| sePMISectionDisplayShowCutFacesWithOriginalBodies | 2 | PMI Section Display Mode Show Cut Faces with Original Bodies |
| sePMISectionDisplayShowOnlyOriginalBodies | 3 | PMI Section Display Mode Show Only Original Bodies |

## PredefineRelationGroupPolarityConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| MagneticGroup | 0 |  |
| SPoleGroup | 1 |  |
| NPoleGroup | 2 |  |
| CaptureFitGroup | 3 |  |

## RadialHatchElementCenterLocation

*enum* · `{00000000-0000-0000-0000-000000000000}`

Defines the location of hatch ellipse center

| Name | Value | Description |
|---|---|---|
| igRadialHatchElementCenterUnknown | 0 |  |
| igRadialHatchElementCenterTopLeft | 1 | Hatch ellipse center at top-left corner of range box |
| igRadialHatchElementCenterTopMid | 2 | Hatch ellipse center at top-mid corner of range box |
| igRadialHatchElementCenterTopRight | 3 | Hatch ellipse center at top-right corner of range box |
| igRadialHatchElementCenterMidLeft | 4 | Hatch ellipse center at mid-left corner of range box |
| igRadialHatchElementCenterMidMid | 5 | Hatch ellipse center at mid-mid corner of range box |
| igRadialHatchElementCenterMidRight | 6 | Hatch ellipse center at mid-right corner of range box |
| igRadialHatchElementCenterBottomLeft | 7 | Hatch ellipse center at bottom-left corner of range box |
| igRadialHatchElementCenterBottomMid | 8 | Hatch ellipse center at bottom-mid corner of range box |
| igRadialHatchElementCenterBottomRight | 9 | Hatch ellipse center at bottom-right corner of range box |

## RevisionRuleType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| LastSavedType | 0 |  |
| LatestReleasedRevision | 1 |  |
| LatestRevision | 2 |  |
| ExternalBOM | 3 |  |
| VersionFromCache | 4 |  |

## RibbonBarControlSize

*enum* · `{00000000-0000-0000-0000-000000000000}`

The size of a control.

| Name | Value | Description |
|---|---|---|
| seRibbonBarControlSizeDefault | 0 | Solid Edge determines the size. |
| seRibbonBarControlSizeSmall | 1 | Small Icon. |
| seRibbonBarControlSizeLarge | 2 | Large Icon. |

## RibbonBarControlText

*enum* · `{00000000-0000-0000-0000-000000000000}`

The text style of a control.

| Name | Value | Description |
|---|---|---|
| seRibbonBarControlTextDefault | 0 | Solid Edge determines the text style. |
| seRibbonBarControlTextOn | 1 | The text is visible. |
| seRibbonBarControlTextOff | 2 | the text is hidden. |

## RibbonBarInsertMode

*enum* · `{00000000-0000-0000-0000-000000000000}`

Operation that is done on the item being inserted.

| Name | Value | Description |
|---|---|---|
| seRibbonBarInsertCopy | 0 | Insert will make a copy of the item. |
| seRibbonBarInsertMove | 1 | Insert will move the item. |
| seRibbonBarInsertCreate | 2 | Insert will create the item as a button. |
| seRibbonBarInsertCreateButton | 3 | Insert will create the item as a button. |
| seRibbonBarInsertCreatePopup | 4 | Insert will create the item as a popup. |
| seRibbonBarInsertCreateSplitButtonPopup | 5 | Insert will create the item as a split button popup. |

## RouteStatus

*enum* · `{00000000-0000-0000-0000-000000000000}`

Route Status Constants

| Name | Value | Description |
|---|---|---|
| igInvalidSlip | 0 | Document has an invalid routing slip |
| igRouteComplete | 1 | Document has been completely routed |
| igNotYetRouted | 2 | Document has not yet been routed |
| igRouteInProgress | 3 | Document routing is in progress |

## RouteType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Route Type Constants

| Name | Value | Description |
|---|---|---|
| igOneAfterAnother | 0 | Route to one recipient after another |
| igAllAtOnce | 1 | Route to all recipients at one time |

## SEColorTheme

*enum* · `{00000000-0000-0000-0000-000000000000}`

Color Theme

| Name | Value | Description |
|---|---|---|
| SEColorThemeLight | 0 | Light Color Theme |
| SEColorThemeMedium | 1 | Light Color Theme |
| SEColorThemeDark | 2 | Dark Color Theme |
| SEColorThemeFramed | 3 | Framed Color Theme |

## SEECOptions

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| SEEC_eUnknownOption | 0 |  |
| SEEC_SearchLimit | 1 |  |

## SELicenseCheck

*enum* · `{00000000-0000-0000-0000-000000000000}`

License Check

| Name | Value | Description |
|---|---|---|
| SELicenserConsume | 1 | License Consume |
| SELicenserReturn | 2 | License Return |
| SELicenserIsPresent | 3 | Is feature present in license file |

## SPServerType

*enum* · `{00000000-0000-0000-0000-000000000000}`

SharePoint ServerTypeConstants

| Name | Value | Description |
|---|---|---|
| SERVER_TYPE_NOT_SHAREPOINT | 0 | Not a SharePoint Server |
| SHAREPOINT_V1_SERVER | 1 | SharePoint V1 Server |
| SHAREPOINT_V2_SERVER | 2 | SharePoint V2 Server |
| SHAREPOINT_V3_SERVER | 3 | SharePoint V3 Server |
| SHAREPOINT_V4_SERVER | 4 | SharePoint 2010 Server |
| SHAREPOINT_V5_SERVER | 5 | SharePoint 2013 Server |

## SeAnalysisModeType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Analysis Mode Types

| Name | Value | Description |
|---|---|---|
| seAnalysisModeDefault | 0 | Default/propogated Analysis Mode |
| seAnalysisModeZebraStripeLinear | 1 | Linear Zebra Stripe Analysis Mode |
| seAnalysisModeZebraStripeSpherical | 2 | Spherical Zebra Stripe Analysis Mode |
| seAnalysisModeZebraStripeReflection | 3 | Reflection Zebra Stripe Analysis Mode |
| seAnalysisModeCurvatureColor | 4 | Curvature Color Analysis Mode |
| seAnalysisModeDraftAngle | 5 | Curvature Color Analysis Mode |

## SeAnalysisStateType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Analysis State Types

| Name | Value | Description |
|---|---|---|
| seAnalysisStateNone | 0 | No Analysis State |
| seAnalysisStateGlobal | 1 | Global Analysis State |
| seAnalysisStateLocal | 2 | Local Analysis State |

## SeAntiAliasLevel

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAntiAliasLevelNone | 0 |  |
| seAntiAliasLevelLow | 2 |  |
| seAntiAliasLevelMedium | 4 |  |
| seAntiAliasLevelHigh | 8 |  |

## SeBackgroundType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Background Types

| Name | Value | Description |
|---|---|---|
| seBackgroundTypeSolid | 0 | Solid Background Type |
| seBackgroundTypeGradient | 1 | Gradient Background Type |
| seBackgroundTypeImage | 2 | Image Background Type |
| seBackgroundTypeImageReference | 3 | Image Reference Background Type |
| seBackgroundTypeStaticEnvironment | 4 | Static Environment Background Type |
| seBackgroundTypeImmersiveEnvironment | 5 | Static Environment Background Type |

## SeBarPosition

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge CommandBar Positions

| Name | Value | Description |
|---|---|---|
| seBarTop | 1 | Command Bar Position - Top |
| seBarBottom | 2 | Command Bar Position - Bottom |
| seBarLeft | 3 | Command Bar Position - Left |
| seBarRight | 4 | Command Bar Position - Right |
| seBarFloating | 5 | Command Bar Position - Floating |

## SeBarType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge CommandBar Types

| Name | Value | Description |
|---|---|---|
| seBarTypeMenuBar | 1 | Menu Command Bar |
| seBarTypeNormal | 2 | Normal Command Bar |
| seBarTypePopup | 3 | Popup Command Bar |

## SeButtonState

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge Control Types

| Name | Value | Description |
|---|---|---|
| seButtonDown | 1 | Control Type - Button Down |
| seButtonMixed | 2 | Control Type - Button Mixed |
| seButtonUp | 3 | Control Type - Button Mixed |

## SeButtonStyle

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge Button Styles

| Name | Value | Description |
|---|---|---|
| seButtonAutomatic | 1 | Button Style - Automatic |
| seButtonCaption | 2 | Button Style - Caption |
| seButtonIcon | 3 | Button Style - Icon |
| seButtonIconAndCaption | 4 | Button Style - Icon and Caption |
| seButtonIconAndCaptionBelow | 5 |  |
| seCheckButton | 6 |  |
| seCheckButtonAndIcon | 7 |  |
| seRadioButton | 8 |  |
| seNoExitBackstageButton | 9 |  |

## SeConnectMode

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge AddIn Connect Modes

| Name | Value | Description |
|---|---|---|
| seConnectAtStartup | 1 |  |
| seConnectByUser | 2 |  |
| seConnectExternally | 3 |  |

## SeControlType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge Control Types

| Name | Value | Description |
|---|---|---|
| seControlPopup | 1 | Solid Edge Control Type - Popup |
| seControlButton | 2 | Solid Edge Control Type - Button |
| seControlSeparator | 3 |  |

## SeDisconnectMode

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge AddIn Disconnect Modes

| Name | Value | Description |
|---|---|---|
| seDisconnectAtShutdown | 1 | Disconnect at Shutdown |
| seDisconnectByUser | 2 | Disconnect by user |
| seDisconnectExternally | 3 | Disconnect externally |

## SeFeatureAddFlag

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge Model Recompute, feature add flags

| Name | Value | Description |
|---|---|---|
| seNew | 1 | Feature added |
| seUnSuppress | 2 | Feature unsuppressed |
| seUnSuppressUpTo | 3 | Features unsuppressed UpTo |
| seNewPatternItem | 4 | Feature added belongs to a Pattern |
| seUnSuppressPatternItem | 5 | Feature unsuppressed belongs to a Pattern |

## SeFeatureDeleteFlag

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge Model Recompute, feature delete flags

| Name | Value | Description |
|---|---|---|
| sePermanent | 1 | Feature deleted |
| seSuppress | 2 | Feature suppressed |
| seSuppressDownTo | 3 | Features suppressed DownTo |
| sePermanentPatternItem | 4 | Feature deleted belongs to a Pattern |
| seSuppressPatternItem | 5 | Feature suppressed belongs to a Pattern |

## SeFeatureModifyFlag

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge Model Recompute, feature modification flags

| Name | Value | Description |
|---|---|---|
| seSchemaChanged | 1 | Feature's schema changed |
| seDirectInputsChanged | 2 | Feature's direct inputs changed |
| seReordered | 3 | Feature re-ordered |

## SeGradientType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seGradientTypeHorizontal | 1 |  |
| seGradientTypeVertical | 2 |  |
| seGradientTypeDiagonalUp | 3 |  |
| seGradientTypeDiagonalDown | 4 |  |
| seGradientTypeSquareSpot | 5 |  |
| seGradientTypeCircularSpot | 6 |  |
| seGradientTypeCustom | 7 |  |

## SeHiddenLineMode

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seHiddenLineModeOff | 0 |  |
| seHiddenLineModeDim | 1 |  |
| seHiddenLineModeDashed | 2 |  |

## SeImageQualityType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge Image Quality Types

| Name | Value | Description |
|---|---|---|
| seImageQualityLow | 1 | Low quality JPG/TIFF Image |
| seImageQualityMedium | 2 | Medium quality JPG/TIFF Image |
| seImageQualityHigh | 3 | Medium quality JPG/TIFF Image |

## SeModifySketchFlag

*enum* · `{00000000-0000-0000-0000-000000000000}`

Sketch Recompute Event - Sketch Modification flags

| Name | Value | Description |
|---|---|---|
| seInsertEntity | 1 | Sketch Recompute Event - New entity added to Sketch |
| seRemoveEntity | 2 | Sketch Recompute Event - Sketch entity deleted |
| seModifyEntity | 3 | Sketch Recompute Event - Sketch entity modified |

## SeObjectType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge Object Types

| Name | Value | Description |
|---|---|---|
| seObjectNamedViews | 1 | NamedViews Object |
| seObjectViewStyles | 2 | ViewStyles Object |
| seObjectFaceStyles | 3 | FaceStyles Object |

## SeRenderFillMode

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seRenderFillSolid | 1 |  |
| seRenderFillBorder | 2 |  |
| seRenderFillSolidBorder | 3 |  |

## SeRenderMaterialGetMode

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seGetModeExisting | 0 |  |
| seGetModeCreateOnDemand | 1 |  |

## SeRenderMaterialSetMode

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seSetModeDetach | 0 |  |
| seSetModeAttach | 1 |  |
| seSetModeUpdate | 2 |  |
| seSetModeAttachAndUpdate | 3 |  |

## SeRenderModeType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge Render Mode Types

| Name | Value | Description |
|---|---|---|
| seRenderModeUndefined | 0 | Undefined Render Mode |
| seRenderModeWireframe | 1 | Wireframe Render Mode |
| seRenderModeWiremesh | 2 | Wiremesh Render Mode |
| seRenderModeOutline | 3 | Outline Render Mode |
| seRenderModeBoundary | 4 | Boundary Wireframe Mode |
| seRenderModeVHL | 6 | Vector Hidden Line Render Mode |
| seRenderModeSmooth | 8 | Smooth Shaded Render Mode |
| seRenderModeSmoothMesh | 9 | Smooth Shaded Render Mode with VHL Overlay |
| seRenderModeSmoothVHL | 10 | Smooth Shaded Render Mode with Mesh Overlay |
| seRenderModeSmoothBoundary | 11 | Smooth Shaded Render Mode with Boundary Overlay |
| seRenderModePhong | 81 | Phong Shaded Render Mode |
| seRenderModeRayTraced | 83 | Ray Traced Render Mode |

## SeRenderShadeMode

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seRenderShadeModeFlat | 1 |  |
| seRenderShadeModeSmooth | 2 |  |

## SeRenderShapeType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seRenderShapeSquare | 1 |  |
| seRenderShapeRound | 2 |  |

## SeRenderSpaceType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seRenderSpaceDevice | 0 |  |
| seRenderSpacePaper | 1 |  |
| seRenderSpaceWorld | 2 |  |

## SeSkyboxType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seSkyboxTypeSkybox | 0 |  |
| seSkyboxTypeSingleImage | 1 |  |
| seSkyboxTypeSpheremap | 2 |  |
| seSkyboxTypePanoramic | 3 |  |
| seSkyboxTypeUndefined | -1 |  |

## SectionViewExtentSide

*enum* · `{00000000-0000-0000-0000-000000000000}`

Extent side options.

| Name | Value | Description |
|---|---|---|
| igLeftExtent | 1 | Left extent side. |
| igRightExtent | 2 | Right extent side. |
| igFiniteSymmetricExtent | 3 | Finite symmetric extent side. |
| igInfiniteLeftExtent | 4 | Infinite left extent side. |
| igInfiniteRightExtent | 5 | Infinite right extent side. |
| igThroughAllExtent | 6 | Through all extent side. |

## SectionViewPlaneExtentTypeConstant

*enum* · `{00000000-0000-0000-0000-000000000000}`

Section View by Plane Extent type constants.

| Name | Value | Description |
|---|---|---|
| SectionViewPlaneExtentTypeConstant_Bounded | 1 | Section view by plane bounded extent type. |
| SectionViewPlaneExtentTypeConstant_UnBounded | 2 | Section view by plane unbounded extent type. |

## SectionViewPlaneType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Section View plane type.

| Name | Value | Description |
|---|---|---|
| igDynamic | 1 | Section View dynamic plane type. |
| igAssociative | 2 | Section View associative plane type. |

## SectionViewProfileSide

*enum* · `{00000000-0000-0000-0000-000000000000}`

Profile side options.

| Name | Value | Description |
|---|---|---|
| igLeftProfileSide | 1 | Left profile side. |
| igRightProfileSide | 2 | Right profile side. |
| igInsideProfileSide | 3 | Inside profile side. |
| igOutsideProfileSide | 4 | Outside profile side. |

## SensorDisplayTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Sensor Display Type constants

| Name | Value | Description |
|---|---|---|
| seSensorDisplayTypeInvalid | 0 | Invalid sensor display |
| seSensorDisplayTypeHorizontalRange | 1 | Sensor display - horizontal range |
| seSensorDisplayTypeTrueFalse | 2 | Sensor display - true/false |

## SensorOperatorConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Sensor Operator constants

| Name | Value | Description |
|---|---|---|
| seSensorOperatorInvalid | 0 | Invalid sensor operator |
| seSensorOperatorGreaterThan | 1 | Sensor operator - greater than |
| seSensorOperatorLessThan | 2 | Sensor operator - less than |
| seSensorOperatorEqualTo | 3 | Sensor operator - equal to |
| seSensorOperatorNotEqualTo | 4 | Sensor operator - not equal to |
| seSensorOperatorBetween | 5 | Sensor operator - between |
| seSensorOperatorNotBetween | 6 | Sensor operator - not between |

## SensorStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Sensor Status constants

| Name | Value | Description |
|---|---|---|
| seSensorStatusUpToDate | 0 | Sensor up to date |
| seSensorStatusOutOfDate | 1 | Sensor out of date |
| seSensorStatusInError | 2 | Sensor error |

## SensorTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Sensor Type constants

| Name | Value | Description |
|---|---|---|
| seSensorTypeInvalid | 0 | Invalid sensor |
| seSensorTypeVariable | 1 | Variable sensor |
| seSensorTypeMinimumDistance | 6 | Minimum Distance sensor |
| seSensorTypeUser | 7 | User defined sensor |

## SensorUpdateMechanismConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Sensor Update Mechanism constants

| Name | Value | Description |
|---|---|---|
| seSensorUpdateMechanismInvalid | 0 | Invalid sensor update mechanism |
| seSensorUpdateMechanismAutomatic | 1 | Automatic sensor update |
| seSensorUpdateMechanismManual | 2 | Manual sensor update |

## SheetMetalSensorFeatureTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seSheetMetalSensorFeatureTypeExteriorEdges | 0 |  |
| seSheetMetalSensorFeatureTypeInteriorEdges | 1 |  |
| seSheetMetalSensorFeatureTypeCutouts | 2 |  |
| seSheetMetalSensorFeatureTypeHoles | 3 |  |
| seSheetMetalSensorFeatureTypeDimples | 4 |  |
| seSheetMetalSensorFeatureTypeLouvers | 5 |  |
| seSheetMetalSensorFeatureTypeDrawnCutouts | 6 |  |
| seSheetMetalSensorFeatureTypeBeads | 7 |  |

## ShortCutMenuContextConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants for context of short-cut menu event

| Name | Value | Description |
|---|---|---|
| seShortCutForGraphicLocate | 1 | Short-cut menu event for located graphic object |
| seShortCutForView | 2 | Short-cut menu event for graphic view |
| seShortCutForFeaturePathFinder | 3 | Short-cut menu event for Feature PathFinder |
| seShortCutForFeaturePathFinderDocument | 4 | Short-cut menu event for Feature PathFinder Document |
| seShortCutNone | 5 | No short-cut menu event occurred - used in certain add-in OnCommand and OnCommandHelp events |
| seShortCutSimulationPathfinder | 6 | Short-cut menu event for Simulation PathFinder |
| seShortCutForPredictCommand | 7 | Short-cut menu event for predict command. |

## SolidEdgeCommandConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge Command Constants

| Name | Value | Description |
|---|---|---|
| seAssemblyPlacePartCommand | 32791 | Place Part command |
| sePartSelectCommand | 45000 | Part Select command |
| sePartInsertPartCommand | 40254 | Insert Part command |
| seSheetMetalSelectCommand | 45000 | SheetMetal Select command |
| seAssemblySelectCommand | 45000 | Select command |
| seDraftSelectCommand | 45000 | Draft Select command |
| seConvertCommand | 10452 |  |
| seRefreshViewCommand | 32876 | Refresh View Command |
| seSurfaceVisualCommand | 11129 | Surface Visual Command |

## StyleUnitsConstant

*enum* · `{00000000-0000-0000-0000-000000000000}`

Style Units Type constant

| Name | Value | Description |
|---|---|---|
| PAPER_STYLEUNITS | 11 | Paper StyleUnits Type |
| DESIGN_STYLEUNITS | 12 | Design StyleUnits Type |
| VIEW_STYLEUNITS | 13 | View StyleUnits Type |

## SurfaceAreaSensorAreaTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Sensor Surface Area Type - Positive / Negative

| Name | Value | Description |
|---|---|---|
| seSurfaceAreaSensorAreaTypeNeg | 0 | Sensor Surface Area - Negative Area |
| seSurfaceAreaSensorAreaTypePos | 1 | Sensor Surface Area - Positive Area |

## SurfaceAreaSensorSelectionTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Sensor Surface Area Selection Type - Face / Face Chain

| Name | Value | Description |
|---|---|---|
| seSurfaceAreaSensorSelectFace | 0 | Sensor Surface Area Selection Type - Face |
| seSurfaceAreaSensorSelectFaceChain | 1 | Sensor Surface Area Selection Type - Face Chain |

## SyncOption

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| SEECSyncAll | 0 |  |
| SEECSyncOne | 1 |  |

## TCESETypes

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| TCE_SEPart | 0 |  |
| TCE_SEAssembly | 1 |  |
| TCE_SEWeldment | 2 |  |
| TCE_SESheetmetal | 3 |  |
| TCE_SEDraft | 4 |  |

## TemplatesListType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Templates list type

| Name | Value | Description |
|---|---|---|
| eUnknownTemplateList | 0 |  |
| eStandardTemplateList | 1 | Standard template list |
| eUserTemplateList | 2 | User template list |
| eCustomTemplateList | 3 | Custom template list |

## TextStyleNumberJustificationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Number Justification

| Name | Value | Description |
|---|---|---|
| igLeftJustificationStyle | 0 | Text Number Justification Left |
| igCenterJustificationStyle | 1 | Text Number Justification Center |
| igRightJustificationStyle | 2 | Text Number Justification Right |

## UnitTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Unit Type Constants

| Name | Value | Description |
|---|---|---|
| igUnitDistance | 1 | Unit Type - Distance |
| igUnitAngle | 2 | Unit Type - Angle |
| igUnitMass | 3 | Unit Type - Mass |
| igUnitTime | 4 | Unit Type - Time |
| igUnitTemperature | 5 | Unit Type - Temperature |
| igUnitElectricCharge | 6 | Unit Type - Electrical Charge |
| igUnitLuminousIntensity | 7 | Unit Type - Luminous Intensity |
| igUnitAmountOfSubstance | 8 | Unit Type - Amount of Substance |
| igUnitSolidAngle | 9 | Unit Type - Solid Angle |
| igUnitAngularAcceleration | 10 | Unit Type - Angular Acceleration |
| igUnitAngularMomentum | 11 | Unit Type - Angular Momentum |
| igUnitAngularVelocity | 12 | Unit Type - Angular Velocity |
| igUnitArea | 13 | Unit Type - Area |
| igUnitBodyForce | 14 | Unit Type - Body Force |
| igUnitCoefficientOfThermalExpansion | 15 | Unit Type - Coefficient of Thermal Expansion |
| igUnitDensity | 16 | Unit Type - Density |
| igUnitElectricalCapacitance | 17 | Unit Type - Electrical Capacitance |
| igUnitElectricalConductance | 18 | Unit Type - Electrical Conductance |
| igUnitElectricalFieldStrength | 19 | Unit Type - Electrical Fieldf Strength |
| igUnitElectricalInductance | 20 | Unit Type - Electrical Inductance |
| igUnitElectricalPotential | 21 | Unit Type - Electrical Potential |
| igUnitElectricalResistance | 22 | Unit Type - Electrical Resistance |
| igUnitEnergy | 23 | Unit Type - Energy |
| igUnitEntropy | 24 | Unit Type - Entropy |
| igUnitFilmCoefficient | 25 | Unit Type - Film Coefficient |
| igUnitForce | 26 | Unit Type - Force |
| igUnitForcePerArea | 27 | Unit Type - Force Per Area |
| igUnitForcePerDistance | 28 | Unit Type - Force Per Distance |
| igUnitFrequency | 29 | Unit Type - Frequency |
| igUnitHeatCapacity | 30 | Unit Type - Heat Capacity |
| igUnitHeatFluxPerArea | 31 | Unit Type - Heat Flux Per Area |
| igUnitHeatFluxPerDistance | 32 | Unit Type - Heat Flux Per Distance |
| igUnitHeatSource | 33 | Unit Type - Heat Source |
| igUnitIlluminance | 34 | Unit Type - Illuminance |
| igUnitLinearAcceleration | 35 | Unit Type - Linear Acceleration |
| igUnitLinearPerAngular | 36 | Unit Type - Linear Per Angular |
| igUnitLinearVelocity | 37 | Unit Type - Linear Velocity |
| igUnitLuminousFlux | 38 | Unit Type - Luminous Flux |
| igUnitMagneticFieldStrength | 39 | Unit Type - Magnetic Field Strength |
| igUnitMagneticFlux | 40 | Unit Type - Magnetic Flux |
| igUnitMagneticFluxDensity | 41 | Unit Type - Magnetic Flux Density |
| igUnitMassFlowRate | 42 | Unit Type - Mass Flow Rate |
| igUnitMassMomentOfInertia | 43 | Unit Type - Mass Moment of Inertia |
| igUnitMassPerArea | 44 | Unit Type - Mass Per Area |
| igUnitMassPerLength | 45 | Unit Type - Mass Per Length |
| igUnitMomentum | 46 | Unit Type - Momentum |
| igUnitPerDistance | 47 | Unit Type - Per Distance |
| igUnitPower | 48 | Unit Type - Power |
| igUnitQuantityOfElectricity | 49 | Unit Type - Quantity of Electricity |
| igUnitRadiantIntensity | 50 | Unit Type - Radiant Intensity |
| igUnitRotationalStiffness | 51 | Unit Type - Rotation Stiffness |
| igUnitSecondMomentOfArea | 52 | Unit Type - Second Moment of Area |
| igUnitThermalConductivity | 53 | Unit Type - Thermal Conductivity |
| igUnitDynamicViscosity | 54 | Unit Type - Dynamic Viscosity |
| igUnitKinematicViscosity | 55 | Unit Type - Kinematic Viscosity |
| igUnitVolume | 56 | Unit Type - Volume |
| igUnitVolumeFlowRate | 57 | Unit Type - Volume Flow Rate |
| igUnitScalar | 58 | Unit Type - Scalar |
| igUnitTorque | 59 | Unit Type - Torque |
| igUnitEnergyDensity | 60 | Unit Type - EnergyDensity |
| igUnitPressure | 61 | Unit Type - Pressure |
| igUnitHeatGeneration | 62 | Unit Type - Heat Generation |
| igUnitTemperatureGradient | 63 | Unit Type - Temperature Gradient |

## UploadType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| DeepUploadType | 0 |  |
| ShallowUploadType | 1 |  |

## VariableLimitValueConstant

*enum* · `{00000000-0000-0000-0000-000000000000}`

Variable Limit Value to constants

| Name | Value | Description |
|---|---|---|
| igVariableLimitNone | 0 | No limit set to variable |
| igDiscreteList | 1 | Variable Limit Value to constant: Discreate List |
| igMinMaxLimit | 2 | Variable Limit Value to constant: Min/Max Limit |

## WorkflowAction

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| Initiate | 0 |  |
| Delegate | 1 |  |
| Accept | 2 |  |
| Reject | 3 |  |

## WorkflowType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| OneStepRelease | 0 |  |
| QuickRelease | 1 |  |

## eCPDMode

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| CPD_NEW_FILE | 1 |  |
| CPD_UPLOAD_FILE | 2 |  |
| CPD_SAVEAS_FILE | 3 |  |
| CPD_REVISE_FILE | 4 |  |

## eSaveAllOption

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| saveAll_Select | 1 |  |
| saveAll_SaveAll | 2 |  |
| saveAll_DiscardAll | 3 |  |
| saveAll_Cancel | 4 |  |

## seMovieFormatConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge Movie Formats

| Name | Value | Description |
|---|---|---|
| seMovieFormatAVI | 0 | AVI Movie Format |
| seMovieFormatWMV | 1 | WMV Movie Format |

## seMovieStandardResolutionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Solid Edge Standard Movie Resolutions

| Name | Value | Description |
|---|---|---|
| seMovieStandardResolutionNTSC | 0 | NTSC |
| seMovieStandardResolutionPAL | 1 | PAL |
| seMovieStandardResolutionHD | 2 | HD |
| seMovieStandardResolutionFullHD | 3 | FullHD |
| seMovieStandardResolutionCurrentView | 4 | Current View |

## seSharpenLevelConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Sharpen level

| Name | Value | Description |
|---|---|---|
| seSharpenDefault | 0 | Sharpen level default (2) |
| seSharpenCoarse | 1 | Sharpen level coarse (1) |
| seSharpenNormal | 2 | Sharpen level normal (2) |
| seSharpenFine | 3 | Sharpen level fine (3) |
| seSharpenExtraFine | 4 | Sharpen level super fine (5) |
| seSharpenSuperFine | 5 | Sharpen level extra fine (4) |
| seSharpenIncrement | 6 | Sharpent level nex |
| seSharpenDecrement | 7 | Sharpen level previous |
| seResharpen | 8 | Resharpen all levels |

## seSteeringWheelConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants to define input arguments to get/set methods on the Steering Wheel automation object

| Name | Value | Description |
|---|---|---|
| seSteeringWheelConstantsXAxis | 1 | Steering Wheel X-axis |
| seSteeringWheelConstantsYAxis | 2 | Steering Wheel Y-axis |
| seSteeringWheelConstantsZAxis | 3 | Steering Wheel Z-axis |

## seStyleTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Style types.

| Name | Value | Description |
|---|---|---|
| igDimensionStyle | 0 | Dimension style. |
| igDrawingViewStyle | 1 | Drawing view style. |
| igFillStyle | 2 | Fill style. |
| igHatchStyle | 3 | Hatch style. |
| igLineStyle | 4 | Line style. |
| igTableStyle | 5 | Table style. |
| igTextStyle | 6 | Text style. |

## seUnitsTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seUnitsType_DataBase | -730794371 |  |
| seUnitsType_Document | 1886781498 |  |

## seVariableTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seVariableType_Dimension | 1661573600 |  |
| seVariableType_UserDefined | 1560616706 |  |
| seVariableType_Simulation | 215773802 |  |
| seVariableType_Text | -170730141 |  |

