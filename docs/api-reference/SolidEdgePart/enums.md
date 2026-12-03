# SolidEdgePart — enums

## AddBodyTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igPartType | 1 |  |
| igSheetMetalType | 2 |  |
| igSubdivisionType | 3 |  |
| igSubdivisionControlCageType | 4 |  |
| igConstructionPartType | 5 |  |
| igConstructionSheetMetalType | 6 |  |
| igConstructionSubdivisionType | 7 |  |

## AlignBodyFaceType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Body Face Type of Bounding Box

| Name | Value | Description |
|---|---|---|
| seAlignBodyFaceTypeFront | 0 | Bounding Box Face Type - Front Face |
| seAlignBodyFaceTypeBack | 1 | Bounding Box Face Type - Back Face |
| seAlignBodyFaceTypeTop | 2 | Bounding Box Face Type - Top Face |
| seAlignBodyFaceTypeBottom | 3 | Bounding Box Face Type - Bottom Face |
| seAlignBodyFaceTypeLeft | 4 | Bounding Box Face Type - Left Face |
| seAlignBodyFaceTypeRight | 5 | Bounding Box Face Type - Right Face |

## AlignBodyPointTypeOnFace

*enum* · `{00000000-0000-0000-0000-000000000000}`

Point Type on Bounding Box Face

| Name | Value | Description |
|---|---|---|
| seAlignBodyPointTypeOnFaceLeftBottom | 0 | Point Type - Left Bottom |
| seAlignBodyPointTypeOnFaceLeftMiddle | 1 | Point Type - Left Middle |
| seAlignBodyPointTypeOnFaceLeftTop | 2 | Point Type - Left Top |
| seAlignBodyPointTypeOnFaceCenterBottom | 3 | Point Type - Center Bottom |
| seAlignBodyPointTypeOnFaceCenterMiddle | 4 | Point Type - Center Middle |
| seAlignBodyPointTypeOnFaceCenterTop | 5 | Point Type - Center Top |
| seAlignBodyPointTypeOnFaceRightBottom | 6 | Point Type - Right Bottom |
| seAlignBodyPointTypeOnFaceRightMiddle | 7 | Point Type - Right Middle |
| seAlignBodyPointTypeOnFaceRightTop | 8 | Point Type - Right Top |

## AssemblyWeldmentOccurrencesOptionsConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seIncludeAllOccurrences | 1 |  |
| seIncludeInputOccurrences | 2 |  |
| seExcludeInputOccurrences | 3 |  |

## AttachedStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seStatusOK | 0 | Attached Status OK |
| seStatusMissingPropertyObject | 1 | Attached Status Missing Property Object |
| seStatusMissingPropertyTable | 2 | Attached Status Missing Property Table |
| seStatusMissingAttachedEntites | 3 | Attached Status Missing Attached Entities |
| seStatusDuplicateProperties | 4 | Attached Status Duplicate Properties found on one or more entities. |
| seStatusPropertyUpdateFailed | 5 | Attached Status Property Update Failed |
| seStatusSickAttachedEntities | 6 | Attached Status Sick Attached Entities |
| seAttachmentStatusUnknown | 7 | Attached Status Unknown |

## BendCalculationMethodConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Bend Calculation Method Constants

| Name | Value | Description |
|---|---|---|
| BendCalculationMethodNeutralFactor | 0 | Bend Calculation Method Constants : NeutralFactor |
| BendCalculationMethodBendDeduction | 1 | Bend Calculation Method Constants: BendDeduction |
| BendCalculationMethodBendAllowance | 2 | Bend Calculation Method Constants: BendAllowance |

## BendDirectionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seBendDirectionUnknown | 0 |  |
| seBendDirectionUp | 1 |  |
| seBendDirectionDown | 2 |  |

## BendFeatureConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Bend Feature Constants

| Name | Value | Description |
|---|---|---|
| seBendOnlyCornerRelief | 1 |  |
| seBendAndFaceCornerRelief | 2 |  |
| seBendExtendMoldlines | 3 |  |
| seBendNoExtendMoldines | 4 |  |
| seBendMoveRight | 5 |  |
| seBendMoveLeft | 6 |  |
| seBendNormal | 7 |  |
| seBendReverseNormal | 8 |  |
| seBendParamNFT | 9 |  |
| seBendParamEqn | 10 |  |
| seBendPZLInside | 11 |  |
| seBendPZLOutside | 12 |  |
| seBendPZLLeft | 13 |  |
| seBendPZLRight | 14 |  |
| seBendPZLSymmetric | 15 |  |
| seBendReliefRectangular | 16 |  |
| seBendReliefFillet | 17 |  |
| seBendStateFlat | 18 |  |
| seBendStateBent | 19 |  |
| seBendAndFaceChainRelief | 20 |  |

## BlendShapeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igBlendShapeConstantRadius | 1 |  |
| igBlendShapeConstantWidth | 2 |  |
| igBlendShapeChamfer | 3 |  |
| igBlendShapeRatioChamfer | 4 |  |
| igBlendShapeConic | 5 |  |
| igBlendShapeG2Continuous | 6 |  |

## BlockLabelOriginLocationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igBlockLabelTopLeft | 0 |  |
| igBlockLabelTopCenter | 1 |  |
| igBlockLabelTopRight | 2 |  |
| igBlockLabelMiddleLeft | 3 |  |
| igBlockLabelMiddleCenter | 4 |  |
| igBlockLabelMiddleRight | 5 |  |
| igBlockLabelBottomLeft | 6 |  |
| igBlockLabelBottomCenter | 7 |  |
| igBlockLabelBottomRight | 8 |  |
| igBlockLabelUnderLeft | 9 |  |
| igBlockLabelUnderCenter | 10 |  |
| igBlockLabelUnderRight | 11 |  |

## BooleanFeatureConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Boolean Feature Constants

| Name | Value | Description |
|---|---|---|
| seBooleanIntersect | 1 |  |
| seBooleanSubtract | 2 |  |
| seBooleanUnite | 3 |  |
| seBooleanPlaneFront | 4 |  |
| seBooleanPlaneBack | 5 |  |

## CageOffsetTypes

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| CageOffsetTypeTip | 1 |  |
| CageOffsetTypeLift | 2 |  |

## CleanProfileOptions

*enum* · `{00000000-0000-0000-0000-000000000000}`

The options available for cleaning profiles.

| Name | Value | Description |
|---|---|---|
| igCleanProfileDelete | 1 | Delete cleaned geometries. |
| igCleanProfileMove | 2 | Move cleaned geometries to an existing layer. |

## CloseCornerFeatureConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Close Corner Feature Constants

| Name | Value | Description |
|---|---|---|
| seCloseCornerCloseFaces | 1 | Close Corner Feature - Close Faces |
| seCloseCornerOverlapFaces | 2 | Close Corner Feature - Overlap Faces |
| seCloseCornerTreatmentOff | 3 | Close Corner Feature - Treatment Off |
| seCloseCornerTreatmentIntersect | 4 | Close Corner Feature - Treatment Intersect |
| seCloseCornerTreatmentCircularCutout | 5 | Close Corner Feature - Circular Cutout |
| seCloseCornerTreatmentUCutout | 6 | Close Corner Feature - U-Shaped Cutout |
| seCloseCornerTreatmentVCutout | 7 | Close Corner Feature - V-Shaped Cutout |
| seCloseCornerTreatmentSquareCutout | 8 | Close Corner Feature - Square Cutout |
| seCloseCornerTreatmentMiter | 9 | Close Corner Feature - Miter |

## ConstraintTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igRelationConcentric | 1 |  |
| igRelationCoincident | 2 |  |
| igRelationParallel | 3 |  |
| igRelationPerpendicular | 4 |  |
| igRelationTangent | 5 |  |
| igRelationRigid | 6 |  |
| igRelationFixed | 7 |  |
| igRelationOffset | 8 |  |

## CoordinateSystemFeatureConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Coordinate System Feature Constants

| Name | Value | Description |
|---|---|---|
| seCoordSysXAxis | 1 | Coordinate System Feature - X Axis |
| seCoordSysYAxis | 2 | Coordinate System Feature - Y Axis |
| seCoordSysZAxis | 3 | Coordinate System Feature - Z Axis |
| seCoordSysXYPlane | 4 | Coordinate System Feature - XY Plane |
| seCoordSysYZPlane | 5 | Coordinate System Feature - YZ Plane |
| seCoordSysZXPlane | 6 | Coordinate System Feature - ZX Plane |

## CoordinateSystemOffsetTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Coordinate System Offset type Constants

| Name | Value | Description |
|---|---|---|
| seCoordSysOffsetGlobal | 1 | Coordinate System offset applied about global coordinates |
| seCoordSysOffsetRelative | 2 | Coordinate System offset applied about specified Coordinate System |

## CoordinateSystemRotationTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Coordinate System Rotation Type Constants

| Name | Value | Description |
|---|---|---|
| seCoordSysRotateAboutSelf | 1 | Coordinate System Rotation applied about itself |
| seCoordSysRotateAboutParent | 2 | Coordinate System Rotation applied about parent |

## CoordinateSystemTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Coordinate System Type Constants

| Name | Value | Description |
|---|---|---|
| seCoordSysGeometryBased | 1 | Coordinate System Defined based on other geometric entities |
| seCoordSysNonGeometryBased | 2 | Coordinate System defined by values |
| seCoordSysNonGeometricRelativeTo | 3 | Coordinate System is defined RelativeTo other Coordinate System |

## CopySurfaceExternalBoundaryConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Copy surface external boundary options.

| Name | Value | Description |
|---|---|---|
| igCopySurfaceRemoveExternalBoundaries | 1 | Copy surface option to remove extenal boundaries. |
| igCopySurfaceCopyExternalBoundaries | 2 | Copy surface option to copy external boundaries. |

## CopySurfaceInternalBoundaryConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Copy surface internal boundary options.

| Name | Value | Description |
|---|---|---|
| igCopySurfaceRemoveInternalBoundaries | 1 | Copy surface option to remove internal boundaries. |
| igCopySurfaceCopyInternalBoundaries | 2 | Copy surface option to copy internal boundaries. |

## DecalMappingType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Allowed values for the decal mapping property.

| Name | Value | Description |
|---|---|---|
| seLabel | 1 | Maps the decal as a label onto the selected face(s). |
| sePlanarProjection | 2 | Projects the decal onto the selected face(s). |

## DeleteFaceConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Delete face options.

| Name | Value | Description |
|---|---|---|
| igDeleteFaceApplyHeal | 1 | Delete face heal option. |
| igDeleteFaceApplyNoHeal | 2 | Delete face no heal option. |

## DerivedCurveTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igDCComposite | 1 |  |
| igDCCurve | 2 |  |

## DimpleFeatureConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimple Feature Constants

| Name | Value | Description |
|---|---|---|
| seDimpleDepthLeft | 1 |  |
| seDimpleDepthRight | 2 |  |
| seDimpleDimensionOffset | 3 |  |
| seDimpleDimensionFull | 4 |  |
| seDimpleProfileLeft | 5 |  |
| seDimpleProfileRight | 6 |  |
| seDimpleNoRoundCorners | 7 |  |
| seDimpleRoundCorners | 8 |  |
| seDimpleNoRoundEdges | 9 |  |
| seDimpleRoundEdges | 10 |  |
| seDimpleMaterialInside | 11 |  |
| seDimpleMaterialOutside | 12 |  |

## DividedPartCutDirectionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Divided Part Cut Direction constants

| Name | Value | Description |
|---|---|---|
| seDividedPartCutNormal | 0 | Normal cut |
| seDividedPartCutReverseNormal | 1 | Reverse normal cut |

## DividedPartStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Divided Part Status constants

| Name | Value | Description |
|---|---|---|
| seDividedPartStatusNotCreated | 0 | Divided Part - Not created |
| seDividedStatusUpToDate | 1 | Divided Part - Up to date |
| seDividedStatusOutOfDate | 2 | Divided Part - Out of date |
| seDividedStatusLinkBroken | 3 | Divided Part - Link broken |

## DraftSideConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Draft side constants.

| Name | Value | Description |
|---|---|---|
| seDraftNone | 44 |  |
| seDraftInside | 4 |  |
| seDraftOutside | 5 |  |

## DrawnCutoutFeatureConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Drawn Cutout Feature Constants

| Name | Value | Description |
|---|---|---|
| seDrawnCutoutDepthLeft | 1 |  |
| seDrawnCutoutDepthRight | 2 |  |
| seDrawnCutoutMaterialInside | 3 |  |
| seDrawnCutoutMaterialOutside | 4 |  |
| seDrawnCutoutProfileLeft | 5 |  |
| seDrawnCutoutProfileRight | 6 |  |
| seDrawnCutoutRoundEdges | 7 |  |
| seDrawnCutoutNoRoundEdges | 8 |  |
| seDrawnCutoutRoundCorners | 9 |  |
| seDrawnCutoutNoRoundCorners | 10 |  |

## EnclosureTypeConstant

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igEnclosureTypeBox | 0 |  |
| igEnclosureTypeInsideCylinder | 1 |  |
| igEnclosureTypeOutsideCylinder | 2 |  |

## EquationDrivenCurveErrorCode

*enum* · `{00000000-0000-0000-0000-000000000000}`

AddEquationDrivenCurve API Error codes

| Name | Value | Description |
|---|---|---|
| seEquationDrivenCurveErrorCodeUnknownError | -1 | A curve cannot be generated from the entered equation. |
| seEquationDrivenCurveErrorCodeNoError | 0 | No Error |
| seEquationDrivenCurveErrorCodeInvalidExpression | 1 | A curve cannot be generated because of invalid input expression. |
| seEquationDrivenCurveErrorCodeSelfIntersecting | 2 | A curve cannot be generated because it would be self intersecting. |
| seEquationDrivenCurveErrorCodeDiscontinuous | 3 | A curve cannot be generated because it would be discontinuous. |

## ExtendSurfaceExtentTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igESNatural | 1 |  |
| igESLinear | 2 |  |
| igESLinearTangentContinuous | 3 |  |
| igESLinearCurvatureContinuous | 4 |  |
| igESReflective | 5 |  |
| igESConstantRadiusArc | 6 |  |

## FEABoltConnHoleTypeEnum_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eBoltConnHoleTypeNone_Auto | 0 |  |
| eBoltConnHoleTypeAutomatic_Auto | 1 |  |
| eBoltConnHoleTypeThreaded_Auto | 2 |  |
| eBoltConnHoleTypeLooseFit_Auto | 3 |  |

## FEAConnectorTypeEnum_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eConnectorTypeNone_Auto | 0 |  |
| eConnectorTypeLinear_Auto | 1 |  |
| eConnectorTypeGlue_Auto | 2 |  |
| eConnectorTypeBoltConnection_Auto | 3 |  |
| eConnectorTypeEdgeConnector_Auto | 4 |  |
| eConnectorTypeGlueEdgeConnector_Auto | 5 |  |
| eConnectorTypeThermalConnector_Auto | 6 |  |
| eConnectorTypeThermalGlueConnector_Auto | 7 |  |

## FEAConstraintTypeEnum_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eCnstrTypeNone_Auto | 0 |  |
| eCnstrTypeFixed_Auto | 1 |  |
| eCnstrTypePinned_Auto | 2 |  |
| eCnstrTypeNoRotation_Auto | 3 |  |
| eCnstrTypeSlidingAlongSurface_Auto | 4 |  |
| eCnstrTypeCylindrical_Auto | 5 |  |
| eCnstrTypeUserDefined_Auto | 6 |  |

## FEADesBoundType_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eFEADesBoundTypeValue_Auto | 0 |  |
| eFEADesBoundTypeNone_Auto | 1 |  |

## FEADesObjAction_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eDesObjActionNone_Auto | 0 |  |
| eDesObjActionMin_Auto | 1 |  |
| eDesObjActionMax_Auto | 2 |  |
| eDesObjActionTarget_Auto | 3 |  |

## FEADesObjType_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eDesObjTypeNone_Auto | 0 |  |
| eDesObjTypeMass_Auto | 1 |  |
| eDesObjTypeVloume_Auto | 2 |  |
| eDesObjTypeSurfArea_Auto | 3 |  |
| eDesObjTypeResComp_Auto | 4 |  |
| eDesObjTypeFrequency_Auto | 5 |  |
| eDesObjTypeLoadFactor_Auto | 6 |  |

## FEADesObjValueType_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eDesObjValueTyeNone_Auto | 0 |  |
| eDesObjValueTypeMin_Auto | 1 |  |
| eDesObjValueypeMax_Auto | 2 |  |

## FEADesignVarType_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eFEADesignVarTypeNone_Auto | 0 |  |
| eFEADesignVarTypeDim_Auto | 1 |  |
| eFEADesignVarTypeVar_Auto | 2 |  |
| eFEADesignVarTypeSimVar_Auto | 3 |  |

## FEAFileType_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eFEAModFile_Auto | 0 |  |
| eFEANastranFile_Auto | 1 |  |

## FEAFunctionType_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eFunctionTypeNone_Auto | 0 |  |
| eFunctionTypeFreqVsFactor_Auto | 1 |  |
| eFunctionTypeTimeVsFactor_Auto | 2 |  |
| eFunctionTypeFreqVsStructDamping_Auto | 3 |  |

## FEAInitialPenetrationTypeEnum_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eCalculatedType_Auto | 0 |  |
| eCalculatedOrZeroType_Auto | 1 |  |
| eZeroGapType_Auto | 2 |  |

## FEALoadTypeEnum_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eLoadTypeNone_Auto | 0 |  |
| eLoadTypeForce_Auto | 1 |  |
| eLoadTypePressure_Auto | 2 |  |
| eLoadTypeTorque_Auto | 3 |  |
| eLoadTypeGravity_Auto | 4 |  |
| eLoadTypeCentrifugal_Auto | 5 |  |
| eLoadTypeTemperature_Auto | 6 |  |
| eLoadTypeEnforcedDisplacement_Auto | 7 |  |
| eLoadTypeEnforcedRotation_Auto | 8 |  |
| eLoadTypeBearing_Auto | 9 |  |
| eLoadTypeMoment_Auto | 10 |  |
| eLoadTypeSSHTTemperature_Auto | 11 |  |
| eLoadTypeSSHTHeatGeneration_Auto | 12 |  |
| eLoadTypeSSHTHeatflux_Auto | 13 |  |
| eLoadTypeSSHTConvection_Auto | 14 |  |
| eLoadTypeSSHTRadiation_Auto | 15 |  |
| eLoadTypeFluidPressure_Auto | 16 |  |
| eLoadTypeFluidTemperature_Auto | 17 |  |
| eLoadTypeSolidTemperature_Auto | 18 |  |

## FEAMeshTypeEnum_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eMeshTypeNone_Auto | 0 |  |
| eMeshTypeTetrahedral_Auto | 1 |  |
| eMeshType2D_Auto | 2 |  |
| eMeshTypeMixed_Auto | 3 |  |
| eMeshTypeBeam_Auto | 4 |  |

## FEAMesherType_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eFEAMesherTypeLegacy_Auto | 0 |  |
| eFEAMesherTypeBody_Auto | 1 |  |

## FEAPlotsOwnerTypeEnum_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| ePlotsOwnerTypeNone_Auto | 0 |  |
| ePlotsOwnerTypeDisplacement_Auto | 1 |  |
| ePlotsOwnerTypeRotation_Auto | 2 |  |
| ePlotsOwnerTypeAppliedForce_Auto | 3 |  |
| ePlotsOwnerTypeAppliedMoment_Auto | 4 |  |
| ePlotsOwnerTypeConstraintForce_Auto | 5 |  |
| ePlotsOwnerTypeConstraintMoment_Auto | 6 |  |
| ePlotsOwnerTypeStress_Auto | 7 |  |
| ePlotsOwnerTypeStrain_Auto | 8 |  |
| ePlotsOwnerTypeStrainEnergy_Auto | 9 |  |
| ePlotsOwnerTypeForce_Auto | 10 |  |
| ePlotsOwnerTypeBeamEndReactions_Auto | 11 |  |
| ePlotsOwnerTypeTemperature_Auto | 12 |  |
| ePlotsOwnerTypeHeatFlux_Auto | 13 |  |
| ePlotsOwnerTypeThermalConstraintLoad_Auto | 14 |  |
| ePlotsOwnerTypeThermalAppliedLoad_Auto | 15 |  |
| ePlotsOwnerTypeAppliedTemperature_Auto | 16 |  |

## FEAStudyGeomTypeEnum_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eStudyGeomTypeNone_Auto | 0 |  |
| eStudyGeomTypeSync_Auto | 1 |  |
| eStudyGeomTypeOrdered_Auto | 2 |  |
| eStudyGeomTypeSimplify_Auto | 3 |  |
| eStudyGeomTypeDesigned_Auto | 4 |  |

## FEAStudyTypeEnum_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eStudyTypeNone_Auto | 0 |  |
| eStudyTypeLinearStatic_Auto | 1 |  |
| eStudyTypeNormalModal_Auto | 2 |  |
| eStudyTypeLinearBuckling_Auto | 3 |  |
| eStudyTypeSSHT_Auto | 4 |  |
| eStudyTypeSSHTLinearStatic_Auto | 5 |  |
| eStudyTypeSSHTLinearBuckling_Auto | 6 |  |
| eStudyTypeTransientHeatTransfer_Auto | 7 |  |
| eStudyTypeHarmonicResponse_Auto | 8 |  |

## FaceMoveConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igFaceMoveNone | 0 |  |
| igFaceMoveAlong2PointVector | 1 |  |
| igFaceMoveAlongFaceNormal | 2 |  |
| igFaceMoveAlongEdge | 3 |  |
| igFaceMoveInPlane | 4 |  |
| igFaceMoveIgnoreBlends | 5 |  |
| igFaceMoveRecreateBlends | 6 |  |
| igFaceMoveAlongVector | 7 |  |
| igFaceMoveReverseVector | 8 |  |
| igFaceMoveOffsetAlongVector | 9 |  |
| igFaceMoveOffsetReverseVector | 10 |  |
| igFaceMoveSynchronousMoveLinear | 11 |  |
| igFaceMoveSynchronousMovePlanar | 12 |  |

## FaceOffsetConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igFaceOffsetNone | 0 |  |
| igFaceOffsetBySynchronousOffset | 1 |  |
| igFaceOffsetByOffset | 2 |  |

## FaceRotateConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igFaceRotateNone | 0 |  |
| igFaceRotateByPoints | 1 |  |
| igFaceRotateByGeometry | 2 |  |
| igFaceRotateAxisStart | 3 |  |
| igFaceRotateAxisEnd | 4 |  |
| igFaceRotateIgnoreBlends | 5 |  |
| igFaceRotateRecreateBlends | 6 |  |
| igFaceRotateBySynchronousRotate | 7 |  |

## FamilyMemberStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Family Member Status constants

| Name | Value | Description |
|---|---|---|
| seStatusUnknown | 0 | Status not known |
| seStatusNotCreated | 1 | Family Member not created |
| seStatusUpToDate | 2 | Family Member up to date |
| seStatusOutOfDate | 3 | Family Member out of date |
| seStatusLinkBroken | 4 | Family Member link is broken |
| seStatusFileReleased | 7 | Family Member file is released |

## FeatureLoopType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eIncludeInternalLoop | 1 |  |
| eExcludeInternalLoop | 2 |  |
| eUseOnlyInternalLoop | 3 |  |

## FeaturePropertyConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Part Feature and Reference Element Properties

| Name | Value | Description |
|---|---|---|
| igNullConstant | 0 |  |
| igLeft | 1 | Feature Properties - Project to Left |
| igRight | 2 | Feature Properties - Project to Right |
| igSymmetric | 3 | Feature Properties - Symmetric Extent |
| igInside | 4 | Feature Properties - Remove/Add Material Inside |
| igOutside | 5 | Feature Properties - Remove/Add Material Outside |
| igBoth | 6 | Feature Properties - Both |
| igNormalSideDummy | 7 | Feature Properties - Normal Side |
| igReverseNormalSideDummy | 8 | Feature Properties - Reverse Normal Side |
| igExtend | 9 | Feature Properties - Extend |
| igNoExtend | 10 | Feature Properties - Do Not Extend |
| igThkInProfilePlane | 11 |  |
| igThkNormalToProfilePlane | 12 |  |
| igFinite | 13 |  |
| igToNext | 14 |  |
| igToEndOfEdge | 14 |  |
| igFromTo | 15 |  |
| igThroughAll | 16 |  |
| igThreeHundredAndSixty | 17 |  |
| igParallelDummy | 18 |  |
| igAngularDummy | 19 |  |
| igNormal | 20 |  |
| igThroughAxis | 21 |  |
| igSingleEdge | 22 |  |
| igMultipleEdges | 23 |  |
| igEdgesByLoop | 24 |  |
| igEdgesByVertex | 25 |  |
| igAll | 26 |  |
| igConcave | 27 |  |
| igConvex | 28 |  |
| igStart | 29 |  |
| igEnd | 30 |  |
| igLinear | 31 |  |
| igRadial | 32 |  |
| igRegularHole | 33 |  |
| igCounterboreHole | 34 |  |
| igCountersinkHole | 35 |  |
| igCounterdrillHole | 36 |  |
| igTappedHole | 37 |  |
| igTaperedHole | 38 |  |
| igConstRadiusRound | 39 |  |
| igVarRadiusRound | 40 |  |
| igChamfer45degSetback | 41 |  |
| igChamferAngleSetback | 42 |  |
| igChamfer2Setbacks | 43 |  |
| igNone | 44 |  |
| igTaperByAngle | 45 |  |
| igTaperByRatio | 46 |  |
| igClosed | 47 |  |
| igProfileBasedCrossSection | 48 |  |
| igEdgeBasedCrossSection | 49 |  |
| igTangent | 50 |  |
| igRectangularBendRelief | 51 |  |
| igFilletBendRelief | 52 |  |
| igRipBendRelief | 53 |  |
| igBendOnlyCornerRelief | 54 |  |
| igBendAndFaceCornerRelief | 55 |  |
| igRipCornerRelief | 56 |  |
| igNFType | 57 |  |
| igEquationType | 58 |  |
| igPatternMirror | 59 |  |
| igPatternRectangular | 60 |  |
| igPatternCircular | 61 |  |
| igPatternUserDefined | 62 |  |
| igFromReferenceEnd | 64 |  |
| igFromNonReferenceEnd | 65 |  |
| igRndRollAcrossTangentEdgesOn | 66 |  |
| igRndRollAcrossTangentEdgesOff | 67 |  |
| igRndCapAcrossSharpEdges | 68 |  |
| igRndRollAcrossSharpEdges | 69 |  |
| igRndRollAlongBlendEdgesOn | 70 |  |
| igRndRollAlongBlendEdgesOff | 71 |  |
| igToKeyPoint | 72 |  |
| igFlatten | 73 |  |
| igAsConstruction | 74 |  |
| igOffset | 75 |  |
| igMitreParallelToThickness | 76 |  |
| igMitreNormalToThickness | 77 |  |
| igMitreByDist | 78 |  |
| igMitreByAngle | 79 |  |
| igMitreRegularCut | 80 |  |
| igMitreManufacturingCut | 81 |  |
| igProjectOptionProject | 82 |  |
| igProjectOptionWrap | 83 |  |
| igLip | 84 |  |
| igGroove | 85 |  |
| igPartingFromPlane | 86 |  |
| igPartingFromSurface | 87 |  |
| igPartingFromEdge | 88 |  |
| igPartingFromCurve | 89 |  |
| igSplitDraft | 90 |  |
| igSplitAngle1Right | 91 |  |
| igSplitAngle1Left | 92 |  |
| igLouverFormedEndType | 93 |  |
| igLouverLancedEndType | 94 |  |
| igLouverRound | 95 |  |
| igLouverRoundNone | 96 |  |
| igInsideDimension | 97 |  |
| igOutsideDimension | 98 |  |
| igFull | 99 |  |
| igBend | 100 |  |
| igAddRound | 101 |  |
| igNoRound | 102 |  |
| igCloseFaces | 103 |  |
| igOverlapFaces | 104 |  |
| igTreatmentOff | 105 |  |
| igTreatmentIntersect | 106 |  |
| igTreatmentCircleCutout | 107 |  |
| igStepDraft | 108 |  |
| igShowBoundaries | 109 |  |
| igRemoveBoundaries | 110 |  |
| igCornerRound | 111 |  |
| igNoCornerRound | 112 |  |
| igNatural | 113 |  |
| igPeriodic | 114 |  |
| igRoundAllVertexSetback | 115 |  |
| igRoundSingleVertexSetback | 116 |  |
| igRoundVertexEdgeSetback | 117 |  |
| igRoundSetbackIsAbsolute | 118 |  |
| igRoundSetbackIsRelative | 119 |  |
| igCircular | 120 |  |
| igUShaped | 121 |  |
| igVShaped | 122 |  |
| igPunchedEnd | 123 |  |
| igLancedEnd | 124 |  |
| igFormedEnd | 125 |  |
| igSweepAlignParallel | 126 |  |
| igSweepAlignNormal | 127 |  |
| igRoundStartVertexEdgeSetback | 128 |  |
| igRoundEndVertexEdgeSetback | 129 |  |
| igSubtract | 130 |  |
| igUnite | 131 |  |
| igIntersect | 132 |  |
| igContinuous | 133 |  |
| igFlangeFullEdge | 134 |  |
| igFlangeCenterOfEdge | 135 |  |
| igFlangeStartOnEndEdge | 136 |  |
| igFlangeEndOnEndEdge | 137 |  |
| igFlangeStartFromEndEdge | 138 |  |
| igFlangeEndFromEndEdge | 139 |  |
| igFlangeFromBothEndsOfEdge | 140 |  |
| igFlangeOffset | 141 |  |
| igChainedCornerRelief | 142 |  |
| igTangentInterior | 143 |  |
| igParallelToPlane | 144 |  |
| igVBottomDimToFlat | 145 |  |
| igVBottomDimToV | 146 |  |
| igTaperDimAtTop | 147 |  |
| igTaperDimAtBottom | 148 |  |
| igCounterboreProfileIsAtTop | 149 |  |
| igCounterboreProfileIsAtBottom | 150 |  |
| igTaperByRLRatio | 151 |  |
| igRndMiterAtCorner | 152 |  |
| igRndRollAroundCorner | 153 |  |
| igRndPreserveTopologyOn | 154 |  |
| igRndPreserveTopologyOff | 155 |  |
| igStepDraftPerpendicular | 156 |  |
| igExtendBendRelief | 157 |  |
| igEqualOffset | 158 |  |
| igUnequalOffset | 159 |  |
| igThickness | 160 |  |
| igFacesTouchingCurvesOnly | 161 |  |
| igCurveSetSeperator | 162 |  |
| igSideInfoSetSeperator | 163 |  |
| igRegularThread | 164 |  |
| igStraightPipeThread | 165 |  |
| igTaperedPipeThread | 166 |  |
| igRemoveInternalBoundaries | 167 |  |
| igRemoveExternalBoundaries | 168 |  |
| igDeleteFaceHeal | 169 |  |
| igEndCaps | 170 |  |
| igCurvatureContinuous | 171 |  |
| igNonSymmetric | 172 |  |
| igTreatmentDraft | 173 |  |
| igTreatmentCrown | 174 |  |
| igCloseCornerNone | 175 |  |
| igCloseCornerOpen | 176 |  |
| igCloseCornerClosed | 177 |  |
| igCloseCornerCircleCutout | 178 |  |
| igPatternAlongCurve | 179 |  |
| igPatternMountingBoss | 180 |  |
| igSMClearanceCutout | 181 |  |
| igSMMidPlaneCutout | 182 |  |
| igLinearTangentExtension | 183 |  |
| igLinearCurvatureContinuousExtension | 184 |  |
| igReflective | 185 |  |
| igMove | 186 |  |
| igCopy | 187 |  |
| igDelSMFaceNone | 188 |  |
| igDelZeroBendRadius | 189 |  |
| igDelSystemRelief | 190 |  |
| igDelSMFaceBoth | 191 |  |
| igReverseNormal | 192 |  |
| igRecreateBlends | 193 |  |
| igIgnoreBlends | 194 |  |
| igSweepAlignParametrically | 195 |  |
| igSweepAlignArcLength | 196 |  |
| igSweepMergeNone | 197 |  |
| igSweepMergeAlongPath | 198 |  |
| igSweepMergeAll | 199 |  |
| igSweepC1Continuity | 200 |  |
| igSweepC2Continuity | 201 |  |
| igWeldGrooveCapProject | 202 |  |
| igWeldGrooveCapSurface | 203 |  |
| igWeldGrooveCapSameAsTop | 204 |  |
| igSMFaceCutout | 205 |  |
| igFlangeMatchFace | 206 |  |
| igHemTypeClosed | 207 |  |
| igHemTypeOpen | 208 |  |
| igHemTypeSFlange | 209 |  |
| igHemTypeCurl | 210 |  |
| igHemTypeOpenLoop | 211 |  |
| igHemTypeClosedLoop | 212 |  |
| igHemTypeCenteredLoop | 213 |  |
| igSweepTwistNone | 214 |  |
| igSweepTwistTurns | 215 |  |
| igSweepTwistTurnsPerUnitLength | 216 |  |
| igSweepTwistStartAndEnd | 217 |  |
| igSweepScaleNone | 218 |  |
| igSweepScaleStartAndEnd | 219 |  |
| igTreatmentUCutout | 220 |  |
| igTreatmentVCutout | 221 |  |
| igTreatmentRectangularCutout | 222 |  |
| igTreatmentFormedFeatureDisplayAsModeled | 223 |  |
| igTreatmentFormedFeatureDisplayAsSketch | 224 |  |
| igTreatmentFormedFeatureDisplayAsCenterMark | 225 |  |
| igTreatmentFormedFeatureDisplayAsSketchAndCenterMark | 226 |  |
| igPatternFillRegion | 227 |  |
| igFlangeFromDefinedStartPoint | 228 |  |
| igTreatmentMiterRelief | 232 |  |
| igDevelopableSurface | 233 |  |
| igNeutralFactorFromExcel | 234 |  |
| igRegularSlot | 235 |  |
| igRecessedCounterboreSlot | 236 |  |
| igToggleToDesign | 237 | Toggle from Construction to Design |
| igToggleToConstruction | 238 | Toggle from Design to Construction |
| igSplit | 239 |  |
| igTaperedEnd | 240 |  |
| igRaisedCounterboreSlot | 241 |  |
| igConstantRadiusArc | 242 |  |
| igTaperedToPlane | 243 |  |
| igAlongAnAxis | 244 |  |
| igCurvatureContinuousInterior | 245 |  |
| igPatternByTable | 246 |  |
| igPatternDuplicate | 247 |  |
| igDinDimension | 248 |  |
| igSlotGroup | 249 |  |
| igMaterialInsideOML | 250 |  |
| igAutoReliefSpherical | 251 |  |
| igAutoReliefLinear | 252 |  |
| igAutoReliefTrimEndPlates | 253 |  |
| igAutoReliefTrimNone | 254 |  |
| igDivideBendByCount | 255 |  |
| igDivideBendByMaximumChordHeight | 256 |  |
| igDivideBendByMaximumSegmentLength | 257 |  |
| igDivideBendByMaximumSegmentAngle | 258 |  |
| igClampTypeProfile | 259 |  |
| igTabAndSlotPattern | 260 |  |

## FeatureStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Part Feature Status Constants

| Name | Value | Description |
|---|---|---|
| igFeatureOK | 1216476310 | Feature Status - Feature OK |
| igFeatureFailed | 1216476311 | Feature Status - Feature Failed |
| igFeatureWarned | 1216476312 | Feature Status - Feature Warned |
| igFeatureSuppressed | 1216476313 | Feature Status - Feature Suppressed |
| igFeatureRolledBack | 1216476314 | Feature Status - Feature Rolled Back |

## FeatureTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Part Feature Object Type Constants

| Name | Value | Description |
|---|---|---|
| igExtrudedProtrusionFeatureObject | 462094706 | Feature Type - Extruded Protrusion |
| igRevolvedProtrusionFeatureObject | 462094710 | Feature Type - Revolved Protrusion |
| igExtrudedCutoutFeatureObject | 462094714 | Feature Type - Extruded Cutout |
| igRevolvedCutoutFeatureObject | 462094718 | Feature Type - Revolved Cutout |
| igHoleFeatureObject | 462094722 | Feature Type - Hole |
| igRibFeatureObject | 462094730 | Feature Type - Rib |
| igThinwallFeatureObject | 462094734 | Feature Type - Thinwall |
| igRoundFeatureObject | 462094738 | Feature Type - Round |
| igChamferFeatureObject | 462094742 | Feature Type - Chamfer |
| igDraftFeatureObject | 462094746 | Feature Type - Draft |
| igPatternFeatureObject | -416228998 | Feature Type - Pattern |
| igUserDefinedPatternFeatureObject | -1468087919 | Feature Type - User-defined Pattern |
| igBodyFeatureObject | -1489778563 | Feature Type - Body |
| igModelCopyFeatureObject | -1132312974 | Feature Type - ModelCopy |
| igMirrorCopyFeatureObject | 66247736 | Feature Type - Mirror Copy |
| igTabFeatureObject | -1470838992 | Feature Type - Tab |
| igLoftedProtrusionFeatureObject | 2057842144 | Feature Type - Lofted Protrusion |
| igLoftedCutoutFeatureObject | 2057842149 | Feature Type - Lofted Cutout |
| igSweptProtrusionFeatureObject | -2101194894 | Feature Type - Swept Protrusion |
| igSweptCutoutFeatureObject | -398746894 | Feature Type - Swept Cutout |
| igFlangeFeatureObject | -1752010637 | Feature Type - Flange |
| igBreakCornerFeatureObject | -615522252 | Feature Type - BreakCorner |
| igContourFlangeFeatureObject | 281089316 | Feature Type - Contour Flange |
| igHelixProtrusionFeatureObject | -1204891230 | Feature Type - Helical Protrusion |
| igHelixCutoutFeatureObject | 1197717883 | Feature Type - Helical Cutout |
| igUnbendFeatureObject | 1323346977 | Feature Type - Unbend |
| igRebendFeatureObject | -504033272 | Feature Type - Rebend |
| igCopiedPartFeatureObject | -1871757644 | Feature Type - Copied Part |
| igReplaceFaceFeatureObject | 630099633 | Feature Type - Replace Face |
| igWebNetworkFeatureObject | 1718424353 | Feature Type - Web Network |
| igLoftedSurfaceFeatureObject | 421475437 | Feature Type - Lofted Surface |
| igSweptSurfaceFeatureObject | 421475439 | Feature Type - Swept Surface |
| igDimpleFeatureObject | 721904086 | Feature Type - Dimple |
| igCloseCornerFeatureObject | 138029688 | Feature Type - Close Corner |
| igLipFeatureObject | -483645223 | Feature Type - Lip |
| igJogFeatureObject | 395285420 | Feature Type - Jog |
| igLoftedFlangeFeatureObject | 438063868 | Feature Type - Lofted Flange |
| igExtrudedSurfaceObject | 499918320 | Feature Type - Extruded Surface |
| igOffsetSurfaceObject | 1587872528 | Feature Type - Offset Surface |
| igRevolvedSurfaceObject | -1934200528 | Feature Type - Revolved Surface |
| igCopyConstructionObject | 96955616 | Feature Type - Copy Construction |
| igIntersectionCurveObject | 1501757264 | Feature Type - Intersection Curve |
| igIntersectionPointObject | -1444717528 | Feature Type - Intersection Point |
| igProjectCurveObject | -1444717526 | Feature Type - Project Curve |
| igLouverFeatureObject | 316506019 | Feature Type - Louver |
| igDrawnCutoutFeatureObject | 611936790 | Feature Type - Drawn Cutout |
| igBeadFeatureObject | -2099521208 | Feature Type - Bead |
| igCoordinateSystemFeatureObject | 1189339109 | Feature Type - Coordinate System |
| igBendFeatureObject | -1906466896 | Feature Type - Bend |
| igBooleanFeatureObject | -848873917 | Feature Type - Boolean |
| igNormalCutoutFeatureObject | -292547215 | Feature Type - Normal Cutout |
| igMirrorPartFeatureObject | 1908287958 | Feature Type - Mirror Part |
| igTubeFeatureObject | -1199320480 |  |
| igWireFeatureObject | -818300041 |  |
| igDeleteFaceFeatureObject | 2113150981 | Feature Type - Delete Face |
| igDeleteRegionFeatureObject | 2113150980 | Feature Type - Delete Region |
| igDeleteHoleFeatureObject | -1078402089 | Feature Type - Delete Hole |
| igDeleteBlendFeatureObject | 759182187 | Feature Type - Delete Blend |
| igStitchSurfaceObject | -396962225 | Feature Type - Stitch Surface |
| igCopySurfaceObject | 1752082343 | Feature Type - Copy Surface |
| igNormalToFaceProtrusionObject | 785064761 | Feature Type - NormalToFace Protrusion |
| igNormalToFaceCutoutObject | 785064758 | Feature Type - NormalToFace Cutout |
| igWeldBeadByExtrudedProtrusionFeatureObject | 1036932736 |  |
| igFilletWeldFeatureObject | -461605375 |  |
| igWeldBeadByRevolvedProtrusionFeatureObject | -1105952133 |  |
| igWeldBeadBySweptProtrusionFeatureObject | 313074017 |  |
| igWeldChamferFeatureObject | 741566449 |  |
| igWeldExtrudedCutoutFeatureObject | -1472076592 |  |
| igWeldHoleFeatureObject | -573089291 |  |
| igWeldMirrorFeatureObject | -1625749114 |  |
| igWeldPatternFeatureObject | -1994967864 |  |
| igWeldRevolvedCutoutFeatureObject | -1033222194 |  |
| igWeldRoundFeatureObject | -1901787677 |  |
| igLabelWeldFeatureObject | -1072882524 |  |
| igAssemblyWeldmentObject | 2137685236 |  |
| igTrimSurfaceObject | 1917772600 |  |
| igExtendSurfaceObject | -1575914081 |  |
| igDerivedCurveObject | 97588292 |  |
| igSplitCurveObject | 276679016 |  |
| igSurfaceByBoundaryObject | -1483539936 |  |
| igMirrorCopyGeometryObject | 980322967 |  |
| igBlueSurfFeatureObject | -109105343 |  |
| igThickenFeatureObject | 990795800 |  |
| igThinRegionFeatureObject | 438630050 |  |
| igPartingSplitFeatureObject | -1223346452 |  |
| igMidSurfaceObject | -591258000 | Feature Type - Mid Surface |
| igPatternCopyGeometryObject | -1106524128 |  |
| igPatternPartFeatureObject | 176240055 |  |
| igVentFeatureObject | -85880079 |  |
| igPartingSurfaceFeatureObject | 424701353 |  |
| igSplitFaceObject | -1385224025 |  |
| igResizeHoleObject | -1887900773 |  |
| igResizeRoundObject | 963690016 |  |
| igResizeBendObject | 1106163506 |  |
| igFaceMoveObject | 1100034230 |  |
| igFaceRotateObject | -1621393684 |  |
| igFaceOffsetObject | 1180468550 |  |
| igWrapSketch | 839887038 |  |
| igInterpartConstructionObject | -326994721 | Feature Type - Interpart Construction |
| igGussetFeatureObject | 758717329 |  |
| igMatchFlangeFaceFeatureObject | 1647712262 |  |
| igLiveSectionObject | -1431348508 |  |
| igEtchFeatureObject | 1786053696 | Feature Type - Etch |
| igUnitedBodyObject | -1974090952 |  |
| igRecoveredBodyObject | -1553526524 |  |
| igSlotFeatureObject | 1336556513 |  |
| igDuplicateFeatureObject | 1854650269 |  |
| igIntersectSurfaceObject | 841561903 |  |
| igEmbossFeatureObject | -2101998503 |  |
| igRedefineFaceObject | 2009702983 |  |
| igBlankFeatureObject | -1364719728 | Feature Type - Blank |
| igBlankSurfaceFeatureObject | 1484085415 | Feature Type - Blank Surface |
| igFeatureGroupObject | -1042199833 | Feature Type - Feature Group |
| igSlotGroupObject | 339115113 | Feature Type - Slot Group |
| seAsmExtrudedProtrusion | 1541369857 |  |
| seAsmRevolvedProtrusion | 2079590812 |  |
| seAsmSweptProtrusion | 144813157 |  |
| seAsmExtrudedCutout | -1746885455 |  |
| seAsmHole | 1532784456 |  |
| seAsmThread | 483231468 |  |
| seAsmPattern | -869608965 |  |
| seAsmMirror | 45018492 |  |
| seAsmRevolvedCutout | 339062508 |  |
| seAsmFilletWeld | 731482635 |  |
| seAsmGrooveWeld | 1498218798 |  |
| seAsmLabelWeld | -489073541 |  |
| seAsmStitchWeld | -266365000 |  |
| igReliefPatchFeature | -313264769 | Feature Type - Relief Patch |
| igTabAndSlotFeature | -48339624 | Feature Type - Tab And Slot |

## FillHoleType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Fill Hole Types.

| Name | Value | Description |
|---|---|---|
| seFillHoleTypeLinear | 0 | Fill Hole Type - Linear. |
| seFillHoleTypeRefined | 1 | Fill Hole Types - Refined |
| seFillHoleTypeTangent | 2 | Fill Hole Types - Tangent |
| seFillHoleTypeCurvature | 3 | Fill Hole Types - Curvature |

## FillPatternMethodConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seRectangularFillMethod | 1 |  |
| seStaggerPolarFillMethod | 2 |  |
| seStaggerLinearOffsetFillMethod | 3 |  |
| seRadialTargetSpacingFillMethod | 4 |  |
| seRadialInstanceCountFillMethod | 5 |  |
| seStaggerComplexLinearOffsetFillMethod | 6 |  |

## FilletWeldSetbackConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seFilletWeldEqualSetback | 0 |  |
| seFilletWeldUnequalSetback | 1 |  |
| seFilletWeldThickness | 2 |  |

## FlangeFeatureConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Flange Feature properties

| Name | Value | Description |
|---|---|---|
| seFlangeBendOnlyCornerRelief | 1 | Corner Relief Restricted To The Adjacent Bend Only |
| seFlangeBendAndFaceCornerRelief | 2 | Corner Relief Over The Adjacent Bend And Face |
| seFlangeBendAndFaceChainRelief | 3 | Corner Relief Extending Over The Chain of Adjacent Faces |
| seFlangeMaterialInside | 4 | Flange Placement Option - Material Inside |
| seFlangeMaterialOutside | 5 | Flange Placement Option - Material Outside |
| seFlangeBendOutside | 6 | Flange Placement Option - Bend Outside |
| seFlangeBendReliefSquare | 7 | The Bend Relief Type - Square or Rectangular |
| seFlangeBendReliefRound | 8 | The Bend Relief Type - Round |
| seFlangeBendReliefNone | 9 | The Bend Relief Type - None |
| seFlangeCornerReliefNone | 10 | The Corner Relief Type - None |

## FlattenPatternModelTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igFlattenPatternModelTypeDevelopable | 0 |  |
| igFlattenPatternModelTypeNonDevelopable | 1 |  |
| igFlattenPatternModelTypeFlattenAnything | 2 |  |

## GenerativeConstraintTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

The type of Generative Design constraint.

| Name | Value | Description |
|---|---|---|
| seGenerativeDesignUnknownConstraint | 0 | Unknown load type. |
| seGenerativeDesignFixedConstraint | 1 | Fixed constraint. |
| seGenerativeDesignPinnedConstraint | 2 | Pinned constraint. |
| seGenerativeDesignDisplacementConstraint | 3 | Displacement constraint. |
| seGenerativeDesignMaximumDisplacementConstraint | 4 | Maximum Displacement constraint. |

## GenerativeDirectionTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

The type defining how a direction is defined for Generative Design loads and constraints.

| Name | Value | Description |
|---|---|---|
| seGenerativeDesignDirectionTypeUnknown | 0 | Unknown direction type. |
| seGenerativeDesignDirectionTypeNormalToFace | 1 | The direction is defined normal to the load's face. |
| seGenerativeDesignDirectionTypeAlongVector | 2 | The direction is defined by an X, Y, Z direction vector. |
| seGenerativeDesignDirectionTypeByXYZComponents | 3 | The direction is defined by X, Y, Z component values. |
| seGenerativeDesignDirectionTypeAbsoluteMagnitude | 4 | The direction is defined as Absolute magnitude. |
| seGenerativeDesignDirectionTypeAlongXAxis | 5 | The direction is defined Along X-axis. |
| seGenerativeDesignDirectionTypeAlongYAxis | 6 | The direction is defined Along Y-axis. |
| seGenerativeDesignDirectionTypeAlongZAxis | 7 | The direction is defined Along Z-axis. |

## GenerativeLoadTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

The type of Generative Design load.

| Name | Value | Description |
|---|---|---|
| seGenerativeDesignUnknownLoad | 0 | Unknown load type. |
| seGenerativeDesignForceLoad | 1 | Force load. |
| seGenerativeDesignPressureLoad | 2 | Pressure load. |
| seGenerativeDesignTorqueLoad | 3 | Torque load. |

## GenerativeMaterialExtrusionAxisConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

The type defining the material extrusion axis.

| Name | Value | Description |
|---|---|---|
| seGenerativeMaterialExtrusionAxisConstantsNone | 0 | Material extrusion is not enabled. |
| seGenerativeMaterialExtrusionAxisConstantsX | 1 | Material extrusion is in the X axis. |
| seGenerativeMaterialExtrusionAxisConstantsY | 2 | Material extrusion is in the Y axis. |
| seGenerativeMaterialExtrusionAxisConstantsZ | 3 | Material extrusion is in the Z axis. |

## GenerativeMaterialExtrusionDirectionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

The type defining the material extrusion direction.

| Name | Value | Description |
|---|---|---|
| seGenerativeMaterialExtrusionDirectionConstantsPositive | 0 | Material extrusion is in the positive direction along the axis. |
| seGenerativeMaterialExtrusionDirectionConstantsNegative | 1 | Material extrusion is in the negative direction along the axis. |
| seGenerativeMaterialExtrusionDirectionConstantsBoth | 2 | Material extrusion is in both directions along the axis. |

## GenerativeOverhangDraftAngleDirectionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

The type defining the draft angle direction.

| Name | Value | Description |
|---|---|---|
| seGenerativeOverhangDraftAngleDirectionConstantsNone | 0 | Overhang prevention is not enabled. |
| seGenerativeOverhangDraftAngleDirectionConstantsX | 1 | Overhang prevention is in the X axis. |
| seGenerativeOverhangDraftAngleDirectionConstantsY | 2 | Overhang prevention is in the Y axis. |
| seGenerativeOverhangDraftAngleDirectionConstantsZ | 3 | Overhang prevention is in the Z axis. |

## GenerativePlanarSymmetryTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

The type of Generative Design Planar Symmetry.

| Name | Value | Description |
|---|---|---|
| seGenerativePlanarSymmetryTypeHalf | 1 | Half Planar Symmetry type. |
| seGenerativePlanarSymmetryTypeQuarter | 2 | Quarter Planar Symmetry type. |
| seGenerativePlanarSymmetryTypeOneEighth | 3 | OneEighth Planar Symmetry type. |

## GenerativeStudyNotReadyForSolveReasons

*enum* · `{00000000-0000-0000-0000-000000000000}`

The type defining reasons that a study is not ready to be solved.

| Name | Value | Description |
|---|---|---|
| seGenerativeDesignStudyNotReadyForSolveUnknownReason | 0 | The design space of the study is not defined. |
| seGenerativeDesignStudyNotReadyForSolveDesignSpaceUndefined | 1 | The design space of the study is not defined. |
| seGenerativeDesignStudyNotReadyForSolveMaterialNotDefined | 2 | The document does not have an active material. |
| seGenerativeDesignStudyNotReadyForSolveDoesNotHaveAtLeastOneValidLoadCase | 3 | The study does not have a valid load case. |
| seGenerativeDesignStudyNotReadyForSolveAllLoadCasesSuppressed | 4 | All load cases associated with this study are suppressed. |
| seGenerativeDesignStudyNotReadyForSolveEachLoadCaseMustHaveLoadAndConstraint | 5 | Each load case must have at least one load and at least one constraint. |

## GenerativeStudyOptimizationType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seGenerativeStudyOptimizationTypeUnknown | 0 | The optimization type of the study is not defined. |
| seGenerativeStudyOptimizationTypeReduceMassByPercentage | 1 | Optimize mass by a percent of the original. |
| seGenerativeStudyOptimizationTypeFactorOfSafety | 2 | Optimize mass within the stress limits of a factor of safety. |

## GussetConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igGussetNone | 0 |  |
| igAutomaticProfile | 1 |  |
| igUserDrawnProfile | 2 |  |
| igRoundShape | 3 |  |
| igSquareShape | 4 |  |
| igIncludeRounding | 5 |  |
| igPatternFit | 6 |  |
| igPatternFixed | 7 |  |
| igPatternFill | 8 |  |

## GussetPlateAlignmentConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Gusset Plate Alignment Type

| Name | Value | Description |
|---|---|---|
| GussetPlateAlignType_Center | 0 | Gusset Plate Alignment Type: Center |
| GussetPlateAlignType_Right | 1 | Gusset Plate Alignment Type: Right |
| GussetPlateAlignType_Left | 2 | Gusset Plate Alignment Type: Left |

## GussetPlateErrorCode

*enum* · `{00000000-0000-0000-0000-000000000000}`

Gusset Plate API Error Code.

| Name | Value | Description |
|---|---|---|
| GussetPlateErrorCodeUnknownError | -1 | Gusset plate cannot be created from the given input. |
| GussetPlateErrorCodeNoError | 0 | No Error |
| GussetPlateErrorCodeMissingParameter | 1 | Gusset plate cannot be created because of missing input parameter. |
| GussetPlateErrorCodeInvalidParameter | 2 | Gusset plate cannot be created because of invalid parameter. |
| GussetPlateErrorCodeNoReferencePlane | 3 | A reference plane should be provided for mixed face input. |
| GussetPlateErrorCodeEditFailed | 4 | Gusset plate cannot be edited from the given input. |

## GussetPlateThicknessDirConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Gusset Plate Thickness Direction

| Name | Value | Description |
|---|---|---|
| GussetPlateDir_Center | 0 | Gusset Plate Thickness Direction: Center |
| GussetPlateDir_Right | 1 | Gusset Plate Thickness Direction: Right |
| GussetPlateDir_Left | 2 | Gusset Plate Thickness Direction: Left |

## HelicalCurveMethodType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igHelicalCurveMethodPitchAndHeight | 0 |  |
| igHelicalCurveMethodPitchAndTurns | 1 |  |
| igHelicalCurveMethodHeightAndTurns | 2 |  |

## HelicalCurveTaperByType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igHelicalCurveTaperNone | 0 |  |
| igHelicalCurveTaperByAngle | 1 |  |
| igHelicalCurveTaperByDiameter | 2 |  |

## HemFeatureConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Hem Feature Constants

| Name | Value | Description |
|---|---|---|
| seHemTypeClosed | 1 | Clsoed Hem |
| seHemTypeOpen | 2 | Open Hem |
| seHemTypeSFlange | 3 | SFlange Hem |
| seHemTypeCurl | 4 | Curl Hem |
| seHemTypeOpenLoop | 5 | Open-Loop Hem |
| seHemTypeClosedLoop | 6 | Closed-Loop Hem |
| seHemTypeCenteredLoop | 7 | Centered-Loop Hem |
| seHemSideMaterialInside | 8 | Hem feature - Material Inside |
| seHemSideMaterialOutside | 9 | Hem feature - Material Outside |
| seHemBendOutside | 10 | Hem feature - Bend outside |
| seHemNoBendRelief | 11 | Hem feature - No bend relief |
| seHemRectBendRelief | 12 | Hem feature - rectangle bend relief |
| seHemRoundBendRelief | 13 | Hem feature - round bend relief |
| seHemNoMiter | 14 | Hem feature - no miter |
| seHemMiterCorner | 15 | Hem feature - with miter |

## HoleDataUnitsConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igHoleDataUnitsInches | 0 |  |
| igHoleDataUnitsMillimeters | 1 |  |

## HoleToleranceTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Hole Tolerance Type Constants

| Name | Value | Description |
|---|---|---|
| seStandardFit_Tolerance | 0 | Hole Tolerance Type: Standard Fit Constant |
| seUnit_Tolerance | 1 | Hole Tolerance Type: Unit Tolerance Constant |

## HoleTypeToDeleteConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seHoleTypeToDeleteFeaturesOnly | 0 |  |
| seHoleTypeToDeleteCylindersAndConesOnly | 1 |  |
| seHoleTypeToDeleteAll | 2 |  |

## IsoclineDirectionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Isocline Curve Constants

| Name | Value | Description |
|---|---|---|
| igIsoclineleft | 1 | Direction along the plane |
| igIsoclineRight | 2 | Direction opposite to plane |

## JogFeatureConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Jog Feature Constants

| Name | Value | Description |
|---|---|---|
| seJogBendNFT | 1 |  |
| seJogBendEqn | 2 |  |
| seJogBRRectangular | 3 |  |
| seJogBRFillet | 4 |  |
| seJogBendOnlyCR | 5 |  |
| seJogBendAndFaceCR | 6 |  |
| seJogDimensionOffset | 7 |  |
| seJogDimensionFull | 8 |  |
| seJogExtendMoldlines | 9 |  |
| seJogNoExtendMoldines | 10 |  |
| seJogMoveLeft | 11 |  |
| seJogMoveRight | 12 |  |
| seJogMaterialInside | 13 |  |
| seJogMaterialOutside | 14 |  |
| seJogMaterialBendOutside | 15 |  |
| seJogNormal | 16 |  |
| seJogReverseNormal | 17 |  |
| seJogExtentFinite | 18 |  |
| seJogExtentFiniteByKeypoint | 19 |  |

## KeyPointExtentConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Key-point extent constants

| Name | Value | Description |
|---|---|---|
| igTangentNormal | 1 | Key-point Extent - Tangent Normal |
| igReverseTangentNormal | 2 | Key-point Extent - Reverse Tangent Normal |
| igInteriorTangentNormal | 3 | Key-point Extent - Interior Tangent Normal |
| igInteriorReverseTangentNormal | 4 | Key-point Extent - Interior Reverse Tangent Normal |

## KeypointEndConditionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Keypoint End Condition Constants

| Name | Value | Description |
|---|---|---|
| seKeypointEndConditionNatural | 1 | Keypoint End Condition - Natural |
| seKeypointEndConditionPeriodic | 2 | Keypoint End Condition - Periodic |
| seKeypointEndConditionTangent | 3 | Keypoint End Condition - Tangent |
| seKeypointEndConditionNormalToFace | 4 | Keypoint End Condition - Normal To Face |
| seKeypointEndConditionCurvatureContinuous | 5 | Keypoint End Condition - Curvature Continuous |

## LiveRulesConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Live Rules relations

| Name | Value | Description |
|---|---|---|
| igConcentricLiveRule | 1 | Maintain concentric relations |
| igCoplanarLiveRule | 2 | Maintain coplanar relations |
| igTangentEdgeLiveRule | 3 | Maintain connected tangent relations |
| igTangentTouchingLiveRule | 4 | Maintain touching tangent relations |
| igParallelLiveRule | 5 | Maintain parallel relations |
| igPerpendicularLiveRule | 6 | Maintain perpendicular relations |
| igSymmetricLiveRule | 7 | Maintain symmetric relations |
| igSymmetricXYLiveRule | 8 | Maintain symmetric relations based on XY plane |
| igSymmetricYZLiveRule | 9 | Maintain symmetric relations based on YZ plane |
| igSymmetricZXLiveRule | 10 | Maintain symmetric relations based on ZX plane |
| igMaintainRadiusLiveRule | 11 | Maintain same radius if possible |
| igOrthoLockingLiveRule | 12 | Maintain orthogonal to base if possible |
| igCoplanarAxesLiveRule | 13 |  |
| igCoplanarAxesAboutXLiveRule | 14 |  |
| igCoplanarAxesAboutYLiveRule | 15 |  |
| igCoplanarAxesAboutZLiveRule | 16 |  |
| igThicknessChainLiveRule | 17 |  |
| igOffsetLiveRule | 18 |  |

## LoadSymbDirOptsEnum_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eLoadDirDefault_Auto | 0 |  |
| eLoadDirAlongVec_Auto | 1 |  |
| eLoadDirNormalToFace_Auto | 2 |  |
| eLoadDirTorque_Auto | 3 |  |
| eLoadDirGravity_Auto | 4 |  |
| eLoadDirCentrifugal_Auto | 5 |  |
| eLoadDirForCnstr_Auto | 6 |  |
| eLoadDirComponents_Auto | 7 |  |
| eLoadDirAboutAxis_Auto | 8 |  |
| eLoadDirHeatFlux_Auto | 9 |  |

## LoftedFlangeFeatureAutoReliefConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igLoftedFlangeAutoReliefSpherical | 251 |  |
| igLoftedFlangeAutoReliefLinear | 252 |  |

## LoftedFlangeFeatureAutoReliefTrimConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igLoftedFlangeAutoReliefTrimEndPlates | 253 |  |
| igLoftedFlangeAutoReliefTrimNone | 254 |  |

## LoftedFlangeFeatureBendingMethodConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igLoftedFlangeFeatureBendingMethodNone | 1 |  |
| igLoftedFlangeFeatureBendingMethodGraphicBends | 2 |  |
| igLoftedFlangeFeatureBendingMethodRealBends | 3 |  |
| igLoftedFlangeFeatureBendingMethodFormedBends | 4 |  |

## LoftedFlangeFeatureDivideBendConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igLoftedFlangeDivideBendByCount | 255 |  |
| igLoftedFlangeDivideBendByMaximumChordHeight | 256 |  |
| igLoftedFlangeDivideBendByMaximumSegmentLength | 257 |  |
| igLoftedFlangeDivideBendByMaximumSegmentAngle | 258 |  |

## LouverFeatureConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Louver Feature Constants

| Name | Value | Description |
|---|---|---|
| seLouverDepthDirectionLeft | 1 |  |
| seLouverDepthDirectionRight | 2 |  |
| seLouverDimensionOffset | 3 |  |
| seLouverDimensionFull | 4 |  |
| seLouverFormedEnd | 5 |  |
| seLouverLancedEnd | 6 |  |
| seLouverHeightNormal | 7 |  |
| seLouverHeightReverseNormal | 8 |  |
| seLouverRound | 9 |  |
| seLouverNoRound | 10 |  |

## MeasureDistanceTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| MeasureDistanceTypeConstants_MinimumDistance | 1 |  |
| MeasureDistanceTypeConstants_MaximumDistance | 2 |  |
| MeasureDistanceTypeConstants_SmartDistance | 3 |  |

## MeasureVariableTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Measure variable type constants

| Name | Value | Description |
|---|---|---|
| MeasureVariableTypeConstants_Distance | 1 | Measure variable type constants Distance |
| MeasureVariableTypeConstants_MinimumDistance | 2 | Measure variable type constants Minimum Distance |
| MeasureVariableTypeConstants_NormalDistance | 3 | Measure variable type constants Normal Distance |
| MeasureVariableTypeConstants_Angle | 4 | Measure variable type constants Angle |

## MeasureVariableValueConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Measure variable value type constants

| Name | Value | Description |
|---|---|---|
| MeasureVariableValueConstants_TrueMeasure | 1 | Measure variable value type constants True measure |

## MeshControlType_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eNoneMeshControl_Auto | 0 |  |
| eBodyMeshControl_Auto | 1 |  |
| eSurfaceMeshControl_Auto | 2 |  |
| eEdgeMeshControl_Auto | 3 |  |

## MirrorOptionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| MirrorOptionNormal | 1 |  |
| MirrorOptionDetach | 2 |  |
| MirrorOptionPersist | 4 |  |
| MirrorOptionRemoveOriginal | 8 |  |

## ModelingModeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seModelingModeSynchronous | 1 |  |
| seModelingModeOrdered | 2 |  |

## MoveConnectedFaceTypes

*enum* · `{00000000-0000-0000-0000-000000000000}`

Specifies how the faces connected to the selection adapt during the modification.

| Name | Value | Description |
|---|---|---|
| seMoveConnectedFaceTypeExtendTrim | 0 | Trims and extends adjacent faces. |
| seMoveConnectedFaceTypeTip | 1 | Trims, extends, or changes the current orientation of connected faces. |
| seMoveConnectedFaceTypeLift | 2 | Lifts the select set and adds faces to the model. |

## MovePrecedenceConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Determines behavior of the selected faces versus the other model faces.

| Name | Value | Description |
|---|---|---|
| igSelectSetMovePrecedence | 1 | Selected and other moving faces have priority over non-moving faces. |
| igModelMovePredecence | 2 | Non-moving faces have priority over moving faces. |

## MultiBodyPublishStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seMBPStatusUnknown | 0 |  |
| seMBPStatusNotCreated | 1 |  |
| seMBPStatusUpToDate | 2 |  |
| seMBPStatusOutOfDate | 3 |  |
| seMBPStatusFailed | 4 |  |
| seMBPStatusDeleted | 5 |  |
| seMBPStatusLinkBroken | 6 |  |

## OffsetSideConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Offset side constants.

| Name | Value | Description |
|---|---|---|
| seOffsetNone | 44 |  |
| seOffsetLeft | 1 |  |
| seOffsetRight | 2 |  |

## PMIModelStateConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Enumerates the model states – will be used to get PMI dimensions and annotations based on model state through the function PMI_ByModelState()

| Name | Value | Description |
|---|---|---|
| seDesignModelState | 1 | Specifies the DESIGN model state - default value when getting PMI dimensions and annotations through the function PMI_ByModelState() |
| seFlatModelState | 2 | Specifies the FLAT model state - will be used to get PMI dimensions and annotations based on flat model state through the function PMI_ByModelState() |
| seSimplifyModelState | 3 | Specifies the SIMPLIFY model state - will be used to get PMI dimensions and annotations based on simplify model state through the function PMI_ByModelState() |

## PartBaseStylesConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| sePartBaseStyle | 0 |  |
| seConstructionBaseStyle | 1 |  |
| seThreadedCylindersBaseStyle | 2 |  |
| seCurveBaseStyle | 3 |  |
| seWeldBeadBaseStyle | 4 |  |
| seSectionedFaceBaseStyle | 5 |  |

## PartGlobalConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| sePartGlobalDensity | 1 |  |
| sePartGlobalAccuracyForDensity | 2 |  |
| sePartGlobalMaterial | 3 |  |
| sePartGlobalCombMaximumDensity | 4 |  |
| sePartGlobalCombMaximumMagnitude | 5 |  |
| sePartGlobalPartCopyUpdateMode | 6 |  |
| sePartGlobalAutomaticUpdate | 7 |  |
| sePartGlobalUpdatePhysicalPropertiesOnSave | 8 |  |

## PatternCurveAnchorSideConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Pattern curve anchor side constants.

| Name | Value | Description |
|---|---|---|
| sePatternCurveLeftSide | 1 |  |
| sePatternCurveRightSide | 2 |  |

## PatternTransformRotateTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Pattern transformation rotate type constants.

| Name | Value | Description |
|---|---|---|
| sePatternTransformRotateOnCurvePosition | 0 |  |
| sePatternTransformRotateOnFeaturePosition | 1 |  |

## PatternTransformTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Pattern transformation type constants.

| Name | Value | Description |
|---|---|---|
| sePatternTransformLinear | 0 |  |
| sePatternTransformFullRotation | 1 |  |
| sePatternTransformProjectedRotation | 2 |  |
| sePatternTransformFullRotationFromSurface | 3 |  |

## PatternTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Pattern Type Constants

| Name | Value | Description |
|---|---|---|
| seSmartPattern | 0 | Pattern Type Constants - Smart Pattern |
| seFastPattern | 1 | Pattern Type Constants - Fast Pattern |

## PhysicalPropertiesStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| sePhysicalPropertiesStatus_None | 0 |  |
| sePhysicalPropertiesStatus_Model | 1 |  |
| sePhysicalPropertiesStatus_User | 2 |  |

## PhysicalThreadClearanceTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Physical Thread Clearance Type

| Name | Value | Description |
|---|---|---|
| sePhysicalThreadClearanceTypePercentage | 0 | Physical Thread Clearance Type: Percentage |
| sePhysicalThreadClearanceTypeAbsolute | 1 | Physical Thread Clearance Type: Absolute |

## PhysicalThreadErrorCode

*enum* · `{00000000-0000-0000-0000-000000000000}`

Physical Thread Error codes

| Name | Value | Description |
|---|---|---|
| sePhysicalThreadNoError | 0 | Error code - No Error |
| sePhysicalThreadUnknownError | 1 | Error code - Unknown Error |
| sePhysicalThreadProfileCreationError | 2 | Error code - Profile Creation Error |
| sePhysicalThreadHelixCreationError | 3 | Error code - Helix Creation Error |
| sePhysicalThreadBooleanOperationError | 4 | Error code - Boolean Operation Error |
| sePhysicalThreadInvalidThreadTypeError | 5 | Error code - Invalid Thread Type Error |
| sePhysicalThreadInvalidPitchValueError | 6 | Error code - Invalid Pitch Value Error |
| sePhysicalThreadDisabledByAdminError | 7 | Error code - Feature disabled by Solid Edge Administrator |

## PointTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igSpacePoint | 0 |  |
| igKeyPoint | 1 |  |
| igCylinderStartPoint | 2 |  |
| igCylinderEndPoint | 3 |  |

## Print3DFileType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| e3DPrint_STL | 1 |  |
| e3DPrint_3MF | 2 |  |

## ProfileValidationType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Profile Validation Types

| Name | Value | Description |
|---|---|---|
| igProfileClosed | 1 | Profile Must Be Closed |
| igProfileSingle | 4 | Only One Profile Allowed |
| igProfileNoSelfIntersect | 8 | Profile Cannot Self-Intersect |
| igProfileRefAxisRequired | 16 | Profile Reference Axis Required |
| igProfileNoRefAxisIntersect | 32 | Profile Cannot Intersect Reference Axis |
| igProfileAllowNested | 8192 |  |
| igProfileAllowPointsAsProfiles | 524288 |  |

## PropertyFilterTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Property Filter Type Constants

| Name | Value | Description |
|---|---|---|
| sePropertyFilterTypeFace | 1 | Property Filter Type - Face |
| sePropertyFilterTypeFaceChain | 2 | Property Filter Type - Face Chain |
| sePropertyFilterTypeFeatureEdges | 3 | Property Filter Type - Feature Edges |
| sePropertyFilterTypeFeatureFaces | 4 | Property Filter Type - Feature Faces |
| sePropertyFilterTypeEdge | 5 | Property Filter Type - Edge |
| sePropertyFilterTypeEdgeChain | 6 | Property Filter Type - Edge Chain |
| sePropertyFilterTypeVertex | 7 | Property Filter Type - Vertex |

## PropertyTableConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Property Table Constants

| Name | Value | Description |
|---|---|---|
| seCustomPropertyQueryAllProperties | 1 | Property Table - Query All Properties |
| seCustomPropertyQueryByTable | 2 | Property Table - Query By Table |
| seCustomPropertyQueryByNameAndValue | 3 | Property Table - Query By Name and Value |

## PropertyTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Property Type Constants

| Name | Value | Description |
|---|---|---|
| sePropertyTypeDouble | 1 | Property Type - Double |
| sePropertyTypeString | 2 | Property Type - String |
| sePropertyTypeInteger | 3 | Property Type - Integer |

## RayIntersectionEntityConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Ray Intersection Entity Type Constants

| Name | Value | Description |
|---|---|---|
| seFace | 1 | Ray Intersection Entity Type - Face |
| seEdge | 2 | Ray Intersection Entity Type - Edge |
| seVertex | 3 | Ray Intersection Entity Type - Vertex |

## RedefineFaceTangencyType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igRedefineFaceNormalToPlane | 20 |  |
| igRedefineFaceTangentContinuous | 50 |  |
| igRedefineFaceNatural | 113 |  |
| igRedefineFaceCurvatureContinuous | 171 |  |

## ReferenceElementConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Reference Element constants

| Name | Value | Description |
|---|---|---|
| igRefEleInit | 0 |  |
| igReverseNormalSide | 1 |  |
| igNormalSide | 2 |  |
| igPivotStart | 3 |  |
| igPivotEnd | 4 |  |
| igPlaneRotateLeft | 5 |  |
| igPlaneRotateRight | 6 |  |
| igPlaneFlipHorizontal | 7 |  |
| igPlaneFlipVertical | 8 |  |
| igPlaneAlignX | 9 |  |
| igPlaneAlignY | 10 |  |
| igParallel | 11 |  |
| igAngular | 12 |  |
| igNormalToCurve | 13 |  |
| igCurveStart | 14 |  |
| igCurveEnd | 15 |  |
| igNormalToCurveAtDistance | 16 |  |
| igTangentToFace | 17 |  |
| ig3PointPlane | 18 |  |
| igParallelThroughPoint | 19 | Unsupported Internal type. |
| igNormalToCurveAtDistanceAlongCurve | 20 |  |
| igNormalToCurveAtArcLengthRatio | 21 |  |
| igNormalToCurveAtKeyPoint | 22 |  |
| igPlaneByMirror | 23 |  |
| igFlipNormal | 24 |  |
| igTangentToSurfaceAtAngle | 25 |  |
| igTangentToSurfaceAtKeypoint | 26 |  |
| igAtAngleToSurfaceAtKeypoint | 27 |  |
| igMidPlane | 28 |  |

## ReferencePointCloudDensity

*enum* · `{00000000-0000-0000-0000-000000000000}`

Allowed values for the reference point cloud density property.

| Name | Value | Description |
|---|---|---|
| seMaximumDensity | 1 | Maximum density for a reference point cloud. |
| seMediumDensity | 2 | Medium density for a reference point cloud. |
| seLowDensity | 3 | Low density for a reference point cloud. |
| seMinimumDensity | 4 | Minimum density for a reference point cloud. |

## ReferencePointTypeEnumForFromPointOption

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| sePatternReferenceTypeFromCoOrdinateSystem | 0 |  |
| sePatternReferenceTypeFromKeyPoint | 1 |  |

## ReferencePointTypeEnumForToPointOption

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| sePatternReferenceTypeToKeyPoint | 0 |  |
| sePatternReferenceTypeToExcelFirstRow | 1 |  |

## ReflectivePlaneConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igReflectivePlane | 1 |  |
| igTopPlane | 2 |  |
| igRightPlane | 3 |  |
| igFrontPlane | 4 |  |
| igTopPlaneDistance | 5 |  |
| igRightPlaneDistance | 6 |  |
| igFrontPlaneDistance | 7 |  |
| igTransparency | 8 |  |
| igTransparencyValue | 9 |  |

## RoundTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Round type constants

| Name | Value | Description |
|---|---|---|
| igConstantRadius | 1 | Round Type - Constant Radius |
| igVariableRadius | 2 | Round Type - Variable Radius |

## RuledSurfaceDirectionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Ruled Surface direction constants

| Name | Value | Description |
|---|---|---|
| igRuledSurfaceleft | 1 | Ruled Surface Left direction |
| igRuledSurfacRight | 2 | Ruled Surface Right direction |

## RuledSurfaceSideConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Ruled Surface side constants

| Name | Value | Description |
|---|---|---|
| igRuledSurfaceInside | 1 | Ruled Surface inside |
| igRuledSurfaceOutside | 2 | Ruled Surface outside |

## RuledSurfaceTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Ruled Surface type constants

| Name | Value | Description |
|---|---|---|
| igRuledTangentContinuous | 1 | Tangent Continuous |
| igRuledNormalToPlane | 2 | Normal to plane |
| igRuledNatural | 3 | Natural |
| igRuledTaperedToPlane | 4 | Tapered to plane |
| igRuledAlongAnAxis | 5 | Along an axis |

## SEFamilyOfPartsOptionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Family of parts options

| Name | Value | Description |
|---|---|---|
| SEFamilyOfPartsOptionFlatPattern | 1 | Family of parts option: Flatpattern |
| SEFamilyOfPartsOptionSimplify | 2 | Family of parts option: Simplify |
| SEFamilyOfPartsOptionCoordinateSystems | 4 | Family of parts option: Coordinate systems |
| SEFamilyOfPartsOptionReferencePlanes | 8 | Family of parts option: ReferencePlanes |
| SEFamilyOfPartsOptionSketches | 16 | Family of parts option: Sketches |
| SEFamilyOfPartsOptionCopyFaceStyleOverrideOnCreate | 32 | Family of parts option: Copy Face Style overrides from parent to file to members on creation |
| SEFamilyOfPartsOptionSameMaterialToAllMembers | 64 | Family of parts option: Apply same material to all members |

## SEFixedLengthConstraintDirection

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igConstraintDirectionNone | 0 |  |
| igConstraintDirectionNoAxis | 1 |  |
| igConstraintDirectionXAxis | 2 |  |
| igConstraintDirectionYAxis | 3 |  |
| igConstraintDirectionZAxis | 4 |  |
| igConstraintDirectionGeometry | 5 |  |

## SEPatternRecognitionLevel

*enum* · `{00000000-0000-0000-0000-000000000000}`

Pattern Recognition Level

| Name | Value | Description |
|---|---|---|
| igFeaturesPattern | 0 | FeaturesPattern |
| igLevelTwoPattern | 1 | PatternofPatterns |
| igLevelThreePattern | 2 | Patternof(PatternofPatterns) |

## SESubtractDirection

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igSubtractDirectionNone | 0 |  |
| igSubtractDirectionRight | 1 |  |
| igSubtractDirectionLeft | 2 |  |

## SETargetConstructionBodyOption

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igCreateMultipleConstructionBodiesOnNonManifoldOption | 0 |  |
| igCreateSingleConstructionGeneralBodyOnNonManifoldOption | 1 |  |

## SETargetDesignBodyOption

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igCreateMultipleDesignBodiesOnNonManifoldOption | 0 |  |
| igFailOnNonManifoldOption | 1 |  |
| igCreateSingleDesignBodyOnNonManifoldOption | 2 |  |

## SaveAsFlatFileTypes

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igAutoCAD | 0 |  |
| igPart_Document | 1 |  |
| igSheet_Metal_Document | 2 |  |

## SectionSketchesErrorCode

*enum* · `{00000000-0000-0000-0000-000000000000}`

Section Sketches Error codes

| Name | Value | Description |
|---|---|---|
| seSectionSketchesUnknownError | -1 | Error codes - Unknown Error |
| seSectionSketchesNoError | 0 | Error codes - No Error |
| seSectionSketchesNotPlaneIntersecting | 1 | Error codes - No plane is intersecting |
| seSectionSketchesSomePlaneIntersecting | 2 | Error codes - Some planes are intersecting |

## SectionSketchesPlanesDirection

*enum* · `{00000000-0000-0000-0000-000000000000}`

Offset Planes Direction

| Name | Value | Description |
|---|---|---|
| seSectionSketchesPlaneReverseNormalSide | -1 | Planes Direction - Reverse Normal Side |
| seSectionSketchesPlaneNormalSide | 0 | Planes Direction - Normal Side |
| seSectionSketchesPlaneBothSide | 1 | Planes Direction - Both Side |

## SeedOptionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igSeedSingle | 1 |  |
| igSeedAll | 2 |  |

## SheetMetalGlobalConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seSheetMetalGlobalDensity | 1 |  |
| seSheetMetalGlobalAccuracyForDensity | 2 |  |
| seSheetMetalGlobalMaterial | 3 |  |
| seSheetMetalGlobalMaterialThickness | 4 |  |
| seSheetMetalGlobalBendRadius | 5 |  |
| seSheetMetalGlobalReliefWidth | 6 |  |
| seSheetMetalGlobalReliefLength | 7 |  |
| seSheetMetalGlobalNeutralFactor | 8 |  |
| seSheetMetalGlobalBendEquationType | 9 |  |
| seSheetMetalGlobalBendEquationProgramId | 10 |  |
| seSheetMetalGlobalFlatPatternOutsideCornerTreatmentType | 11 |  |
| seSheetMetalGlobalFlatPatternInsideCornerTreatmentType | 12 |  |
| seSheetMetalGlobalFlatPatternSimplifyBSplines | 13 |  |
| seSheetMetalGlobalFlatPatternRemoveSystemGeneratedBendRelief | 14 |  |
| seSheetMetalGlobalFlatPatternOutsideCornerTreatmentValue | 15 |  |
| seSheetMetalGlobalFlatPatternInsideCornerTreatmentValue | 16 |  |
| seSheetMetalGlobalFlatPatternMinimumArcLength | 17 |  |
| seSheetMetalGlobalFlatPatternDeviationalTolerance | 18 |  |
| seSheetMetalGlobalPartCopyUpdateMode | 19 |  |
| seSheetMetalGlobalAutomaticUpdate | 20 |  |
| seSheetMetalGlobalUpdatePhysicalPropertiesOnSave | 21 |  |
| seSheetMetalGlobalFlatPatternFormedFeatureDisplay | 22 |  |
| seSheetMetalNeutralFactorFromExcel | 23 | Get Neutral Factor From Excel |
| seSheetMetalGlobalBendCalculationMethod | 24 | Bend Calculation Method |
| seSheetMetalGlobalBendDeduction | 25 | Bend Deduction |
| seSheetMetalGlobalBendAllowance | 26 | Bend Allowance |

## Sketch3DCurveEndConditionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Sketch 3D Curve End Condition Constants

| Name | Value | Description |
|---|---|---|
| seSketch3DCurveEndConditionNatural | 1 | Sketch 3D Curve End Condition - Natural |
| seSketch3DCurveEndConditionNormalToFace | 2 | Sketch 3D Curve End Condition - Normal To Face |
| seSketch3DCurveEndConditionCurvatureContinuous | 3 | Sketch 3D Curve End Condition - Curvature Continuous |

## Sketch3DKeypointType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igSketch3DUnknown | 0 |  |
| igSketch3DStartPoint | 1 |  |
| igSketch3DEndPoint | 2 |  |
| igSketch3DMidPoint | 4 |  |
| igSketch3DCenter | 5 |  |
| igSketch3DSilXPoint | 7 |  |
| igSketch3DSilYPoint | 8 |  |
| igSketch3DSilZPoint | 9 |  |
| igSketch3DInteriorNode | 10 |  |

## Sketch3DRelationTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igSketch3DConnect | 0 |  |
| igSketch3DParallel | 1 |  |
| igSketch3DPerpendicular | 2 |  |
| igSketch3DPointOn | 3 |  |
| igSketch3DInclude | 4 |  |
| igSketch3DOnPlane | 5 |  |
| igSketch3DConcentric | 6 |  |
| igSketch3DTangent | 7 |  |
| igSketch3DCollinear | 8 |  |
| igSketch3DEqual | 9 |  |
| igSketch3DCoaxial | 10 |  |
| igSketch3DHoriVert | 11 |  |
| igSketch3DFillet | 12 |  |
| igSketch3DLock | 13 |  |
| igSketch3DRigidSet | 14 |  |
| igSketch3DSymmetric | 15 |  |

## SolveTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igSimple | 1 |  |
| igAdvanced | 2 |  |

## SpiralCurveMethodType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igSpiralCurveMethodEndDiameterAndTurns | 0 |  |
| igSpiralCurveMethodEndDiameterAndRadialPitch | 1 |  |
| igSpiralCurveMethodRadialPitchAndTurns | 2 |  |

## StitchWeldAnnotationFormat

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seLengthPitch | 1 |  |
| seNXL | 2 |  |
| seNXL_E | 3 |  |

## StitchWeldType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seStitchOnly | 1 |  |
| seStitchPlusOffsets | 2 |  |
| seOffsetsOnly | 3 |  |

## StudyStatusType_Auto

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| eNoneStatus_Auto | 0 |  |
| eStudyGeomInError_Auto | 1 |  |
| eStudyMeshInError_Auto | 2 |  |
| eStudyResultsInError_Auto | 3 |  |
| eStudyReadyForMesh_Auto | 4 |  |
| eStudyReadyForSolve_Auto | 5 |  |
| eLoadInError_Auto | 6 |  |
| eConstraintInError_Auto | 7 |  |
| eConnectorInError_Auto | 8 |  |
| eStudyIsMeshed_Auto | 9 |  |
| eStudyIsSolved_Auto | 10 |  |

## SubdivisionDragTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Subdivision Drag Type

| Name | Value | Description |
|---|---|---|
| igLinearMoveType | 1 | Subdivision Drag Type - Linear Move |
| igRotateType | 2 | Subdivision Drag Type - Rotate |

## SuppressRegionsConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seSuppressRegionInside | 4 |  |
| seSuppressRegionOutside | 5 |  |

## SurfaceByBoundaryConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Surface By Boundary options.

| Name | Value | Description |
|---|---|---|
| igSurfaceByBoundaryPreferPlanar | 1 | Surface By Boundary Prefer Planar option. |
| igSurfaceByBoundaryTangent | 2 | Surface By Boundary Tangent option. |

## SurfaceByBoundaryFillPreference

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igSurfaceByBoundaryFillSmooth | 1 |  |
| igSurfaceByBoundaryFillNonSmooth | 2 |  |
| igSurfaceByBoundaryFillPreferPlane | 3 |  |
| igSurfaceByBoundaryFillPlaneOnly | 4 |  |

## SurfaceByBoundaryInternalSmoothness

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igSurfaceByBoundarySharp | 1 |  |
| igSurfaceByBoundarySmooth | 2 |  |

## SurfaceByBoundaryPatchTopology

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igSurfaceByBoundaryMinimal | 1 |  |
| igSurfaceByBoundarySingle | 2 |  |
| igSurfaceByBoundaryMultiple | 3 |  |

## SurfaceByBoundaryTangencyType

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igSurfaceByBoundaryNatural | 113 |  |
| igSurfaceByBoundaryTangential | 50 |  |
| igSurfaceByBoundaryCurvatureContinuous | 171 |  |

## TabAndSlotExtentTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

TabAndSlot Extent Type Constants

| Name | Value | Description |
|---|---|---|
| TabAndSlotExtentTypeFinite | 13 | TabAndSlot Extent Type: Finite |
| TabAndSlotExtentTypeToKeyPoint | 72 | TabAndSlot Extent Type: ToKeyPoint |
| TabAndSlotExtentTypeFromTo | 15 | TabAndSlot Extent Type: FromTo |

## TabAndSlotGapTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

TabAndSlot Slot Gap Type Constants

| Name | Value | Description |
|---|---|---|
| SlotGapTypeSingle | 0 | TabAndSlot Slot Gap Type: Single |
| SlotGapTypeMultiple | 1 | TabAndSlot Slot Gap Type: Multiple |

## TabAndSlotPatternOffsetTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

TabAndSlot Pattern Offset Type Constants

| Name | Value | Description |
|---|---|---|
| TabAndSlotPatternOffsetTypeFit | 0 | TabAndSlot Pattern Offset Type: Fit |
| TabAndSlotPatternOffsetTypeFill | 1 | TabAndSlot Pattern Offset Type: Fill |

## TabAndSlotTreatmentTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

TabAndSlot Treatment Type Constants

| Name | Value | Description |
|---|---|---|
| TabAndSlotTreatmentTypeNone | 0 | TabAndSlot Treatment Type: None |
| TabAndSlotTreatmentTypeRound | 1 | TabAndSlot Treatment Type: Round |
| TabAndSlotTreatmentTypeChamfer | 2 | TabAndSlot Treatment Type: Chamfer |

## ThreadDiameterOptionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Thread Diameter Option

| Name | Value | Description |
|---|---|---|
| seTapDrillDiameter | 0 | Tap Drill Diameter |
| seInternalMinorDiameter | 1 | Internal Minor Diameter |
| seNominalDiameter | 2 | Nominal Diameter |
| seInsidePipeDiameter | 3 | Inside Pipe Diameter |

## TreatmentCrownCurvatureSideConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Crown curvature side constants.

| Name | Value | Description |
|---|---|---|
| seTreatmentCrownCurvatureNone | 44 |  |
| seTreatmentCrownCurvatureInside | 4 |  |
| seTreatmentCrownCurvatureOutside | 5 |  |

## TreatmentCrownSideConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Crown side constants.

| Name | Value | Description |
|---|---|---|
| seTreatmentCrownSideNone | 44 |  |
| seTreatmentCrownSideInside | 4 |  |
| seTreatmentCrownSideOutside | 5 |  |

## TreatmentCrownTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Crown type constants.

| Name | Value | Description |
|---|---|---|
| seTreatmentCrownNone | 0 |  |
| seTreatmentCrownByRadius | 1 |  |
| seTreatmentCrownByRadiusAndTakeOffAngle | 2 |  |
| seTreatmentCrownByOffset | 3 |  |
| seTreatmentCrownByOffsetAndTakeOffAngle | 4 |  |

## TreatmentTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Treatment type constants.

| Name | Value | Description |
|---|---|---|
| seTreatmentNone | 44 |  |
| seTreatmentDraft | 173 |  |
| seTreatmentCrown | 174 |  |

## TrimExtendErrorCode

*enum* · `{00000000-0000-0000-0000-000000000000}`

TrimExtend API Error Code.

| Name | Value | Description |
|---|---|---|
| TrimExtendErrorCodeUnknownError | -1 | TrimExtend cannot be created from the given input. |
| TrimExtendErrorCodeNoError | 0 | No Error |
| TrimExtendErrorCodeMissingParameter | 1 | TrimExtend cannot be created because of missing input parameter. |
| TrimExtendErrorCodeInvalidParameter | 2 | TrimExtend cannot be created because of invalid parameter. |
| TrimExtendErrorCodeNoReferencePlane | 3 | A reference plane should be provided in input. |
| TrimExtendErrorCodeEditFailed | 4 | TrimExtend cannot be edited from the given input. |

## TrimSurfaceAreaSideConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igTSLeft | 1 |  |
| igTSRight | 2 |  |

## UnitOfMeasureAngleReadoutConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAngleRadian | 0 |  |
| seAngleDegree | 1 |  |
| seAngleMinute | 2 |  |
| seAngleSecond | 3 |  |
| seAngleGradient | 4 |  |
| seAngleDegreeMinuteSecond | 5 |  |
| seAngleDegreeAbbr | 6 |  |
| seAngleMinuteAbbr | 7 |  |
| seAngleSecondAbbr | 8 |  |
| seAngleDegreeMinuteSecondAbbr | 9 |  |

## UnitOfMeasureLengthReadoutConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seLengthInch | 0 |  |
| seLengthFoot | 1 |  |
| seLengthInchAbbr | 2 |  |
| seLengthFootAbbr | 3 |  |
| seLengthFootInch | 4 |  |
| seLengthFootInchAbbr | 5 |  |
| seLengthYard | 6 |  |
| seLengthMile | 7 |  |
| seLengthTenth | 8 |  |
| seLengthHundredth | 9 |  |
| seLengthThousandth | 10 |  |
| seLengthRod | 11 |  |
| seLengthPole | 12 |  |
| seLengthChain | 13 |  |
| seLengthFurlong | 14 |  |
| seLengthMeter | 15 |  |
| seLengthCentimeter | 16 |  |
| seLengthMillimeter | 17 |  |
| seLengthKilometer | 18 |  |
| seLengthNanometer | 19 |  |

## VentDraftSideConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants that specify vent draft side.

| Name | Value | Description |
|---|---|---|
| seVentDraftSideOutward | 5 |  |
| seVentDraftSideInward | 4 |  |

## VentExtentSideConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants that specify vent extent side.

| Name | Value | Description |
|---|---|---|
| seVentSketchPlaneNormalSide | 2 |  |
| seVentReverseSketchPlaneNormalSide | 1 |  |

## VentExtentTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants that specify vent extent type.

| Name | Value | Description |
|---|---|---|
| seVentExtentTypeThroughNext | 14 |  |
| seVentExtentTypeThroughAll | 16 |  |
| seVentExtentTypeFinite | 13 |  |
| seVentExtentToKeyPoint | 72 |  |

## WebNetworkFeatureConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

WebNetwork Feature Constants

| Name | Value | Description |
|---|---|---|
| seWebNormal | 1 |  |
| seWebReverseNormal | 2 |  |
| seWebExtendToNext | 3 |  |
| seWebExtendFinite | 4 |  |
| seWebProfileExtend | 5 |  |
| seWebProfileNoExtend | 6 |  |

## WeldmentGlobalConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seWeldmentGlobalDensity | 1 |  |
| seWeldmentGlobalAccuracyForDensity | 2 |  |
| seWeldmentGlobalBeadsDensity | 3 |  |
| seWeldmentGlobalMaterial | 4 |  |
| seWeldmentGlobalBeadMaterial | 5 |  |
| seWeldmentGlobalAutomaticUpdate | 6 |  |
| seWeldmentGlobalUpdatePhysicalPropertiesOnSave | 7 |  |

## WeldmentLinkStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seLinkOK | 1 |  |
| seLinkOutOfDate | 2 |  |
| seLinkBroken | 3 |  |

## WeldmentSectionTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seWeldmentSectionTypeComponent | 0 |  |
| seWeldmentSectionTypeSurfacePrep | 1 |  |
| seWeldmentSectionTypeBead | 2 |  |
| seWeldmentSectionTypeMachining | 3 |  |

## seCopytoPMIConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

CopytoPMI Constants

| Name | Value | Description |
|---|---|---|
| seCopytoPMIConstantsDimension | 1 | Select Dimension for copy to PMI |
| seCopytoPMIConstantsAnnotation | 2 | Select Annotation for copy to PMI |
| seCopytoPMIConstantsAll | 3 | Select Dimension and Annotation for copy to PMI |

