# SolidEdgeFrameworkSupport — enums

## AnchorPointLocationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igAnchorPointTopLeft | 0 |  |
| igAnchorPointTopCenter | 1 |  |
| igAnchorPointTopRight | 2 |  |
| igAnchorPointMiddleLeft | 3 |  |
| igAnchorPointMiddleCenter | 4 |  |
| igAnchorPointMiddleRight | 5 |  |
| igAnchorPointBottomLeft | 6 |  |
| igAnchorPointBottomCenter | 7 |  |
| igAnchorPointBottomRight | 8 |  |

## AngularDimensionQuadrantConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Angular dimension quadrant

| Name | Value | Description |
|---|---|---|
| igFirstQuadrant | 0 | Angular dimension quadrant: First Quadrant |
| igSecondQuadrant | 1 | Angular dimension quadrant: Second Quadrant |
| igThirdQuadrant | 2 | Angular dimension quadrant: Third Quadrant |
| igFourthQuadrant | 3 | Angular dimension quadrant: Fourth Quadrant |
| igMajorQuadrant | 4 | Angular dimension quadrant: Major Quadrant |

## Boundary2dStateConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igBoundary2dUndefined | 0 |  |
| igBoundary2dUpToDate | 1 |  |
| igBoundary2dUnableToCompute | 2 |  |

## ComponentImageCreationModeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seAllVisible | 0 |  |
| seExplicit | 1 |  |

## ConnectorTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seLineConnector | 0 |  |
| seJumpConnector | 1 |  |
| seCornerConnector | 2 |  |
| seStepConnector | 3 |  |
| seGapConnector | 4 |  |

## CurveFitTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Used by the Curve.FitType property.

| Name | Value | Description |
|---|---|---|
| igLinestringFit | 0 | Linestring Fit. |
| igDirectFit | 1 | Direct Fit. |
| igLeastSquareFit | 2 | Least Square Fit. |

## CuttingPlaneLineDisplayStyleConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Cutting Plane Line constants for display style.

| Name | Value | Description |
|---|---|---|
| seThick | 1 | constant identifier for thick lines. |
| seThickCornersOnly | 2 | constant identifier for thick corners only. |
| seThickThin | 3 | constant identifier for thick ends with thin lines. |

## DimAngularCoordnateOrientationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Angular Coordinate Dimension Orientation

| Name | Value | Description |
|---|---|---|
| igDimAngCoordOrientClockwise | 0 | Angular Coordinate Dimension Clockwise |
| igDimAngCoordOrientCounterClockwise | 1 | Angular Coordinate Dimension Counter Clockwise |

## DimAngularUnitConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Angular Units

| Name | Value | Description |
|---|---|---|
| igDimStyleAngularDegMinSec | 1 | Deg-Min-Sec |
| igDimStyleAngularRadians | 2 | Radians |
| igDimStyleAngularDegrees | 3 | Degrees |

## DimAxisModeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Axis Modes

| Name | Value | Description |
|---|---|---|
| igDimAxisModeDefault | 1 | Corresponds to Horizontal/Vertical |
| igDimAxisModeImplied | 2 | Corresponds to By Two Points |
| igDimAxisModeExplicit | 3 | Corresponds to Use DimensionAxis |
| igDimAxisModeCoordinate | 4 | Corresponds to Use Coordinate System |

## DimBalloonDirTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Chained Balloon Direction Types

| Name | Value | Description |
|---|---|---|
| igDimBalloonDirectionLeft | 1 | Balloon Direction Left |
| igDimBalloonDirectionRight | 2 | Balloon Direction Right |
| igDimBalloonDirectionTop | 3 | Balloon Direction Top |
| igDimBalloonDirectionBottom | 4 | Balloon Direction Bottom |

## DimBalloonTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Balloon Types

| Name | Value | Description |
|---|---|---|
| igDimBalloonNone | 0 | Balloon None |
| igDimBalloonCircle | 1 | Balloon Circle Type |
| igDimBalloonNSided | 2 | Balloon N-Sided Type |
| igDimBalloonSquare | 3 | Balloon Square Type |
| igDimBalloonSquareRotated | 4 | Balloon Square Rotated Type |
| igDimBalloonHexHorizontal | 5 | Balloon Hexagon Horizontal Type |
| igDimBalloonHexVertical | 6 | Balloon Hexagon Vertical Type |
| igDimBalloonTriangle | 7 | Balloon Triangle Vertical Type |
| igDimBalloonTriangleRight | 8 | Balloon Triangle Right Type |
| igDimBalloonTriangleLeft | 9 | Balloon Triangle Left Type |
| igDimBalloonOval | 10 | Balloon Oval Type |
| igDimBalloonRectangle | 11 | Balloon Rectangle Type |
| igDimBalloonLowerLine | 18 | Balloon Lower Line Type |
| igDimBalloonRectangleMatchTextWidth | 19 | Balloon Rectangle Type (which matches with text width) |

## DimBreakPositionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Break Positions

| Name | Value | Description |
|---|---|---|
| igDimBreakRight | 1 | Break Position Right |
| igDimBreakCenter | 2 | Break Position Center |
| igDimBreakLeft | 3 | Break Position Left |
| igDimBreakAltCenter | 4 | Break Position Alternate Center |

## DimCalloutBalloonBreaklineDirectionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Breakline direction for callout and balloon

| Name | Value | Description |
|---|---|---|
| igDimCalloutBalloonBreaklineDirectionWest | 0 | West |
| igDimCalloutBalloonBreaklineDirectionNorth | 1 | North |
| igDimCalloutBalloonBreaklineDirectionEast | 2 | East |
| igDimCalloutBalloonBreaklineDirectionSouth | 3 | South |

## DimCalloutLeaderTextConnectionPointConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Connection point of callout text with leader or breakline

| Name | Value | Description |
|---|---|---|
| igDimCalloutLeaderTextConnectionPointDefaultLeft | 0 | Default left. Point on the left of callout to which breakline attaches by default while in placement mode |
| igDimCalloutLeaderTextConnectionPointTopLeft | 1 | Top Left |
| igDimCalloutLeaderTextConnectionPointTopCenter | 2 | Top Center |
| igDimCalloutLeaderTextConnectionPointTopRight | 3 | Top right |
| igDimCalloutLeaderTextConnectionPointDefaultRight | 4 | Default right. Point on the right of callout to which breakline attaches by default while in placement mode |
| igDimCalloutLeaderTextConnectionPointCenterRight | 5 | Center right |
| igDimCalloutLeaderTextConnectionPointBottomRight | 6 | Bottom right |
| igDimCalloutLeaderTextConnectionPointBottomCenter | 7 | Bottom Center |
| igDimCalloutLeaderTextConnectionPointBottomLeft | 8 | Bottom Left |
| igDimCalloutLeaderTextConnectionPointCenterLeft | 9 | Center left |

## DimCalloutTextWidthModeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Callout Text Width Mode Constants.

| Name | Value | Description |
|---|---|---|
| igDimCalloutFitToContent | 1 | Callout text width will automatically adjust to fit the content. |
| igDimCalloutFixedAutoAspectRatio | 2 | Callout text aspect ratio will automatically adjust to fit text into width specified by CalloutTextWidth. |
| igDimCalloutFixedWrapText | 3 | Callout text will wrap to fit text into width specified by CalloutTextWidth. |

## DimCenterlineTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Centerline Types

| Name | Value | Description |
|---|---|---|
| igDimCenterlineNormal | 1 | Normal |
| igDimCenterlineMidway | 2 | Midway |
| igDimCenterArcByCenterPoint | 3 | Center Arc By Center Point |
| igDimCenterArcBy2Arcs | 4 | Center Arc By 2 Arcs |

## DimChamferModeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Chamfer Dimension Modes

| Name | Value | Description |
|---|---|---|
| igDimChamferModeAlongAxis | 0 | Chamfer Dimension Along Axis |
| igDimChamferModePerpendicular | 1 | Chamfer Dimension Perpenducular |
| igDimChamferModeParallel | 2 | Chamfer Dimension Parallel |
| igDimChamferModeNotApplicable | 3 | Not a Chamfer Dimension |

## DimCommonOriginTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Common Origin Types

| Name | Value | Description |
|---|---|---|
| igDimStyleCommonOrigNone | 6 | Terminators None |
| igDimStyleCommonOrigDot | 7 | Terminators Dot |
| igDimStyleCommonOrigCircle | 8 | Terminators Circle |

## DimCoordTextPositionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Coordinate Text Position

| Name | Value | Description |
|---|---|---|
| igDimStyleCoordTextAbove | 1 | Text Position Above |
| igDimStyleCoordTextInLine | 2 | Text Position Inline |

## DimDMSRoundOffTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Angle Degree-Minute-Sec Round off

| Name | Value | Description |
|---|---|---|
| igDimStyleAngular10Degree | 1 | Degree-Minute-Sec Round off 10 Degree |
| igDimStyleAngular1Degree | 2 | Degree-Minute-Sec Round off 1 Degree |
| igDimStyleAngular10Minute | 3 | Degree-Minute-Sec Round off 10 Minute |
| igDimStyleAngular1Minute | 4 | Degree-Minute-Sec Round off 1 Minute |
| igDimStyleAngular10Second | 5 | Degree-Minute-Sec Round off 10 Second |
| igDimStyleAngular1Second | 6 | Degree-Minute-Sec Round off 1 Second |

## DimDatumPointTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Datum Point Types

| Name | Value | Description |
|---|---|---|
| igDimDatumPointCross | 1 | Point |
| igDimDatumPointCircle | 2 | Circle |
| igDimDatumPointRectangle | 3 | Rectangle |

## DimDatumTargetLeaderTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Datum Target Leader Types

| Name | Value | Description |
|---|---|---|
| igDimDatumTargetNearSide | 1 | Near Side |
| igDimDatumTargetFarSide | 2 | Far Side |

## DimDatumTargetTermTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Datum Target Terminator Type

| Name | Value | Description |
|---|---|---|
| igDimStyleDatumTargetTermHollow | 1 | Terminators Hollow |
| igDimStyleDatumTargetTermFilled | 2 | Terminators Filled |
| igDimStyleDatumTargetTermOpen | 3 | Terminators Open |
| igDimStyleDatumTargetTermBlank | 4 | Terminators Blank |

## DimDatumTargetTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Datum Target Type

| Name | Value | Description |
|---|---|---|
| igDimDatumTargetRegular | 1 | Regular Datum target |
| igDimDatumTargetMovable | 2 | Movable datum target |
| igDimDatumTargetAlignedMovable | 3 | Aligned Movable datum target |

## DimDatumTermTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Datum Terminator Type

| Name | Value | Description |
|---|---|---|
| igDimStyleDatumTermNormal | 1 | Datum Terminator Normal |
| igDimStyleDatumTermAnchor | 2 | Datum Terminator Anchor |
| igDimStyleDatumTermLine | 3 | Datum Terminator Line |
| igDimStyleDatumTermAnchorHollow | 4 | Datum Terminator Anchor hollow |

## DimDecimalRoundOffTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Decimal Round off

| Name | Value | Description |
|---|---|---|
| igDimStyleDecimal10 | 1 | Decimal Round off 10 |
| igDimStyleDecimal1 | 2 | Decimal Round off 1 |
| igDimStyleDecimal_1 | 3 | Decimal Round off .1 |
| igDimStyleDecimal_2 | 4 | Decimal Round off .12 |
| igDimStyleDecimal_3 | 5 | Decimal Round off .123 |
| igDimStyleDecimal_4 | 6 | Decimal Round off .1234 |
| igDimStyleDecimal_5 | 7 | Decimal Round off .12345 |
| igDimStyleDecimal_6 | 8 | Decimal Round off .123456 |
| igDimStyleDecimal_7 | 9 | Decimal Round off .1234567 |

## DimDelimiterTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Delimiter Types

| Name | Value | Description |
|---|---|---|
| igDimStyleDelimiterDot | 1 | Delimiter Dot |
| igDimStyleDelimiterComma | 2 | Delimiter Comma |
| igDimStyleDelimiterSpace | 3 | Delimiter Space |

## DimDispTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Display Types

| Name | Value | Description |
|---|---|---|
| igDimDisplayTypeNominal | 1 | Dimension Nominal |
| igDimDisplayTypeTolerance | 2 | Dimension Tolerance |
| igDimDisplayTypeClassfit | 3 | Dimension Class Fit |
| igDimDisplayTypeLimits | 4 | Dimension Limits |
| igDimDisplayTypeBasic | 5 | Dimension Basic |
| igDimDisplayTypeReference | 6 | Dimension Reference |
| igDimDisplayTypeBlank | 8 | Dimension Blank |
| igDimDisplayTypeClassPlusMinus | 9 | Dimension Class Plus Minus |
| igDimDisplayTypeHoleShaft | 10 | Display Hole and Shaft tolerance classes as Hole/Shaft. |
| igDimDisplayTypeFitWithLimits | 11 | Display the tolerance class along with the tolerance values in parentheses. |
| igDimDisplayTypeHoleCallout | 12 | Dimension Hole Callout. |
| igDimDisplayTypeHoleShaftTolOnly | 13 | Display Hole and Shaft tolerance classes as tolerance values. |
| igDimDisplayTypeHoleShaftWithTol | 14 | Display Hole and Shaft tolerance classes along with tolerance values in parentheses. |
| igDimDisplayTypeUnitTolerance | 15 | Dimension Unit Tolerance. |

## DimDualUnitPositionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants for Dual Unit Position

| Name | Value | Description |
|---|---|---|
| igDimStyleDualUnitPositionAsBelowPrimary | 1 | Below Primary |
| igDimStyleDualUnitPositionAsBesidePrimary | 2 | Beside Primary |

## DimFCFLeaderTextConnectionPointConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Connection point of FCF text with leader or breakline

| Name | Value | Description |
|---|---|---|
| igDimFCFLeaderTextConnectionPointCenter | 0 | Center. Only valid when Breakline is FALSE. |
| igDimFCFLeaderTextConnectionPointMiddleLeft | 1 | Middle Left |
| igDimFCFLeaderTextConnectionPointTopLeft | 2 | Top Left |
| igDimFCFLeaderTextConnectionPointTopMiddle | 3 | Top Middle |
| igDimFCFLeaderTextConnectionPointTopRight | 4 | Top Right |
| igDimFCFLeaderTextConnectionPointMiddleRight | 5 | Middle Right |
| igDimFCFLeaderTextConnectionPointBottomRight | 6 | Bottom Right |
| igDimFCFLeaderTextConnectionPointBottomMiddle | 7 | Bottom Middle |
| igDimFCFLeaderTextConnectionPointBottomLeft | 8 | Bottom Left |

## DimFCFOrientationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Feature control frame orientation

| Name | Value | Description |
|---|---|---|
| igDimFCFOrientationVertical | 0 | Vertical |
| igDimFCFOrientationHorizontal | 1 | Horizontal |
| igDimFCFOrientationPerpendicular | 2 | Perpendicular |
| igDimFCFOrientationParallel | 3 | Parallel |

## DimFractionRoundOffTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Fraction Round off

| Name | Value | Description |
|---|---|---|
| igDimStyleFraction_1 | 1 | Fraction Round off 1 |
| igDimStyleFraction_2 | 2 | Fraction Round off 1/2 |
| igDimStyleFraction_4 | 3 | Fraction Round off 1/4 |
| igDimStyleFraction_8 | 4 | Fraction Round off 1/8 |
| igDimStyleFraction_16 | 5 | Fraction Round off 1/16 |
| igDimStyleFraction_32 | 6 | Fraction Round off 1/32 |
| igDimStyleFraction_64 | 7 | Fraction Round off 1/64 |

## DimGostWeldPermanentJointTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

GOST Weld Permanent Joint Type

| Name | Value | Description |
|---|---|---|
| igDimGostWeldPermJointAdhesive | 0 | Adhesive |
| igDimGostWeldPermJointSolder | 1 | Solder |
| igDimGostWeldPermJointStitch | 2 | Stitch |
| igDimGostWeldPermJointBracket | 3 | Bracket |
| igDimGostWeldPermJointAngled | 4 | Angled |

## DimGostWeldTerminatorTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

GOST Weld Terminator Side Type

| Name | Value | Description |
|---|---|---|
| igDimGostWeldTerminatorSameSide | 0 | Same side |
| igDimGostWeldTerminatorOtherSide | 1 | Other side |
| igDimGostWeldTerminatorFullArrow | 2 | Full arrow head |

## DimGroupMemberTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Group Type

| Name | Value | Description |
|---|---|---|
| seDimNotAGroupMember | 1 | Dimension Not A Group Member |
| seDimStackGroupMember | 2 | Dimension Stack Group Member |
| seDimChainGroupMember | 3 | Dimension Chain Group Member |
| seDimCoordinateGroupMember | 4 | Dimension Coordinate Group Member |

## DimHoleShaftSeparatorTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants for Hole Shaft Separator

| Name | Value | Description |
|---|---|---|
| igDimStyleShowHoleShaftSeparatorTypeAsSlash | 1 | Slash |
| igDimStyleShowHoleShaftSeparatorTypeAsSeparator | 2 | Separator |
| igDimStyleShowHoleShaftSeparatorTypeAsSpace | 3 | Space |

## DimItemNumDirConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Defines item numbers of balloons connected to alignment shape and part list based on the order in which balloons are placed around the drawing view.

| Name | Value | Description |
|---|---|---|
| igDimItemNumberDirectionNone | 0 | None |
| igDimItemNumberDirectionClockwise | 1 | Clockwise direction |
| igDimItemNumberDirectionCounterClockwise | 2 | Counter clockwise direction |

## DimLimitTextArrangmentConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Limit Text Arrangment

| Name | Value | Description |
|---|---|---|
| igDimStyleLimitTextHorizontal | 1 | Limit Text Horizontal |
| igDimStyleLimitTextVertical | 2 | Limit Text  Vertical |

## DimLineDisplayTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Line Display Type

| Name | Value | Description |
|---|---|---|
| igDimStyleDimLineNone | 0 | Dimension Line Display None |
| igDimStyleDimLineOrig | 1 | Dimension Line Display Origin |
| igDimStyleDimLineMeas | 2 | Dimension Line Display Measure |
| igDimStyleDimLineBoth | 3 | Dimension Line Display Both |

## DimLinearUnitConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Linear Units

| Name | Value | Description |
|---|---|---|
| igDimStyleLinearFtIn | 1 | Feet - Inches |
| igDimStyleLinearMeters | 2 | Meters |
| igDimStyleLinearMM | 3 | MM |
| igDimStyleLinearCM | 4 | CM |
| igDimStyleLinearInches | 5 | Inches |
| igDimStyleLinearFeet | 6 | Feet |

## DimNTSTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension NTS Type

| Name | Value | Description |
|---|---|---|
| igDimStyleNTSNone | 1 | NTS None |
| igDimStyleNTSUnderline | 2 | NTS Underline |
| igDimStyleNTSZigzag | 3 | NTS Zigzag |

## DimOffsetLeaderTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Offset Leader Type

| Name | Value | Description |
|---|---|---|
| igDimStyleOffsetLeaderLine | 1 | Offset Leader Line |

## DimProjArcConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Radial Projection Arc

| Name | Value | Description |
|---|---|---|
| igDimProjArcNone | 1 | Projection Arc None |
| igDimProjArcStart | 2 | Projection Arc From StartPt |
| igDimProjArcEnd | 3 | Projection Arc From EndPt |

## DimProjDisplayTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Projection Line Display Types

| Name | Value | Description |
|---|---|---|
| igDimStyleProjLineNone | 0 | Projection Line Display None |
| igDimStyleProjLineOrig | 1 | Projection Line Display Origin |
| igDimStyleProjLineMeas | 2 | Projection Line Display Measure |
| igDimStyleProjLineBoth | 3 | Projection Line Display Both |

## DimProjTolZonePositionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Projection Tolerance Zone Type

| Name | Value | Description |
|---|---|---|
| igDimStyleProjTolZoneInLine | 1 | Projection Tolerance Zone InLine |
| igDimStyleProjTolZoneBelow | 2 | Projection Tolerance Zone Below |

## DimReattachStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Reattach Status

| Name | Value | Description |
|---|---|---|
| igDimReattachSucceeded | 0 | Dimension Reattach Succeeded |
| igDimReattachFailed | 1 | Dimension Reattach Failed |

## DimRoundOffTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Round Off Types

| Name | Value | Description |
|---|---|---|
| igDimStyleDecimal | 1 | Decimal |
| igDimStyleFraction | 2 | Fraction |

## DimRoundUpTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension RoundUp Types

| Name | Value | Description |
|---|---|---|
| igDimStyleRoundUpAll | 1 | RoundUp All Digits |
| igDimStyleRoundUpOdd | 2 | RoundUp Odd Digits |

## DimScaleModeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Scale Modes

| Name | Value | Description |
|---|---|---|
| igDimStyleScaleManual | 0 | Scale Manual |
| igDimStyleScaleAutomatic | 1 | Scale Automatic |

## DimStackFractionSizeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Stack Fraction Size

| Name | Value | Description |
|---|---|---|
| igDimStyleFractSize50 | 1 | Fraction size 50 |
| igDimStyleFractSize60 | 2 | Fraction size 60 |
| igDimStyleFractSize66 | 3 | Fraction size 66 |
| igDimStyleFractSize70 | 4 | Fraction size 70 |
| igDimStyleFractSize75 | 5 | Fraction size 75 |
| igDimStyleFractSize80 | 6 | Fraction size 80 |
| igDimStyleFractSize90 | 7 | Fraction size 90 |
| igDimStyleFractSize100 | 8 | Fraction size 100 |

## DimStackFractionTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Stack Fraction Types

| Name | Value | Description |
|---|---|---|
| igDimStyleFractionStacked | 1 | Fraction type stacked |
| igDimStyleFractionSkewed | 2 | Fraction type skewed |
| igDimStyleFractionLinear | 3 | Fraction type linear |

## DimStatusConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Status

| Name | Value | Description |
|---|---|---|
| seDimStatusDetached | 1 | Dimension Detached |
| seDimStatusError | 2 | Dimension Error |
| seDimStatusDriving | 3 | Dimension Driving |
| seDimStatusDriven | 4 | Dimension Driven |
| seOneEndDetached | 5 | Dimension End Detached |
| seNonDrivablePMI | 6 | Dimension (PMI) that cannot drive the model |

## DimStyleDatumFrameShapeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Datum Frame shape

| Name | Value | Description |
|---|---|---|
| igDimStyleDatumFrameShapeRectangle | 1 | Rectangle |
| igDimStyleDatumFrameShapeCircle | 2 | Circle |

## DimStyleSecondaryUnitSeparatorConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Secondary Unit Separator

| Name | Value | Description |
|---|---|---|
| igDimStyleSecondaryUnitSeparatorNothing | 0 | Nothing |
| igDimStyleSecondaryUnitSeparatorParenthesis | 1 | Parenthesis |
| igDimStyleSecondaryUnitSeparatorBrackets | 2 | Brackets |

## DimStyleSymbolFontConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Symbol Font

| Name | Value | Description |
|---|---|---|
| igDimStyleSymbolFontANSI | 1 | ANSI Symbol Fonts |
| igDimStyleSymbolFontISO | 2 | ISO Symbol Fonts |

## DimSurfTextureLaySymTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Surface Finish Texture Lay Symbol Types

| Name | Value | Description |
|---|---|---|
| igDimSurfaceFinishLayNone | 1 | None |
| igDimSurfaceFinishLayPerpendicular | 2 | Perpendicular |
| igDimSurfaceFinishLayVtParallel | 3 | Parallel Vertical |
| igDimSurfaceFinishLayHzParallel | 4 | Parallel Horizontal |
| igDimSurfaceFinishLayCrossed | 5 | Crossed |
| igDimSurfaceFinishLayCircular | 6 | Circular |
| igDimSurfaceFinishLayRadial | 7 | Radial |
| igDimSurfaceFinishLayParticulate | 8 | Particulate |
| igDimSurfaceFinishLayMulti | 9 | Multi |

## DimSurfTextureSymTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Surface Finish Texture Symbol Types

| Name | Value | Description |
|---|---|---|
| igDimSurfaceFinishBasic | 1 | Basic |
| igDimSurfaceFinishMachined | 2 | Machined |
| igDimSurfaceFinishNoMaterialRemoval | 3 | No Material Removal |
| igDimSurfaceFinishBasicHz | 4 | Basic With Horizontal |
| igDimSurfaceFinishMachinedHz | 5 | Machined With Horizontal |
| igDimSurfaceFinishNoMaterialRemovalHz | 6 | No Material Removal With Horizontal |
| igDimSurfaceFinishTriangle | 7 | Triangle |
| igDimSurfaceFinishTriangle2 | 8 | Triangle (2) |
| igDimSurfaceFinishTriangle3 | 9 | Triangle (3) |
| igDimSurfaceFinishTriangle4 | 10 | Triangle (4) |
| igDimSurfaceFinishMachined2 | 11 | Machined (2) |
| igDimSurfaceFinishMachined3 | 12 | Machined (3) |
| igDimSurfaceFinishMachined4 | 13 | Machined (4) |
| igDimSurfaceFinishMachinedHz2 | 14 | Machined With Horizontal (2) |
| igDimSurfaceFinishMachinedHz3 | 15 | Machined With Horizontal (3) |
| igDimSurfaceFinishMachinedHz4 | 16 | Machined With Horizontal (4) |
| igDimSurfaceFinishNoWorkingSurface | 17 | No Working Surface |
| igDimSurfaceFinishISOBasicHz | 18 | ISO Basic |
| igDimSurfaceFinishISOMachinedHz | 19 | ISO Machined With Horizontal |
| igDimSurfaceFinishISONoMaterialRemovalHz | 20 | ISO No Material Removal With Horizontal |
| igDimSurfaceFinishISOMachinedHz2 | 21 | ISO Machined With Horizontal (2) |
| igDimSurfaceFinishISOMachinedHz3 | 22 | ISO Machined With Horizontal (3) |
| igDimSurfaceFinishISOMachinedHz4 | 23 | ISO Machined With Horizontal (4) |

## DimSymbolPositionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Symbol Positions

| Name | Value | Description |
|---|---|---|
| igDimStyleSymbolNone | 1 | Symbol None |
| igDimStyleSymbolBefore | 2 | Symbol Before |
| igDimStyleSymbolAfter | 3 | Symbol After |

## DimTermDisplayTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Terminators Display Type

| Name | Value | Description |
|---|---|---|
| igDimStyleTermNone | 0 | Terminators Display None |
| igDimStyleTermOrig | 1 | Terminators Display Origin |
| igDimStyleTermMeas | 2 | Terminators Display Measure |
| igDimStyleTermBoth | 3 | Terminators Display Both |

## DimTermTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Terminators Types

| Name | Value | Description |
|---|---|---|
| igDimStyleTermHollow | 1 | Terminators Hollow |
| igDimStyleTermFilled | 2 | Terminators Filled |
| igDimStyleTermOpen | 3 | Terminators Open |
| igDimStyleTermSlash | 4 | Terminators Slash |
| igDimStyleTermBackSlash | 5 | Terminators Back Slash |
| igDimStyleTermBlank | 6 | Terminators Blank |
| igDimStyleTermDot | 7 | Terminators Dot |
| igDimStyleTermCircle | 8 | Terminators Circle |
| igDimStyleTermUserDefined | 9 | Terminators User Defined |
| igDimStyleTermAnchor | 10 | Terminators Anchor |
| igDimStyleTermToolPoint | 11 | Terminators Tool Point |
| igDimStyleTermLine | 12 | Terminators Line |
| igDimStyleTermAnchorHollow | 13 | Terminators Anchor Hollow |
| igDimStyleTermDoubleArrowHollow | 14 | Terminators Double Arrow Hollow |
| igDimStyleTermDoubleArrowFilled | 15 | Terminators Double Arrow Filled |
| igDimStyleTermDoubleArrowOpen | 16 | Terminators Double Arrow Open |

## DimTextFontStyleConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Text Font Styles

| Name | Value | Description |
|---|---|---|
| igDimStyleFontNormal | 1 | Text Font Normal |
| igDimStyleFontBold | 2 | Text Font Bold |
| igDimStyleFontItalic | 3 | Text Font Italic |
| igDimStyleFontItalicBold | 4 | Text Font Italic Bold |

## DimTextOrientationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Text Orientation

| Name | Value | Description |
|---|---|---|
| igDimStyleTextHorizontal | 1 | Text Horizontal |
| igDimStyleTextVertical | 2 | Text Vertical |
| igDimStyleTextParallel | 3 | Text Parallel |
| igDimStyleTextPerpendicular | 4 | Text Perpendicular |

## DimTextPositionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Text Position

| Name | Value | Description |
|---|---|---|
| igDimStyleTextAbove | 1 | Text Position Above |
| igDimStyleTextEmbedded | 2 | Text Position Below |

## DimToleranceTextHorizontalAlignOptionsConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants for Tolerance Text Horizontal Alignemnt

| Name | Value | Description |
|---|---|---|
| igDimStyleToleranceTextHorizontalAlignBySign | 1 | Sign |
| igDimStyleToleranceTextHorizontalAlignByDecimalPoint | 2 | Decimal point |

## DimTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Types

| Name | Value | Description |
|---|---|---|
| igDimTypeLinear | 1 | Linear Dimension |
| igDimTypeRadial | 2 | Radial Dimension |
| igDimTypeAngular | 3 | Angular Dimension |
| igDimTypeRDiameter | 4 | Radial Diameter Dimension |
| igDimTypeCDiameter | 5 | Circular Diameter Dimension |
| igDimTypeArcLength | 6 | Arc Length Dimension |
| igDimTypeArcAngle | 7 | Arc Angle Dimension |
| igDimTypeCoordinate | 8 | Coordinate Dimension |
| igDimTypeSDiameter | 9 | Symmetrical Diameter Dimension |
| igDimTypeChamfer | 10 | Symmetrical Diameter Dimension |
| igDimTypeAngularCoordinate | 11 | Angular Coordinate Dimension |
| igDimTypeCurveLength | 12 | Curve Length Dimension |

## DimViewCPLCaptionLocationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Cutting Plane Caption Location

| Name | Value | Description |
|---|---|---|
| igDimViewCPLCaptionLocationFrom | 1 | Caption at Direction Line Connected End |
| igDimViewCPLCaptionLocationOn | 2 | Caption at Cutting Plane End |
| igDimViewCPLCaptionLocationTo | 3 | Caption at Direction Line Open End |
| igDimViewCPLCaptionLocationOutsideOpenEnd | 4 | Caption at Direction Line Outside Open End |

## DimViewCaptionLocationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Drawing View Caption Location

| Name | Value | Description |
|---|---|---|
| igDimViewCaptionLocationTop | 1 | Caption Display at Top of Drawing View |
| igDimViewCaptionLocationBottom | 2 | Caption Display at Bottom of Drawing View |

## DimViewCuttingPlaneDisplayTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension View Cutting Plane Display Type

| Name | Value | Description |
|---|---|---|
| igDimViewCuttingPlaneLineDisplayTo | 1 | View Cutting Plane Display To |
| igDimViewCuttingPlaneLineDisplayFrom | 2 | View Cutting Plane Display From |

## DimViewPlaneDisplayTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension View Plane Display Type

| Name | Value | Description |
|---|---|---|
| igDimViewPlaneLineDisplaySingle | 1 | Dimension View Plane Display Single |
| igDimViewPlaneLineDisplayDouble | 2 | Dimension View Plane Display Double |

## DimWeldDashLineTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Weld Dash Line Types

| Name | Value | Description |
|---|---|---|
| igDimWeldDashLineNone | 0 | Weld Dash None |
| igDimWeldDashLineAbove | 1 | Weld Dash Above |
| igDimWeldDashLineBelow | 2 | Weld Dash Below |

## DimWeldModifierConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igDimWeldModifierNone | 0 |  |
| igDimWeldTopThreeSided | 1 |  |
| igDimWeldBottomThreeSided | 2 |  |

## DimWeldTailTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Weld Tail Type

| Name | Value | Description |
|---|---|---|
| igDimWeldTailNone | 0 | None |
| igDimWeldTailOpen | 1 | Open |
| igDimWeldTailClosed | 2 | Closed |

## DimWeldTreatmentTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Weld Treatement Types

| Name | Value | Description |
|---|---|---|
| igDimWeldTreatmentNone | 0 | None |
| igDimWeldTreatmentFlush | 1 | Flush |
| igDimWeldTreatmentConcave | 2 | Concave |
| igDimWeldTreatmentConvex | 3 | Convex |
| igDimWeldTreatmentSmoothBlend | 4 | Smooth Blend |
| igDimWeldTreatmentPermBacking | 5 | Permanent Backing |
| igDimWeldTreatmentRemBacking | 6 | Removable Backing |

## DimWeldTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Weld Types

| Name | Value | Description |
|---|---|---|
| igDimWeldTypeNone | 0 | None |
| igDimWeldTopFillet | 1 | Top Fillet |
| igDimWeldTopSpot | 2 | Top Spot |
| igDimWeldTopSeam | 3 | Top Seam |
| igDimWeldTopBevel | 4 | Top Bevel |
| igDimWeldTopVGroove | 5 | Top V Groove |
| igDimWeldTopSlot | 6 | Top Slot |
| igDimWeldTopSquare | 7 | Top Square |
| igDimWeldTopUGroove | 8 | Top U Groove |
| igDimWeldTopFlangeEdge | 9 | Top Flange-Edge |
| igDimWeldTopFlangeCorner | 10 | Top Flange-Corner |
| igDimWeldTopBacking | 11 | Top Backing |
| igDimWeldTopJGroove | 12 | Top J Groove |
| igDimWeldTopFlareV | 13 | Top Flare-V |
| igDimWeldTopFlareBevel | 14 | Top Flare-Bevel |
| igDimWeldTopSurfacing | 15 | Top Surfacing |
| igDimWeldTopSteepFlankedBevel | 16 | Top Steep Flanked Bevel |
| igDimWeldTopSteepFlankedV | 17 | Top Steep Flanked V |
| igDimWeldTopEdgeWeld | 18 | Top Edge Weld |
| igDimWeldTopSurfaceJoint | 19 | Top Surface Joint |
| igDimWeldTopInclinedJoint | 20 | Top Inclined Joint |
| igDimWeldTopFoldJoint | 21 | Top Fold Joint |
| igDimWeldTopSingleVButt | 43 | Top Single-V Butt |
| igDimWeldTopSingleBevelButt | 44 | Top Single-Bevel Butt |
| igDimWeldBottomFillet | 22 | Bottom Fillet |
| igDimWeldBottomSpot | 23 | Bottom Spot |
| igDimWeldBottomSeam | 24 | Bottom Seam |
| igDimWeldBottomBevel | 25 | Bottom Bevel |
| igDimWeldBottomVGroove | 26 | Bottom V Groove |
| igDimWeldBottomSlot | 27 | Bottom Slot |
| igDimWeldBottomSquare | 28 | Bottom Square |
| igDimWeldBottomUGroove | 29 | Bottom U Groove |
| igDimWeldBottomFlangeEdge | 30 | Bottom Flange-Edge |
| igDimWeldBottomFlangeCorner | 31 | Bottom Flange-Corner |
| igDimWeldBottomBacking | 32 | Bottom Backing |
| igDimWeldBottomJGroove | 33 | Bottom J Groove |
| igDimWeldBottomFlareV | 34 | Bottom Flare-V |
| igDimWeldBottomFlareBevel | 35 | Bottom Flare-Bevel |
| igDimWeldBottomSurfacing | 36 | Bottom Surfacing |
| igDimWeldBottomSteepFlankedBevel | 37 | Bottom Steep Flanked Bevel |
| igDimWeldBottomSteepFlankedV | 38 | Bottom Steep Flanked V |
| igDimWeldBottomEdgeWeld | 39 | Bottom Edge Weld |
| igDimWeldBottomSurfaceJoint | 40 | Bottom Surface Joint |
| igDimWeldBottomInclinedJoint | 41 | Bottom Inclined Joint |
| igDimWeldBottomFoldJoint | 42 | Bottom Fold Joint |
| igDimWeldBottomSingleVButt | 45 | Bottom Single-V Butt |
| igDimWeldBottomSingleBevelButt | 46 | Bottom Single-Bevel Butt |
| igDimWeldXSpot | 51 | X Spot |
| igDimWeldCenterSpot | 52 | Center Spot |
| igDimWeldCenterSeam | 53 | Center Seam |
| igDimWeldTopCompoundSquareGroove | 54 | Top Compound Square Groove |
| igDimWeldTopCompoundJGroove | 55 | Top Compound J Groove |
| igDimWeldTopCompoundBevel | 56 | Top Compound Bevel |
| igDimWeldTopCompoundFlareBevel | 57 | Top Compound Flare Bevel |
| igDimWeldBotCompoundSquareGroove | 58 | Bottom Compound Square Groove |
| igDimWeldBotCompoundJGroove | 59 | Bottom Compound J Groove |
| igDimWeldBotCompoundBevel | 60 | Bottom Compound Bevel |
| igDimWeldBotCompoundFlareBevel | 61 | Bottom Compound Flare Bevel |
| igDimWeldTopMeltThrough | 62 | Top Melt-Through |
| igDimWeldBottomMeltThrough | 63 | Bottom Melt-Through |
| igDimWeldJISSeam | 64 | JIS Seam |
| igDimWeldTopKeyhole | 65 | Top Keyhole |
| igDimWeldBottomKeyhole | 66 | Bottom Keyhole |
| igDimWeldTopScarf | 67 | Top Scarf |
| igDimWeldBottomScarf | 68 | Bottom Scarf |
| igDimWeldJISStud | 69 | JIS Stud |
| igDimWeldTopContinuationFillet | 70 | Top Continuation Fillet |
| igDimWeldBottomContinuationFillet | 71 | Bottom Continuation Fillet |
| igDimWeldDoubleBevelButt | 72 | Double Bevel Butt |
| igDimWeldTopGroove | 73 | Top Groove |
| igDimWeldBottomGroove | 74 | Bottom Groove |
| igDimWeldTopHYWeld | 75 | Top HYWeld |
| igDimWeldBottomHYWeld | 76 | Bottom HYWeld |
| igDimWeldDoubleBevelButtAlt | 77 | Double bevel butt (ISO2553_alternate) |
| igDimWeldTopSingleUButt | 78 | Top Single-U Butt weld with V root |
| igDimWeldBottomSingleUButt | 79 | Bottom Single-U Butt weld with V root |
| igDimWeldTopPermRemBacking | 80 | Top Permanent/removable Backing |
| igDimWeldBottomPermRemBacking | 81 | Bottom Permanent/removable Backing |
| igDimWeldTopConsumableInsert | 82 | Top Consumable Insert |
| igDimWeldBottomConsumableInsert | 83 | Bottom Consumable Insert |
| igDimWeldTopCompoundFlareBevelDashed | 84 | Top Compound Flare Bevel (AWS D1.1) |
| igDimWeldBotCompoundFlareBevelDashed | 85 | Bottom Compound Flare Bevel (AWS D1.1) |
| igDimWeldResistanceSeam | 86 | Resistance Seam |
| igDimWeldResistanceSpot | 87 | Resistance Spot |

## DimensionOrientationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Dimension Orientation

| Name | Value | Description |
|---|---|---|
| igOrientationHorizontal | 0 | Horizontal Orientation |
| igOrientationVertical | 1 | Vertical Orientation |

## DisplayTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Predefined Values for DisplayType

| Name | Value | Description |
|---|---|---|
| igDisplayTypeContents | 1 | Show Contents |
| igDisplayTypeIcon | 2 | Show Icon |
| igDisplayTypeThumbnail | 3 | Show Thumbnail |

## DrawingViewAnnotationTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Drawing View Annotation Type constants for defining captions.

| Name | Value | Description |
|---|---|---|
| seCuttingPlane | 1 | constant identifier for Cutting Planes. |
| seViewingPlane | 2 | constant identifier for Viewing Planes. |
| seDetailEnvelope | 3 | constant identifier for Detail Envelopes. |

## DrawingViewCaptionTextAlignment

*enum* · `{00000000-0000-0000-0000-000000000000}`

Drawing View Caption Text Alignment constants

| Name | Value | Description |
|---|---|---|
| seTextAlignmentLeft | 1 | Align left. |
| seTextAlignmentCenter | 2 | Align center. |
| seTextAlignmentRight | 3 | Align right. |

## DrawingViewCaptionTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Drawing View Type constants for defining captions.

| Name | Value | Description |
|---|---|---|
| sePrincipalView | 1 | constant identifier for Principal Views. |
| seSectionView | 2 | constant identifier for Section Views. |
| seAuxiliaryView | 3 | constant identifier for Auxiliary Views. |
| seDetailView | 4 | constant identifier for Detail Views. |
| se2DModelView | 5 | constant identifier for 2D Model Views. |
| seNailboardView | 6 | constant identifier for Nailboard Views. |

## DrawingViewStyleSheetNumberLocationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants for Sheet Number Location for cutting planes and view planes.

| Name | Value | Description |
|---|---|---|
| seLeftArrow | 1 | Sheet Number Location at left arrow. |
| seRightArrow | 2 | Sheet Number Location at right arrow. |
| seBothArrows | 3 | Sheet Number Location at both arrows |

## DynamicGridSpacingConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Grid Spacing Constants

| Name | Value | Description |
|---|---|---|
| igDynamicGridFine | 0 | Fine Grid |
| igDynamicGridNormal | 1 | Normal Grid |
| igDynamicGridCoarse | 2 | Coarse Grid |

## FrameShapeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Predefined Values for FrameShape

| Name | Value | Description |
|---|---|---|
| igRectangularFrame | 1 | Rectangular |
| igEllipticalFrame | 2 | Elliptical |

## Geom2dFormConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Form Constants

| Name | Value | Description |
|---|---|---|
| igGeom2dFormUnknown | 0 | Form Unknown |
| igGeom2dFormOpen | 1 | Form Open |
| igGeom2dFormClosed | 2 | Form Closed |
| igGeom2dFormClosedWithTangents | 3 | Form Closed With Tangents |
| igGeom2dFormClosedWithCurvature | 4 | Form Closed With Curvature |
| igGeom2dFormClosedWithTorsion | 5 | Form Closed With Torsion |
| igGeom2dFormClosedPeriodic | 6 | Form Closed Periodic |

## Geom2dOrientationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Orientation Constants

| Name | Value | Description |
|---|---|---|
| igGeom2dOrientClockwise | 0 | Objects drawn Clockwise |
| igGeom2dOrientCounterClockwise | 1 | Objects drawn Counter Clockwise |

## Geom2dScopeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Scope Constants

| Name | Value | Description |
|---|---|---|
| igGeom2dScopeUnknown | 0 | Scope Unknown |
| igGeom2dScopePlaner | 1 | Scope Planer |
| igGeom2dScopeColinear | 2 | Scope Colinear |
| igGeom2dScopeDegenerate | 3 | Scope Degenerate |
| igGeom2dScopeNonplaner | 4 | Scope Nonplaner |

## GridTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Grid Type Constants

| Name | Value | Description |
|---|---|---|
| igGridDynamic | 0 | Dynamic Grid |
| igGridStatic | 1 | Static Grid |

## HandleType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Handle Type Constants

| Name | Value | Description |
|---|---|---|
| igHandleNone | 0 | Handle Type - None |
| igHandleReadOnly | 1 | Handle Type - Read Only |
| igHandleWriteable | 2 | Handle Type - Writeable |
| igHandleInvisible | 4 | Handle Type - Invisible |
| igHandleRotate | 8 | Handle Type - Rotate |
| igHandleConnectedToNext | 16 | Handle Type - Connected to Next |
| igHandleConnectedToPrevious | 32 | Handle Type - Connected to Previous |

## LayoutElementTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| igTemplateEditor3DView | 1 |  |
| igTemplateEditorViewCarousel | 2 |  |
| igTemplateEditorBOMTable | 3 |  |
| igTemplateEditorPDFText | 4 |  |

## PMIEditDirectionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Enumerates the PMI dimension edit direction – will be used to set the edit direction of locked PMI dimensions

| Name | Value | Description |
|---|---|---|
| seMoveOriginParent | 1 | Notify the locked PMI dimension to move the origin parent on edit value |
| seMoveMeasureParent | 2 | Notify the locked PMI dimension to move the measure parent on edit value |
| seMoveParentsSymmetrically | 3 | Notify the locked PMI dimension to move the parents symmetrically on edit value |

## PMIModelViewStandardOrientationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

PMI Model View Standard View Orientation

| Name | Value | Description |
|---|---|---|
| sePMIModelViewFront | 0 | PMI Model View Standard View Front |
| sePMIModelViewBack | 1 | PMI Model View Standard View Back |
| sePMIModelViewLeft | 2 | PMI Model View Standard View Left |
| sePMIModelViewRight | 3 | PMI Model View Standard View Right |
| sePMIModelViewTop | 4 | PMI Model View Standard View Top |
| sePMIModelViewBottom | 5 | PMI Model View Standard View Bottom |
| sePMIModelViewDimetric | 6 | PMI Model View Standard View Dimetric |
| sePMIModelViewIsometric | 7 | PMI Model View Standard View Isometric |
| sePMIModelViewTrimetric | 8 | PMI Model View Standard View Trimetric |

## PMIRenderModeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

PMI Model View Render Mode

| Name | Value | Description |
|---|---|---|
| sePMIModelViewRenderModeNone | 0 | PMI Model View Render Mode None |
| sePMIModelViewRenderModeVisibleEdges | 1 | PMI Model View Render Mode Visible Edges |
| sePMIModelViewRenderModeVisibleAndHiddenEdges | 2 | PMI Model View Render Mode Visible and Hidden Edges |
| sePMIModelViewRenderModeShaded | 3 | PMI Model View Render Mode Shaded |
| sePMIModelViewRenderModeShadedWithVisibleEdges | 4 | PMI Model View Render Mode Shaded with Visible Edges |

## PatternOffsetTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Pattern Offset Type Constants

| Name | Value | Description |
|---|---|---|
| sePatternFitOffset | 0 | Fit Offset |
| sePatternFillOffset | 1 | Fill Offset |
| sePatternFixedOffset | 2 | Fixed Offset |
| sePatternChordLengthOffset | 3 | Chord Length Offset |

## PlacementMethodConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Predefined Values specifying placement methods for Insert command

| Name | Value | Description |
|---|---|---|
| igByOrigin | 1 | User is prompted for a single origin point. |
| igByFrameBoundaries | 2 | User is prompted for 2 pts defining frame boundary |
| igByCascadeMethod | 3 | Location is determined by insert command (usually window center) with overlapping frames cascaded. |
| igByDefaultStateData | 4 | Location is determined by defaults in SmartFrame2dDefaults object. |

## ReferencedObjectTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Referenced Object Type Constants

| Name | Value | Description |
|---|---|---|
| igReferencedObjectTypeNone | 0 | Referenced Object Type: None |
| igReferencedObjectTypeCallout | 1 | Referenced Object Type:Callout |
| igReferencedObjectTypeBalloon | 2 | Referenced Object Type: Balloon |
| igReferencedObjectTypeDatumFrame | 3 | Referenced Object Type: Datum Frame |
| igReferencedObjectTypeDatumTarget | 4 | Referenced Object Type:Datum Target |
| igReferencedObjectTypeDrawingView | 5 | Referenced Object Type:Drawing View |
| igReferencedObjectTypeGostWeld | 6 | Referenced Object Type: Gost Weld Symbol |
| igReferencedObjectTypeAuxiliaryViewPlain | 7 | Referenced Object Type: Auxiliary View Plain |
| igReferencedObjectTypeDatilEnvelope | 8 | Referenced Object Type: Detail Envelope |
| igReferencedObjectTypeCuttingPlain | 9 | Referenced Object Type: Cutting Plain |
| igReferencedObjectTypeTechnicalRequirement | 10 | Referenced Object Type: Technical Requirement |

## SizeModeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Predefined Values for when links are updated

| Name | Value | Description |
|---|---|---|
| igFrameCrops | 1 | The frame keeps its size and the object gets cropped or fits within the frame. |
| igFrameChangesSize | 2 | The frame size changes to match the extents of the object. |
| igObjectScaled | 3 | The object is scaled so that the entire object can be viewed within the frame. |

## StaggerTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Stagger Type Constants

| Name | Value | Description |
|---|---|---|
| seNoStagger | 0 | Do not stagger |
| seRowStagger | 1 | Stagger the rows |
| seColumnStagger | 2 | Stagger the columns |

## SubfixAlignmentConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

| Name | Value | Description |
|---|---|---|
| seSubfixAlignLeft | 0 |  |
| seSubfixAlignCenter | 1 |  |
| seSubfixAlignRight | 2 |  |

## TableStyleLineTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Table Style Line Type

| Name | Value | Description |
|---|---|---|
| seBorder | 0 | Border Line |
| seTitleSeparator | 1 | Title Separator |
| seTitleHeaderSeparator | 2 | Title/Header Separator |
| seHeaderDataSeparator | 3 | Header/Data Separator |
| seHeaderSeparator | 4 | Header Separator |
| seHorizontalGridLine | 5 | Horizontal Grid Line |
| seVerticalGridLine | 6 | Vertical Grid Line |

## TextBorderTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Border Type

| Name | Value | Description |
|---|---|---|
| igTextBorderNone | 0 | No border |
| igTextBorderRectangle | 1 | Rectangle |

## TextBulletTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Bullet Types

| Name | Value | Description |
|---|---|---|
| igFilledRound | 0 | Text Bullet Filled Round |
| igHollowRound | 1 | Text Bullet Hollow Round |
| igFilledSquare | 2 | Text Bullet Filled Square |
| igHollowSquare | 3 | Text Bullet Hollow Square |
| igStar | 4 | Text Bullet Star |
| igArrow | 5 | Text Bullet Arrow |
| igCheckmark | 6 | Text Bullet Checkmark |
| igDash | 7 | Text Bullet Dash |

## TextControlTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Control Types

| Name | Value | Description |
|---|---|---|
| igTextFitToContent | 0 | Adjust Width to Fit To Content |
| igTextAdjustAspectRatio | 1 | Fixed Width – Adjust Aspect Ratio |
| igTextWrap | 2 | Fixed Width – Wrap Text |

## TextFlowDirectionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Flow Direction

| Name | Value | Description |
|---|---|---|
| igTextLeftToRight | 0 | Left-to-right |
| igTextRightToLeft | 1 | Right-to-left |

## TextFlowOrientationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Flow Orientation

| Name | Value | Description |
|---|---|---|
| igTextHorizontal | 0 | Horizontal |
| igTextVertical | 1 | Vertical |

## TextFractionAlignConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Fraction Align Types

| Name | Value | Description |
|---|---|---|
| igUpper | 1 | Text Fraction Align Upper Type |
| igMiddle | 2 | Text Fraction Align Middle Type |
| igLower | 3 | Text Fraction Align Lower Type |

## TextFractionSizeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Fraction Sizes

| Name | Value | Description |
|---|---|---|
| ig10 | 0 | Text Fraction Size 10 |
| ig20 | 1 | Text Fraction Size 20 |
| ig30 | 2 | Text Fraction Size 30 |
| ig40 | 3 | Text Fraction Size 40 |
| ig50 | 4 | Text Fraction Size 50 |
| ig60 | 5 | Text Fraction Size 60 |
| ig70 | 6 | Text Fraction Size 70 |
| ig80 | 7 | Text Fraction Size 80 |
| ig90 | 8 | Text Fraction Size 90 |
| ig100 | 9 | Text Fraction Size 100 |

## TextFractionTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Fraction Types

| Name | Value | Description |
|---|---|---|
| igStacked | 1 | Text Fraction Stacked Type |
| igTolerance | 2 | Text Fraction Tolerance Type |
| igSkewed | 3 | Text Fraction Skewed Type |
| igLinearFraction | 4 | Text Fraction Linear Type |

## TextHorizontalAlignmentConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Horizontal Alignment

| Name | Value | Description |
|---|---|---|
| igTextHzAlignLeft | 0 | Left Align |
| igTextHzAlignCenter | 1 | Center Align |
| igTextHzAlignRight | 2 | Right Align |
| igTextHzAlignIndent | 3 | Indent |
| igTextHzAlignJustify | 16 | Justify Align |

## TextJustificationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Justification

| Name | Value | Description |
|---|---|---|
| igTextJustifyTop | 0 | Top Justify |
| igTextJustifyLeft | 0 | Left Justify |
| igTextJustifyCenter | 1 | Center Justify |
| igTextJustifyRight | 2 | Right Justify |
| igTextJustifyVCenter | 4 | VCenter Justify |
| igTextJustifyBottom | 8 | Bottom Justify |
| igTextJustifyCap | 16 | Cap Justify |
| igTextJustifyBase | 32 | Base Justify |

## TextLineSpacingTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Line Spacing Types

| Name | Value | Description |
|---|---|---|
| igSingle | 0 | Text Line Spacing Single |
| igOneAndHalf | 1 | Text Line Spacing 1.5 |
| igDouble | 2 | Text Line Spacing Double |
| igAtLeast | 3 | Text Line Spacing At Least |
| igExactly | 4 | Text Line Spacing Exactly |
| igMultiple | 5 | Text Line Spacing Multiple |

## TextNumberFormatConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Number Format

| Name | Value | Description |
|---|---|---|
| igNoFormat | 0 | Text Number Format None |
| igPeriod | 1 | Text Number Format Period |
| igBracket | 2 | Text Number Format Bracket |
| igDoubleBrackets | 3 | Text Number Format Double Brackets |

## TextNumberJustificationConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Number Justification

| Name | Value | Description |
|---|---|---|
| igLeftJustification | 0 | Text Number Justification Left |
| igCenterJustification | 1 | Text Number Justification Center |
| igRightJustification | 2 | Text Number Justification Right |

## TextNumberTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Number Types

| Name | Value | Description |
|---|---|---|
| igPlain | 0 | Text Number Plain Numerals |
| igCapitalRoman | 1 | Text Number Capital Roman Numerals |
| igSmallRoman | 2 | Text Number Small Roman Numerals |
| igCapitalLatinAlpha | 3 | Text Number Capital Latin Letters |
| igSmallLatinAlpha | 4 | Text Number Small Latin Letters |

## TextPlacementTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Placement Types

| Name | Value | Description |
|---|---|---|
| igTextBoxType | 1 | Text Placement Box Type |
| igTextStringType | 2 | Text Placement String Type |

## TextSelectConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Constants used with TextEdit.SetSelect

| Name | Value | Description |
|---|---|---|
| seTextSelectRange | 0 | Select a range of characters |
| seTextSelectWord | 1 | Select a word |
| seTextSelectParagraph | 2 | Select a paragraph |
| seTextSelectAll | 5 | Select all of the text |

## TextSpecialIndentTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Special Indent Types

| Name | Value | Description |
|---|---|---|
| igIndentNone | 0 | Text Special Indent None |
| igFirstline | 1 | Text Special Indent First line |
| igHanging | 2 | Text Special Indent Hanging |

## TextTabTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Text Tab Types

| Name | Value | Description |
|---|---|---|
| igTextTabFlushLeft | 1 | Flush Left |
| igTextTabFlushRight | 2 | Flush Right |
| igTextTabFlushCentered | 3 | Centered |
| igTextTabFlushDecimal | 4 | Decimal |

## TextVerticalAlignmentConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Vertical Alignment

| Name | Value | Description |
|---|---|---|
| igTextVtAlignTop | 0 | Top Align |
| igTextHzAlignVCenter | 1 | VCenter Align |
| igTextHzAlignBottom | 8 | Bottom Align |

## UpdateOptionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Predefined Values for when links are updated

| Name | Value | Description |
|---|---|---|
| igUpdateAutomatic | 1 | Update link automatically |
| igUpdateOnSave | 2 | Update link during save only |
| igUpdateManual | 3 | Update link manually |

## WeldSymbolFlagDirectionConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Weld symbol 'weld in field' flag direction

| Name | Value | Description |
|---|---|---|
| igRightFlag | 0 | Flag points to Right |
| igLeftFlag | 1 | Flag points to Left |

