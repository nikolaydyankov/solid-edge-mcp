# SolidEdgeAssembly — enums

## AlternateAssemblyTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants that describe what type of Alternate Assembly the assembly document is

| Name | Value | Description |
|---|---|---|
| seAlternateAssemblyType_Family | 1 | The Alternate Assembly is a family of assemblies |
| seAlternateAssemblyType_AlternatePosition | 2 | The Alternate Assembly is an alternate position assembly |

## AssemblyBaseStylesConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAssemblyBaseStyle | 0 |  |
| seAssemblyConstructionStyle | 1 |  |
| seAssemblyThreadedCylindersStyle | 2 |  |
| seAssemblyCurveStyle | 3 |  |
| seAssemblyWeldBeadStyle | 4 |  |
| seAssemblySectionedFaceStyle | 5 |  |

## AssemblyComponentTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

AssemblyComponentType - flags

| Name | Value | Description |
|---|---|---|
| seAssemblyComponentTypeAll | 0 | Return all types of components |
| seAssemblyComponentTypeReference | 1 | Return only references |
| seAssemblyComponentTypeFramePart | 2 | Return only Frame parts |
| seAssemblyComponentTypeEndCapPart | 3 | Return only EndCaps parts |
| seAssemblyComponentTypePatterns | 4 | Return only Patterns |
| seAssemblyComponentTypePipe | 5 | Return only Pipes |
| seAssemblyComponentTypeBoltedConnection | 6 | Return only Fastener System Components |

## AssemblyCopyActionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAssemblyCopyActionInclude | 0 |  |
| seAssemblyCopyActionExclude | 1 |  |
| seAssemblyCopyActionPending | 2 |  |
| seAssemblyCopyActionMirror | 3 |  |
| seAssemblyCopyActionRotate | 4 |  |
| seAssemblyCopyActionDefault | 5 |  |

## AssemblyCopyComponentConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAssemblyCopyComponentsIncludeAll | 0 |  |
| seAssemblyCopyComponentsExcludeAll | 1 |  |
| seAssemblyCopyComponentsIncludeSpecified | 2 |  |
| seAssemblyCopyComponentsExcludeSpecified | 3 |  |

## AssemblyCopyStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAssemblyCopyStatusOK | 0 |  |
| seAssemblyCopyStatusOutOfDate | 1 |  |
| seAssemblyCopyStatusFrozen | 2 |  |
| seAssemblyCopyStatusPending | 3 |  |
| seAssemblyCopyStatusMirrorPlaneMissing | 4 |  |
| seAssemblyCopyStatusCoordinateSystemMissing | 5 |  |
| seAssemblyCopyStatusFailed | 6 |  |

## AssemblyCopyTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAssemblyCopyTypeDefault | 0 |  |
| seAssemblyCopyTypeMirror | 1 |  |
| seAssemblyCopyTypeMultiBodyPart | 2 |  |

## AssemblyFaceStyleOverrideConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Assembly face style override constants

| Name | Value | Description |
|---|---|---|
| UseNoneStyle | 0 | Use None Style |
| UsePartStyle | 1 | Use Part Style |
| UseValidStyle | 2 | Use Valid Style |

## AssemblyFamilyMemberPropertyConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAssemblyFamilyMemberPropertyDocumentNumber | 0 |  |
| seAssemblyFamilyMemberPropertyRevisionNumber | 1 |  |
| seAssemblyFamilyMemberPropertyProjectName | 2 |  |

## AssemblyFamilyMemberStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAssemblyFamilyMemberStatusUpToDate | 0 | Member is Up of date |
| seAssemblyFamilyMemberStatusNotPopulated | 1 | Member is not published |
| seAssemblyFamilyMemberStatusPopulatedAndOutOfDate | 2 | Member is Out of date |

## AssemblyFeaturePresenceConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Type of Assembly Feature present in the Assembly Document

| Name | Value | Description |
|---|---|---|
| AssemblyFeaturePresence_None | 0 | AssemblyFeaturePresence in the document: No Features |
| AssemblyFeaturePresence_Legacy | 1 | AssemblyFeaturePresence in the document: Legacy Features |
| AssemblyFeaturePresence_Enhanced | 2 | AssemblyFeaturePresence in the document: Enhanced Features |

## AssemblyFileOpenActivateChangedPartOptions

*enum* · `{00000000-0000-0000-0000-000000000000}`

Options for activating changed parts when opening assembly files

| Name | Value | Description |
|---|---|---|
| seAssemblyFileOpenActivateChangedPart_Prompt | 0 | Prompt before activating changed parts |
| seAssemblyFileOpenActivateChangedPart_Activate | 1 | Activate all changed parts |
| seAssemblyFileOpenActivateChangedPart_Inactivate | 1 | Do not activate changed parts |

## AssemblyFileOpenPartActivationOptions

*enum* · `{00000000-0000-0000-0000-000000000000}`

Options for activating parts when opening assembly files

| Name | Value | Description |
|---|---|---|
| seAssemblyFileOpenPartActivation_ActivateAll | 0 | Activate all parts |
| seAssemblyFileOpenPartActivation_InactivateAll | 1 | Inactivate all parts |
| seAssemblyFileOpenPartActivation_LastSaved | 2 | Determine activation based on last saved state |

## AssemblyFileOpenSimplificationOptions

*enum* · `{00000000-0000-0000-0000-000000000000}`

Options for using simplified parts/subassemblies when opening assembly files

| Name | Value | Description |
|---|---|---|
| seAssemblyFileOpenSimplification_AllSimplified | 0 | Use all simplified parts/subassemblies |
| seAssemblyFileOpenSimplification_AllDesigned | 1 | Use all designed parts/subassemblies |
| seAssemblyFileOpenSimplification_LastSaved | 2 | Determine simplification based on last saved state |

## AssemblyGlobalConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Assembly Global constants

| Name | Value | Description |
|---|---|---|
| seAssemblyGlobalTubeWallThickness | 1 |  |
| seAssemblyGlobalTubeBendRadius | 2 |  |
| seAssemblyGlobalTubeOuterDiameter | 3 |  |
| seAssemblyGlobalTubeMinimumFlatLength | 4 |  |
| seAssemblyGlobalTubeEndTreatmentOutsideDiameter | 5 |  |
| seAssemblyGlobalTubeEndTreatmentInsideDiameter | 6 |  |
| seAssemblyGlobalTubeEndTreatmentDepth | 7 |  |
| seAssemblyGlobalTubeEndTreatmentAngle | 8 |  |
| seAssemblyGlobalTubeEndTreatmentRadius | 9 |  |
| seAssemblyGlobalDefaultPartDensity | 10 |  |
| seAssemblyGlobalDefaultAccuracyForPartDensity | 11 |  |
| seAssemblyGlobalWireHarnessDefaultSlackCompensation | 12 |  |
| seAssemblyGlobalWireHarnessDefaultHoleClearance | 13 |  |
| seAssemblyGlobalWireHarnessDefaultBundleClearance | 14 |  |
| seAssemblyGlobalWireHarnessDefaultWireAdder | 15 |  |
| seAssemblyGlobalWireHarnessDefaultCableAdder | 16 |  |
| seAssemblyGlobalWireHarnessDefaultBundleAdder | 17 |  |
| seAssemblyGlobalUpdatePhysicalPropertiesOnSave | 18 |  |
| seAssemblyGlobalAutomaticUpdate | 19 |  |
| seAssemblyGlobalAdjustableAsm | 20 |  |
| seAssemblyGlobalAdjustableTubes | 21 |  |

## AssemblyPathfinderUpdateConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seUpdate | 1 |  |
| seRebuild | 2 |  |
| seSuspend | 3 |  |
| seResume | 4 |  |
| seExpandAll | 5 |  |
| seCollapse | 6 |  |

## AssemblyPatternTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants that describe what type of Assembly Pattern

| Name | Value | Description |
|---|---|---|
| seAssemblyPatternType | 1 | The Assembly Pattern is a regular assembly pattern |
| seAssemblyDuplicatePatternType | 2 | The Assembly Pattern is a duplicate pattern |
| seAssemblyPatternAlongCurveType | 3 | The Assembly Pattern is a pattern along curve |

## AssemblyReportTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAssemblyWireReportAtomic | 0 |  |
| seAssemblyWireReportExpanded | 1 |  |

## AssemblyWireHarnessReportTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAssemblyWireHarnessReportComponents | 1 |  |
| seAssemblyWireHarnessReportConnections | 2 |  |
| seAssemblyWireHarnessReportHBom | 3 |  |

## AutoExplodeSelectionTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Auto Explode Selection Type Constants

| Name | Value | Description |
|---|---|---|
| seTopLevelAssembly | 0 | Auto Explode Selection Type: Top Level Assembly |
| seSubassembly | 1 | Auto Explode Selection Type: Subassembly |

## AutoExplodeTechniqueConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Auto Explode Technique Constants

| Name | Value | Description |
|---|---|---|
| seBySubassemblyLevel | 0 | Auto Explode Technique: By Subassembly Level |
| seByIndividualPart | 1 | Auto Explode Technique: By Individual Part |

## CloneComponentOptions

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants that describe what type of Assembly Relationships

| Name | Value | Description |
|---|---|---|
| seRepairUnsatisfiedRelationships | 0 | Repair unsatisfied relationships |
| seDoNotCreateRelationships | 2 | Do not create relationships |
| seCreateGroundRelationships | 3 | Create Ground relationships |

## CloneMatchTypeOptions

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants that describes the matching criteria for clone finding.

| Name | Value | Description |
|---|---|---|
| CloneMatchTypeAutomatic | 0 | Automatic Match |
| CloneMatchTypeExact | 1 | Exact Match |

## ConfigurationTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seConfigurationType_Display | 0 |  |
| seConfigurationType_Explode | 1 |  |

## ConstraintReplacementConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seConstraintReplacementNone | 0 | No fixup is performed, any constraints that cannot be satisfied will remain failed. |
| seConstraintReplacementSuppress | 1 | Constraint fixup is performed, any constraints that cannot be satisfied will be suppressed. |
| seConstraintReplacementDelete | 2 | Constraint fixup is performed, any constraints that cannot be satisfied will be deleted. |

## CurveSegmentPathAdditionStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seCurveSegmentPathAdditionStatusSucceeded | 0 |  |
| seCurveSegmentPathAdditionStatusFailedUnknownReason | 1 |  |
| seCurveSegmentPathAdditionStatusFailedBreak | 2 |  |
| seCurveSegmentPathAdditionStatusFailedDuplicate | 3 |  |
| seCurveSegmentPathAdditionStatusFailedFork | 4 |  |
| seCurveSegmentPathAdditionStatusFailedIntersection | 5 |  |
| seCurveSegmentPathAdditionStatusFailedLoop | 6 |  |
| seCurveSegmentPathAdditionStatusFailedUnknownSegment | 7 |  |
| seCurveSegmentPathAdditionStatusFailedLength | 8 |  |

## CurveSegmentPathRemovalStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seCurveSegmentPathRemovalStatusSucceeded | 0 |  |
| seCurveSegmentPathRemovalStatusFailedUnknownReason | 1 |  |
| seCurveSegmentPathRemovalStatusFailedBreak | 2 |  |
| seCurveSegmentPathRemovalStatusFailedNotInPath | 3 |  |
| seCurveSegmentPathRemovalStatusFailedSingle | 4 |  |
| seCurveSegmentPathRemovalStatusFailedEmpty | 5 |  |

## CurveSegmentValidationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seCurveSegmentValidation_valid | 0 |  |
| seCurveSegmentValidation_break | 1 |  |
| seCurveSegmentValidation_angle | 2 |  |
| seCurveSegmentValidation_length | 4 |  |
| seCurveSegmentValidation_intersection | 8 |  |
| seCurveSegmentValidation_fork | 16 |  |
| seCurveSegmentValidation_duplicate_segment | 32 |  |
| seCurveSegmentValidation_loop | 64 |  |
| seCurveSegmentValidation_unknown_segment | 128 |  |
| seCurveSegmentValidation_unknown | 256 |  |
| seCurveSegmentValidation_empty | 512 |  |
| seCurveSegmentValidation_single_segment | 1024 |  |
| seCurveSegmentValidation_connectivity | 2048 |  |
| seCurveSegmentValidation_calculation | 4096 |  |
| seCurveSegmentValidation_status | 8192 |  |

## CurveSegmentWhichKeypointsConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seCurveSegmentWhichKeypoints_mid_points | 1 |  |
| seCurveSegmentWhichKeypoints_end_points | 2 |  |
| seCurveSegmentWhichKeypoints_all_points | 3 |  |

## DragComponentAnalysisOptionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Drag Component Analysis Option Constants

| Name | Value | Description |
|---|---|---|
| seNoAnalysis | 0 | Analysis Option - No Analysis |
| seDetectCollisions | 1 | Analysis Option - Detect Collisions |

## DragComponentCollisionOptionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Drag Component Collision Option Constants

| Name | Value | Description |
|---|---|---|
| seDetectCollisionsEncounteredBySelectedPartOrSubassemblyOnly | 0 | Collision Option - Detect Collisions Encountered By Selected PartSubassembly Only |
| seDetectCollisionsAmongAllAnalyzedPartsOrSubassemblies | 1 | Collision Option - Detect Collisions Among All Analyzed PartsSubassemblies |

## EndCapTreatmentConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

End Cap Treatment Constants

| Name | Value | Description |
|---|---|---|
| NoCornerTreatment | 0 | No Corner Treatment |
| ApplyChamfer | 1 | Apply Chamfer |
| ApplyFillet | 2 | Apply Fillet |

## EndCapTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

End Cap Type Constants

| Name | Value | Description |
|---|---|---|
| Inward | 0 | Inward |
| Outward | 1 | Outward |

## HarnessSaveAsEcadStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Harness Save As ECAD Status Constants

| Name | Value | Description |
|---|---|---|
| seHarnessSaveAsEcadStatus_Success | 0 | The input documents for the ECAD system have been successfully generated. |
| seHarnessSaveAsEcadStatus_Failed | 1 | The Save As ECAD operation has failed. |
| seHarnessSaveAsEcadStatus_FailedBadArgs | 2 | The Save As ECAD operation has failed.  The SaveAsEcad api argument list is invalid. |
| seHarnessSaveAsEcadStatus_FailedNoComps | 3 | This harness contains no components.  A component document will not be created. |
| seHarnessSaveAsEcadStatus_FailedNoConns | 4 | This harness contains no connections.  A connection document will not be created. |
| seHarnessSaveAsEcadStatus_FailedDupComps | 5 | This harness contains duplicate components.  The component and connection document will not be created. |
| seHarnessSaveAsEcadStatus_FailedDupConns | 6 | This harness contains duplicate connections.  A connection document will not be created. |
| seHarnessSaveAsEcadStatus_FailedComps | 7 | The Save As ECAD operation has failed.  A component document will not be created. |
| seHarnessSaveAsEcadStatus_FailedConns | 8 | The Save As ECAD operation has failed.  A connection document will not be created. |
| seHarnessSaveAsEcadStatus_FailedBoth | 9 | The Save As ECAD operation has failed. The component and connection document will not be created. |
| seHarnessSaveAsEcadStatus_FailedBadConfig | 10 | The Save As ECAD operation has failed.  The document format is invalid. |

## HarnessTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seHarnessType_Wire | 1 |  |
| seHarnessType_Cable | 2 |  |
| seHarnessType_Bundle | 3 |  |
| seHarnessType_Wires | 4 |  |
| seHarnessType_Cables | 5 |  |
| seHarnessType_Bundles | 6 |  |
| seHarnessType_Splice | 7 |  |
| seHarnessType_Splices | 8 |  |

## InterferenceStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Interference Status constants

| Name | Value | Description |
|---|---|---|
| seInterferenceStatusNoInterference | 1 | No interference |
| seInterferenceStatusConfirmedInterference | 2 | Confirmed interference |
| seInterferenceStatusProbableInterference | 3 | Probable interference, but not confirmed |
| seInterferenceStatusConfirmedAndProbableInterference | 4 | At least one interference found, but not confirmed AND at least one interference found and confirmed |
| seInterferenceStatusIncompleteAnalysis | 5 | Analysis was not completed |

## InternalComponentTypeConstant

*enum* · `{00000000-0000-0000-0000-000000000000}`

Internal Component type constants

| Name | Value | Description |
|---|---|---|
| InternalComponentTypeConstant_Unknown | 0 | Unknown Internal Component type |
| InternalComponentTypeConstant_Part | 1 | Part Internal Component type |
| InternalComponentTypeConstant_Assembly | 2 | Assembly Internal Component Type |
| InternalComponentTypeConstant_SheetMetal | 3 | Sheet Metal Internal Component Type |

## ItemNumberModeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seItemNumber_None | 0 |  |
| seItemNumber_Toplevel | 1 |  |
| seItemNumber_Atomic | 2 |  |
| seItemNumber_Exploded | 3 |  |
| seItemNumber_LevelBased | 4 |  |

## MoveMultipleMoveTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seMoveMultipleMove | 1 |  |
| seMoveMultipleCopy | 2 |  |

## MoveMultipleRelationshipConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seMoveMultipleMaintainInternalRelationships | 1 |  |
| seMoveMultipleDropInternalRelationships | 2 |  |
| seMoveMultipleDropInternalRelationshipsAndGround | 3 |  |

## OccurrenceSectionedFacetDataConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Sectioned facet data constants

| Name | Value | Description |
|---|---|---|
| seOccurrenceSectionedFacetDataPresent | 0 | Reference is sectioned and sectioned facet data is present |
| seOccurrenceSectionedFacetDataNotPresent | 1 | Reference is sectioned and sectioned facet data is not present; sectioning consumed the reference. |
| seOccurrenceNotSectioned | 2 | Reference is not sectioned |

## OccurrenceStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Assembly Occurrence Status Constants

| Name | Value | Description |
|---|---|---|
| seOccurrenceStatusWellDefined | 1 | Assembly Occurrence Status Well Defined |
| seOccurrenceStatusFixed | 2 | Assembly Occurrence Status Fixed |
| seOccurrenceStatusUnderDefined | 4 | Assembly Occurrence Status Under Defined |
| seOccurrenceStatusOverDefined | 32776 | Assembly Occurrence Status Over Defined |
| seOccurrenceStatusNotConsistent | 32784 | Assembly Occurrence Status Not Consistent |
| seOccurrenceStatusNotChanged | 32800 | Assembly Occurrence Status Not Changed |
| seOccurrenceStatusNonAlgebraic | 32832 | Assembly Occurrence Status Non Algebraic |
| seOccurrenceStatusUnknown | 32896 | Assembly Occurrence Status Unknown |

## PartStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Assembly Part Status Constants

| Name | Value | Description |
|---|---|---|
| igPartStatusWellDefined | 1 | Assembly Part Status Well Defined |
| igPartStatusFixed | 2 | Assembly Part Status Fixed |
| igPartStatusUnderDefined | 4 | Assembly Part Status Under Defined |
| igPartStatusOverDefined | 32776 | Assembly Part Status Over Defined |
| igPartStatusNotConsistent | 32784 | Assembly Part Status Not Consistent |
| igPartStatusNotChanged | 32800 | Assembly Part Status Not Changed |
| igPartStatusNonAlgebraic | 32832 | Assembly Part Status Non Algebraic |
| igPartStatusUnknown | 32896 | Assembly Part Status Unknown |

## PatternOffsetTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Pattern Offset Type Constants

| Name | Value | Description |
|---|---|---|
| sePatternFitOffset | 0 | Fit Offset |
| sePatternFillOffset | 1 | Fill Offset |
| sePatternFixedOffset | 2 | Fixed Offset |
| sePatternChordLengthOffset | 3 | Chord Length Offset |

## PipeFittingEndTreatmentConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| sePipeFittingEndTreatmentNone | 0 |  |
| sePipeFittingEndTreatmentSocketWeld | 1 |  |
| sePipeFittingEndTreatmentButtWeld | 2 |  |
| sePipeFittingEndTreatmentFlange | 3 |  |
| sePipeFittingEndTreatmentThread | 4 |  |
| sePipeFittingEndTreatmentPipePenetration | 5 |  |

## PipeFittingTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| sePipeFittingTypeNone | 0 |  |
| sePipeFittingTypeElbow | 1 |  |
| sePipeFittingTypeY | 2 |  |
| sePipeFittingTypeTee | 3 |  |
| sePipeFittingTypeCoupling | 4 |  |
| sePipeFittingTypeReducer | 5 |  |
| sePipeFittingTypeCross | 6 |  |
| sePipeFittingTypePlug | 7 |  |
| sePipeFittingTypeCompanionFlange | 8 |  |
| sePipeFittingTypeReturn180 | 9 |  |

## QueryConditionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seQueryConditionContains | 0 |  |
| seQueryConditionIs | 1 |  |
| seQueryConditionIsNot | 2 |  |

## QueryPropertyConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seQueryPropertyName | 0 |  |
| seQueryPropertyTitle | 1 |  |
| seQueryPropertySubject | 2 |  |
| seQueryPropertyAuthor | 3 |  |
| seQueryPropertyManager | 4 |  |
| seQueryPropertyCompany | 5 |  |
| seQueryPropertyCategory | 6 |  |
| seQueryPropertyKeywords | 7 |  |
| seQueryPropertyComments | 8 |  |
| seQueryPropertyDocumentNumber | 9 |  |
| seQueryPropertyRevisionNumber | 10 |  |
| seQueryPropertyProject | 11 |  |
| seQueryPropertyMaterial | 12 |  |
| seQueryPropertyStatus | 13 |  |
| seQueryPropertyReference | 14 |  |
| seQueryPropertyCustom | 15 |  |
| seQueryPropertyCustomOccurrence | 16 |  |

## QueryScopeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seQueryScopeAllParts | 0 |  |
| seQueryScopeShownParts | 1 |  |
| seQueryScopeHiddenParts | 2 |  |
| seQueryScopeSelectedParts | 3 |  |

## Relation3dDetailedStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Assembly Relation3d Detailed Status Constants

| Name | Value | Description |
|---|---|---|
| igRelation3dDetailedStatusUnknown | 0 | Assembly Relation3d Detailed Status Unknown |
| igRelation3dDetailedStatusSolved | 1 | Assembly Relation3d Detailed Status Solved |
| igRelation3dDetailedStatusSuppressed | 2 | Assembly Relation3d Detailed Status Suppressed |
| igRelation3dDetailedStatusBetweenSetMembers | 3 | Assembly Relation3d Detailed Status Between Set Members |
| igRelation3dDetailedStatusBetweenFixed | 4 | Assembly Relation3d Detailed Status Between Fixed |
| igRelation3dDetailedStatusUnsatisfied | 5 | Assembly Relation3d Detailed Status Unsatisfied |
| igRelation3dDetailedStatusMissingGeometry | 6 | Assembly Relation3d Detailed Status Missing Geometry |

## Relation3dGearRatioTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igRelation3dGearRatioTypeNumberOfTurns | 0 |  |
| igRelation3dGearRatioTypeNumberOfTeeth | 1 |  |

## Relation3dGearTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igRelation3dGearTypeRotaryRotary | 0 |  |
| igRelation3dGearTypeRotaryLinear | 1 |  |
| igRelation3dGearTypeLinearLinear | 2 |  |

## Relation3dGeometryConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Assembly Relation3d Geometry Constants

| Name | Value | Description |
|---|---|---|
| igRelation3dGeometryPlane | 1 | Assembly Relation3d Geometry Plane |
| igRelation3dGeometryLine | 2 | Assembly Relation3d Geometry Line |
| igRelation3dGeometryPoint | 3 | Assembly Relation3d Geometry Point |
| igRelation3dStartPoint | 4 | Assembly Relation3d Start Point |
| igRelation3dMidPoint | 5 | Assembly Relation3d Mid Point |
| igRelation3dEndPoint | 6 | Assembly Relation3d End Point |
| igRelation3dCenterPoint | 7 | Assembly Relation3d Center Point |
| igRelation3dPointUnknown | 8 | Assembly Relation3d Point Unknown |
| igRelation3dGeometrySphere | 9 | Assembly Relation3d Geometry Sphere |
| igRelation3dGeometryCone | 10 | Assembly Relation3d Geometry Cone |
| igRelation3dGeometrySurface | 11 | Assembly Relation3d Geometry Surface |
| igRelation3dGeometrySweepSurface | 12 | Assembly Relation3d Geometry Sweep Surface |

## Relation3dOrientationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igRelation3dOrientationNotspecified | 0 |  |
| igRelation3dOrientationAlign | 1 |  |
| igRelation3dOrientationAntialign | 2 |  |

## Relation3dStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Assembly Relation3d Status Constants

| Name | Value | Description |
|---|---|---|
| igRelation3dStatusUnsolved | 0 | Assembly Relation3d Status Unsolved |
| igRelation3dStatusSolved | 1 | Assembly Relation3d Status Solved |

## SaveAsHarnessFileFormats

*enum* · `{00000000-0000-0000-0000-000000000000}`

Save As Harness File Formats

| Name | Value | Description |
|---|---|---|
| HarnessFileFormatHX2ML | 0 | The Harness will be saved using HX2ML file format. |
| HarnessFileFormatDSI | 1 | The Harness will be saved using DSI file format. |
| HarnessFileFormatX2ML | 2 | The Harness will be saved using X2ML file format. |

## SaveAsHarnessTopologyStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Save As Harness Topology Status Constants

| Name | Value | Description |
|---|---|---|
| seSaveAsHarnessTopologyStatus_Success | 0 | The input documents for the Harness Topology have been successfully generated. |
| seSaveAsHarnessTopologyStatus_FailedBadArgs | 1 | The Save As Harness Topology operation has failed.  The SaveAsHarnessTopology api argument is invalid. |

## SegmentRelation3dDirectionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seSegmentRelation3dDirectionParallel | 0 |  |
| seSegmentRelation3dDirectionPerpendicular | 1 |  |
| seSegmentRelation3dDirectionCoincident | 2 |  |

## SegmentRelation3dDistanceConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seSegmentRelation3dDistanceNormal | 0 |  |
| seSegmentRelation3dDistanceReverse | 1 |  |
| seSegmentRelation3dDistanceTrueLength | 2 |  |

## SegmentRelation3dGeometryConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seSegmentRelation3dStartPoint | 1 |  |
| seSegmentRelation3dEndPoint | 2 |  |
| seSegmentRelation3dUnbounded | 3 |  |
| seSegmentRelation3dArcCenter | 4 |  |
| seSegmentRelation3dEllipseCenter | 5 |  |
| seSegmentRelation3dLineStartPoint | 6 |  |
| seSegmentRelation3dLineEndPoint | 7 |  |
| seSegmentRelation3dRefPlane | 8 |  |
| seSegmentRelation3dArc | 9 |  |

## SegmentRelation3dStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seSegmentRelation3dStatusUnsolved | 0 |  |
| seSegmentRelation3dStatusSolved | 1 |  |

## SimplifiedAssemblyMode

*enum* · `{00000000-0000-0000-0000-000000000000}`

Defines the whether the particular document has modeled or visible simplification

| Name | Value | Description |
|---|---|---|
| seSimplifiedAssemblyModeUnknown | 0 | Unknown representation of simplified assembly |
| seSimplifiedAssemblyModeModeled | 1 | Modeled Simplified Assembly |
| seSimplifiedAssemblyModeVisibleFaces | 2 | Visible Faces Simplified Assembly |

## StructuralFrameEndConditionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seMiter | 0 |  |
| seButt1 | 1 |  |
| seButt2 | 2 |  |
| seNone | 3 |  |
| seRadius | 4 |  |
| seExtend | 5 |  |
| seMiterXY | 6 |  |
| seMiterYZ | 7 |  |
| seMiterXZ | 8 |  |
| seButtX | 9 |  |
| seButtY | 10 |  |
| seButtZ | 11 |  |

## StructuralFrameExtendTrimPositionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Frame Extend Trim Positions Constants

| Name | Value | Description |
|---|---|---|
| startPosition | 0 | Start Position |
| endPosition | 1 | End Position |

## TubePropertyPidConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seTubePropertyPid_TubeBendRadius | 1508 |  |
| seTubePropertyPid_TubeOuterDiameter | 1509 |  |
| seTubePropertyPid_TubeMinimumFlatLength | 1510 |  |
| seTubePropertyPid_TubeWallThickness | 1511 |  |
| seTubePropertyPid_TubeFlatLength | 1512 |  |
| seTubePropertyPid_TubeAreaInsideDiameter | 1513 |  |
| seTubePropertyPid_TubeVolumeInsideDiameter | 1514 |  |
| seTubePropertyPid_TubeEndTreatmentTypeEnd1 | 1515 |  |
| seTubePropertyPid_TubeEndTreatmentTypeEnd2 | 1516 |  |

## TubeSegmentAdditionStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seTubeSegmentAdditionStatusSucceeded | 1 |  |
| seTubeSegmentAdditionStatusFailedSplit | 2 |  |
| seTubeSegmentAdditionStatusFailedDisjoint | 3 |  |
| seTubeSegmentAdditionStatusFailedUnknownReason | 4 |  |

## TubeSegmentRemovalStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seTubeSegmentRemovalStatusSucceeded | 1 |  |
| seTubeSegmentRemovalStatusFailedNotPartOfTube | 2 |  |
| seTubeSegmentRemovalStatusFailedDueToDisjoint | 3 |  |
| seTubeSegmentRemovalStatusFailedUnknownReason | 4 |  |

## UpdateStructureCacheConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seUseOpenDocuments | 1 |  |
| seWalkFilesOnDisk | 2 |  |

## VirtualComponentPublishConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seVCPublishOn_FrontView | 1 |  |
| seVCPublishOn_TopView | 2 |  |
| seVCPublishOn_RightView | 3 |  |
| seVCPublishOn_SketchView | 4 |  |

## VirtualComponentStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seVCStatus_Success | 1 |  |
| seVCStatus_Fail | 2 |  |
| seVCStatus_AddUnManagedToManaged | 3 |  |
| seVCStatus_AddManagedToUnManaged | 4 |  |
| seVCStatus_ReplaceConflictWithVirtualComponent | 5 |  |
| seVCStatus_SourceFileNotFound | 6 |  |
| seVCStatus_NameConflictWithVirtualComponent | 7 |  |
| seVCStatus_NameConflictWithPreDefinedComponent | 8 |  |
| seVCStatus_DuplicateNameConflictWithVirtualComponent | 9 |  |
| seVCStatus_CannotAddToComponent | 10 |  |
| seVCStatus_ComponentSketchMissing | 11 |  |

## VirtualComponentTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seVirtualComponentType_Unknown | 1 |  |
| seVirtualComponentType_Assembly | 2 |  |
| seVirtualComponentType_Part | 3 |  |
| seVirtualComponentType_Sheetmetal | 4 |  |

## VisibilityBasedSimplifiedAssemblyCopyType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Defines the whether faces or bodies are copied to the simplified assembly representation after visibility processing

| Name | Value | Description |
|---|---|---|
| seVisibilityBasedSimplifiedAssemblyCopyTypeFaces | 0 | Visible faces are copied to the simplified assembly representation |
| seVisibilityBasedSimplifiedAssemblyCopyTypeBodies | 1 | Complete body of visible faces are copied to the simplified assembly representation |

## WirePathConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seSingleWirePath | 0 |  |
| seCableWirePathMaster | 1 |  |
| seCableWirePathMember | 2 |  |

## WirePathConstantsEx

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seSingleWirePathEx | 0 |  |
| seCableWirePathSource | 1 |  |
| seCableWirePathMemberEx | 2 |  |

## seAssemblyBodyTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAssemblyBodyType_WeldBeadBody | 1 |  |
| seAssemblyBodyType_HarnessBody | 2 |  |
| seAssemblyBodyType_GenericAssemblyBody | 3 |  |

