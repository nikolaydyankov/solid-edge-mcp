<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / DimensionStyle

## DimensionStyle

*dispinterface* · `{B2210830-2917-11CE-9B15-08003601CEDF}`

Consists of a group of parameters that control the dimension format and presentation characteristics.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `PrimaryUnits` | [DimLinearUnitConstants](enums.md#dimlinearunitconstants) | read/write | Sets and returns the dimensioning unit separate from the working units of the file. |
| `RoundOffType` | [DimRoundOffTypeConstants](enums.md#dimroundofftypeconstants) | read/write | Sets and returns the round off type. |
| `Delimiter` | [DimDelimiterTypeConstants](enums.md#dimdelimitertypeconstants) | read/write | Sets and returns the delimiter for the referenced object. |
| `PrimaryDecimalRoundOff` | [DimDecimalRoundOffTypeConstants](enums.md#dimdecimalroundofftypeconstants) | read/write | Sets and returns the accuracy for the primary decimal value. |
| `PrimaryFractionRoundOff` | [DimFractionRoundOffTypeConstants](enums.md#dimfractionroundofftypeconstants) | read/write | Sets and returns the accuracy for the primary fraction value. |
| `AngularUnits` | [DimAngularUnitConstants](enums.md#dimangularunitconstants) | read/write | Sets and returns the angular dimensioning unit separate from the working units of the file. |
| `AngularDMSRoundOff` | [DimDMSRoundOffTypeConstants](enums.md#dimdmsroundofftypeconstants) | read/write | Sets and return the angular round off when angular units is set to Deg-Min-Sec. |
| `AngularDecimalRoundOff` | [DimDecimalRoundOffTypeConstants](enums.md#dimdecimalroundofftypeconstants) | read/write | Sets and returns the angular round-off when angular units is set to degrees or radians and round off type is set to decimal. |
| `AngularFractionRoundOff` | [DimFractionRoundOffTypeConstants](enums.md#dimfractionroundofftypeconstants) | read/write | Sets and returns the angular round off when angular units is set to degrees or radians and round off type is set to fraction. |
| `PrimaryLeadingZeros` | `Boolean` | read/write | Specifies whether or not the primary leading zeros are on. |
| `PrimaryTrailingZeros` | `Boolean` | read/write | Specifies whether or not primary trailing zeros are on. |
| `PrimaryUnitLabel` | `String` | read/write | Sets and returns the text string of the primary unit's label. |
| `PrimarySubunitsLabel` | `String` | read/write | Sets and returns the text string for the primary subunits label. |
| `MaximumSubunits` | `Int` | read/write | Sets and returns the maximum number of subunits displayed by the associated dimension before truncating and adding to the unit. |
| `DualDisplay` | `Boolean` | read/write | Turns on and off the dual display for the referenced object. |
| `SecondaryUnits` | [DimLinearUnitConstants](enums.md#dimlinearunitconstants) | read/write | Sets and returns the secondary dimensioning unit. |
| `SecondaryUnitRoundOff` | [DimRoundOffTypeConstants](enums.md#dimroundofftypeconstants) | read/write | Sets and returns the round off type for secondary units. |
| `SecondaryDecimalRoundOff` | [DimDecimalRoundOffTypeConstants](enums.md#dimdecimalroundofftypeconstants) | read/write | Sets and returns the accuracy for the secondary decimal value. |
| `SecondaryFractionRoundOff` | [DimFractionRoundOffTypeConstants](enums.md#dimfractionroundofftypeconstants) | read/write | Sets and returns the accuracy for secondary fraction value. |
| `SecondaryLeadingZeros` | `Boolean` | read/write | Specifies whether or not secondary leading zeros are on. |
| `SecondaryTrailingZeros` | `Boolean` | read/write | Specifies whether or not the secondary trailing zeros are on. |
| `SecondaryUnitLabel` | `String` | read/write | Sets and returns the text string for the secondary units label. |
| `SecondarySubunitsLabel` | `String` | read/write | Sets and returns the text string for the secondary subunits label. |
| `Height` | `Double` | read/write | Returns the height of the referenced object. |
| `Ratio` | `Double` | read/write | Sets and returns the text aspect ratio. |
| `TextWeight` | `Double` | read/write | Sets and returns the text line width. |
| `Font` | `String` | read/write | Sets and returns the name of the font. |
| `FontStyle` | [DimTextFontStyleConstants](enums.md#dimtextfontstyleconstants) | read/write | Sets and returns the style of the font for the text of the referenced object. |
| `TextOrientation` | [DimTextOrientationConstants](enums.md#dimtextorientationconstants) | read/write | Sets and returns the orientation of the dimension text with respect to the dimension plane axis. |
| `TextPosition` | [DimTextPositionConstants](enums.md#dimtextpositionconstants) | read/write | Sets and returns the text position. |
| `LimitTextArrangement` | [DimLimitTextArrangmentConstants](enums.md#dimlimittextarrangmentconstants) | read/write | Sets and returns the arrangement of the dimension text for a limit dimension. |
| `ToleranceHeightRatio` | `Double` | read/write | Sets and returns the tolerance height. |
| `ToleranceWeight` | `Double` | read/write | Sets and returns the tolerance text weight. |
| `NTSSymbol` | [DimNTSTypeConstants](enums.md#dimntstypeconstants) | read/write | Sets and returns the display characteristics of a not-to-scale dimension for the referenced object. |
| `TerminatorType` | [DimTermTypeConstants](enums.md#dimtermtypeconstants) | read/write | Sets and returns the type of terminator for both origin and measure. |
| `TerminatorDisplay` | [DimTermDisplayTypeConstants](enums.md#dimtermdisplaytypeconstants) | read/write | Sets and returns the terminator display. |
| `OriginTerminatorType` | [DimTermTypeConstants](enums.md#dimtermtypeconstants) | read/write | Sets and returns the terminator type for the origin terminator of the referenced object. |
| `FreeSpaceTerminatorType` | [DimTermTypeConstants](enums.md#dimtermtypeconstants) | read/write | Sets and returns the type of terminator for an annotation whose terminator end is placed on a free-space point. |
| `DatumTerminatorType` | [DimDatumTermTypeConstants](enums.md#dimdatumtermtypeconstants) | read/write | Sets and returns the datum terminator type. |
| `TerminatorSize` | `Double` | read/write | Sets and returns the size of the terminator for the referenced DimensionStyle object. |
| `TerminatorInsideLimit` | `Double` | read/write | Toggles the associated dimension to the outside of the projection when the dimension value is less than the terminator inside limit. |
| `LineWidth` | `Double` | read/write | Sets and returns the line width (in paper space units) for the referenced object. |
| `ProjectionExtensionGap` | `Double` | read/write | Sets and returns the distance by which the projection lines are extended beyond the dimension line. |
| `ProjectionOffsetGap` | `Double` | read/write | Sets and returns the gap between the object being measured and the projection line. |
| `ProjectionOffsetGapAlignment` | `Boolean` | read/write | Specifies whether or not the projection offset is aligned. |
| `ProjectionAngle` | `Double` | read/write | Sets and returns the angle of the projection lines with respect to the dimension text. |
| `LineConnect` | `Boolean` | read/write | Specifies whether or not a line is drawn between the terminators of a dimension when text and terminators are to be outside of the measured value. |
| `StackPitch` | `Double` | read/write | Sets and returns the minimum distance track distance maintained between individual dimensions within a group. |
| `LeaderLineLength` | `Double` | read/write | Sets and returns the default leader distance. |
| `CoordinateAutoJog` | `Boolean` | read/write | Determines if the referenced coordinate dimension is jogged automatically when the dimension value is less than the coordinate stack pitch. |
| `CoordinateStackPitch` | `Double` | read/write | Sets and returns the minimum coordinate dimension value after which the coordinate dimension will be jogged when the CoordAutoJog property is set to True. |
| `CommonOrigin` | [DimCommonOriginTypeConstants](enums.md#dimcommonorigintypeconstants) | read/write | Sets and returns the type of the terminator displayed at the common origin of a coordinate dimension group. |
| `CoordinateTextPosition` | [DimCoordTextPositionConstants](enums.md#dimcoordtextpositionconstants) | read/write | Sets and returns the position of the coordinate text in relation to the projection line. |
| `SymbolPosition` | [DimSymbolPositionConstants](enums.md#dimsymbolpositionconstants) | read/write | Sets and returns the symbol position with respect to the dimension text value. |
| `AutoSuppressDiameter` | `Boolean` | read/write | Specifies whether or not to automatically suppress the diameter symbol when a circle is measured by a radial or circular diameter dimension. |
| `DimensionScaleMode` | [DimScaleModeConstants](enums.md#dimscalemodeconstants) | read/write | Sets and returns the scale mode of the referenced object. |
| `DimensionScale` | `Double` | read/write | Sets and returns the scale factor of the referenced object. |
| `ErrorColor` | `Long` | read/write | Sets and returns the color in which dimensions in error are displayed. |
| `DrivingColor` | `Long` | read/write | Sets and returns the color in which driving dimensions are displayed. |
| `DrivenColor` | `Long` | read/write | Sets and returns the color in which driven dimensions are displayed. |
| `AutoCenterLine` *(hidden)* | `Boolean` | read/write | Enables and disables the automatic placement of centerlines when dimensioning nonlinear objects. |
| `AutoCenterProjectionLine` | `Boolean` | read/write | Sets and returns the center projection line. |
| `ProjectionLineDisplay` | [DimProjDisplayTypeConstants](enums.md#dimprojdisplaytypeconstants) | read/write | Specifies the projection line direction. |
| `ProjectionLineDisplayForIntersectionPoint` | [DimProjDisplayTypeConstants](enums.md#dimprojdisplaytypeconstants) | read/write | Specifies display of projection line for intersection point. |
| `TextClearanceGap` | `Double` | read/write | Sets and returns the gap distance between the dimension text and the dimension line. |
| `DualModeVerticalGap` | `Double` | read/write | Sets and returns the vertical gap distance between Dimension Value text when the DualModeDisplay property is True. |
| `CharacterPitch` *(hidden)* | `Double` | read/write | Sets and returns the distance between the dimension text characters. |
| `LineSpacing` | `Double` | read/write | Sets and returns the amount of space between two lines in a paragraph for the referenced object. |
| `AboveGap` | `Double` | read/write | Sets and returns the gap between the dimension text and the dimension line when the text position is set to above. |
| `HorizontalToleranceGap` | `Double` | read/write | Sets and returns the horizontal tolerance gap between the dimension value and tolerance text. |
| `VerticalToleranceGap` | `Double` | read/write | Sets and returns the vertical tolerance gap between the dimension value and the tolerance text. |
| `VerticalLimitsGap` | `Double` | read/write | Sets and returns the vertical limits gap between the limit value texts. |
| `HorizontalBoxGap` | `Double` | read/write | Sets and returns the horizontal gap for the dimension text box. |
| `VerticalBoxGap` | `Double` | read/write | Sets and returns the vertical gap for the text box. |
| `PrefixSuffixGap` | `Double` | read/write | Sets and returns the gap between prefix/suffix string and the dimension value text. |
| `SymbolGap` | `Double` | read/write | Sets and returns the gap between the dimension symbol and the dimension value text. |
| `MaximumViewAngle` | `Double` | read/write | Sets and returns the maximum view angle after which the associated dimension will not be displayed in a 3-D environment. |
| `ProjectionToleranceZonePosition` | [DimProjTolZonePositionConstants](enums.md#dimprojtolzonepositionconstants) | read/write | Sets and returns the projection tolerance position for the dimension. |
| `DatumFrameDashes` | `Boolean` | read/write | Sets and returns the datum frame dashes for the referenced DatumFrame object. |
| `ViewTextRatio` | `Double` | read/write | Sets and returns the size of caption text displayed on the drawing view. |
| `ViewTerminatorRatio` | `Double` | read/write | Sets and returns the size of the terminator on the viewing and cutting plane lines. |
| `ViewLineWidth` | `Double` | read/write | Sets and returns the line width of the viewing and cutting plane lines. |
| `ViewLineType` | `String` | read/write | Sets and returns the name of the view line type to be displayed for the referenced object. |
| `ViewCuttingPlaneLineDisplay` | [DimViewCuttingPlaneDisplayTypeConstants](enums.md#dimviewcuttingplanedisplaytypeconstants) | read/write | Sets and returns the direction of the terminator. |
| `ViewPlaneLineDisplay` | [DimViewPlaneDisplayTypeConstants](enums.md#dimviewplanedisplaytypeconstants) | read/write | Sets and returns the number of terminator lines displayed. |
| `ViewCaptionLocation` | [DimViewCaptionLocationConstants](enums.md#dimviewcaptionlocationconstants) | read/write | Sets and returns the caption location of the drawing view. |
| `ViewCPLCaptionLocation` | [DimViewCPLCaptionLocationConstants](enums.md#dimviewcplcaptionlocationconstants) | read/write | Sets and returns the caption location of the cutting plane line display. |
| `ViewSuffixAsPrefix` | `Boolean` | read/write | Sets and returns the suffix as prefix for drawing view caption. |
| `ViewThinTerminator` | `Boolean` | read/write | Sets and returns the thin/thick direction lines of cutting plane line or view plane lines. |
| `ViewVPLCaptionAtEnd` | `Boolean` | read/write | Sets and returns the caption location of the view plane. |
| `OffsetLeaderType` | [DimOffsetLeaderTypeConstants](enums.md#dimoffsetleadertypeconstants) | read/write | Sets and returns the type of offset leader to be drawn. |
| `SecondaryToleranceEquivalent` | `Boolean` | read/write | Specifies whether or not the secondary tolerance is equivalent. |
| `CenterLineType` | `String` | read/write | Sets and returns the centerline type name for the referenced object. |
| `Description` | `String` | read-only | Returns a user-specified description of the referenced object. |
| `Parent` | `String` | read/write | Returns the parent object for the referenced object. |
| `CenterMarkSize` | `Double` | read/write | Sets and returns the size of the center mark for the referenced style object. |
| `AutoPhase` | `Boolean` | read/write | If True, specifies that the negative dash gaps for the referenced style object are automatically extended based on the size of the edge. |
| `RoundUp` | [DimRoundUpTypeConstants](enums.md#dimrounduptypeconstants) | read/write | Sets and returns round up type (round up all or round up odd) for the referenced dimension style object. |
| `SecondaryLinearRoundOffType` | [DimRoundOffTypeConstants](enums.md#dimroundofftypeconstants) | read/write | Sets and returns the secondary linear roundoff type. |
| `AngularRoundOffType` | [DimRoundOffTypeConstants](enums.md#dimroundofftypeconstants) | read/write | Sets and returns the angular round off type (decimal or fraction) for the referenced dimension style object. |
| `CenterMarkExtension` | `Double` | read/write | Specifies whether keypoint extensions are used for the center mark. |
| `ChamferUse45DegreeCharacter` | `Boolean` | read/write | Specifies chamfer 45 degree character use. |
| `SmartDepthHoleThru` | `String` | read/write | Sets and returns SmartDepth for through holes. |
| `SmartDepthHoleFinite` | `String` | read/write | Sets and returns SmartDepth for finite holes. |
| `SmartDepthThreadThru` | `String` | read/write | Sets and returns SmartDepth for through threads. |
| `SmartDepthThreadFinite` | `String` | read/write | Sets and returns SmartDepth for finite threads. |
| `LowerCaseMultiplicationSymbol` | `Boolean` | read/write |  |
| `HoleCalloutSimple` | `String` | read/write |  |
| `HoleCalloutCounterbore` | `String` | read/write |  |
| `HoleCalloutCountersink` | `String` | read/write |  |
| `HoleCalloutSimpleThreaded` | `String` | read/write |  |
| `HoleCalloutCounterboreThreaded` | `String` | read/write |  |
| `HoleCalloutCountersinkThreaded` | `String` | read/write |  |
| `ApplyBreakLineGap` | `Boolean` | read/write |  |
| `TextAutoFillBackground` | `Boolean` | read/write |  |
| `PulledOutTextOrientation` | [DimTextOrientationConstants](enums.md#dimtextorientationconstants) | read/write |  |
| `PulledOutTextPosition` | [DimTextPositionConstants](enums.md#dimtextpositionconstants) | read/write |  |
| `OverridePulledOutText` | `Boolean` | read/write |  |
| `ViewLineArrowOffset` | `Double` | read/write |  |
| `ViewThickLineLength` | `Double` | read/write |  |
| `OrigTerminatorSize` | `Double` | read/write |  |
| `ConnectorLineType` | `String` | read/write |  |
| `ConnectorColor` | `Long` | read/write |  |
| `ConnectorWidth` | `Double` | read/write |  |
| `FractionSeparator` | `String` | read/write |  |
| `HeightPMI` | `Double` | read/write |  |
| `ProjectionBreakGap` | `Double` | read/write |  |
| `SecondaryDelimiter` | [DimDelimiterTypeConstants](enums.md#dimdelimitertypeconstants) | read/write |  |
| `MatchPrimaryDelimiter` | `Boolean` | read/write |  |
| `InhibitZeroToleranceDisplay` | `Boolean` | read/write |  |
| `AllAroundMultiplier` | `Double` | read/write |  |
| `OverridePulledOutText2` | `Boolean` | read/write | Override dimension text position and orientation when dimension dragged along the dimension line. |
| `PulledOutText2Orientation` | [DimTextOrientationConstants](enums.md#dimtextorientationconstants) | read/write | Sets and returns the text orientation of OverridePulledOutText2. |
| `PulledOutText2Position` | [DimTextPositionConstants](enums.md#dimtextpositionconstants) | read/write | Sets and returns the text orientation of OverridePulledOutText2. |
| `DisplayDegreeSymbolOnNumericTolerance` | `Boolean` | read/write | Display degree symbol on numeric angular tolerance values. |
| `ZeroInchesForFTIN` | `Boolean` | read/write | Display leading zero for inches when value includes fraction of inch for unit type Feet-Inch. |
| `SymbolFont` | [DimStyleSymbolFontConstants](enums.md#dimstylesymbolfontconstants) | read/write | Sets and returns the Symbol Font used by this style. |
| `CalloutTextAspectRatio` | `Double` | read/write | Sets the callout text aspect ratio for the style. |
| `DatumTerminatorGap` | `Double` | read/write | Sets and returns the datum terminator gap. |
| `DatumFrameShape` | [DimStyleDatumFrameShapeConstants](enums.md#dimstyledatumframeshapeconstants) | read/write | Sets and returns the datum frame shape. |
| `DisplayCoordinateOriginText` | `Boolean` | read/write | Sets and returns the display of coordinate origin text. |
| `PlacePrefixInsideBasicDimensionBox` | `Boolean` | read/write | Sets and returns the placement of prefix inside basic dimension box. |
| `SecondaryUnitSeparator` | [DimStyleSecondaryUnitSeparatorConstants](enums.md#dimstylesecondaryunitseparatorconstants) | read/write | Sets and returns the secondary unit separator. |
| `WeldSymbolLineWidth` | `Double` | read/write | Sets and returns the line width of Weld Symbol. This value is always in meters. |
| `ThreeSidedSymbolOffsetGap` | `Double` | read/write | Sets and returns the offset gap value of Three Sided Weld Symbol. |
| `HoleShaftToleranceSeparatorType` | [DimHoleShaftSeparatorTypeConstants](enums.md#dimholeshaftseparatortypeconstants) | read/write | Sets and returns class fit hole/shaft Separator type. |
| `ToleranceTextVerticalAlignment` | [TextVerticalAlignmentConstants](enums.md#textverticalalignmentconstants) | read/write | Sets and returns vertical alignment for tolerance text. |
| `ToleranceTextHorizontalAlignment` | [DimToleranceTextHorizontalAlignOptionsConstants](enums.md#dimtolerancetexthorizontalalignoptionsconstants) | read/write | Sets and returns horizontal alignment for upper and lower tolerance. |
| `UseTextSizeForCombinedTolValueDisplay` | `Boolean` | read/write | If True, specifies that the dimension text size will be used for the tolerance when upper and lower tolerance have the same absolute value but opposite signs. |
| `DatumFrameLineTermThickness` | `Double` | read/write | Sets and returns the datum frame line terminator thickness. |
| `DatumTargetTerminatorType` | [DimDatumTargetTermTypeConstants](enums.md#dimdatumtargettermtypeconstants) | read/write | Sets and returns the datum target terminator type. |
| `PrimaryLinearToleranceUnits` | [DimLinearUnitConstants](enums.md#dimlinearunitconstants) | read/write | Sets and returns the primary linear tolerance units |
| `PrimaryLinearToleranceRoundOffType` | [DimRoundOffTypeConstants](enums.md#dimroundofftypeconstants) | read/write | Sets and returns the primary linear tolerance round off type |
| `PrimaryLinearToleranceDecimalRoundOff` | [DimDecimalRoundOffTypeConstants](enums.md#dimdecimalroundofftypeconstants) | read/write | Sets and returns the primary linear tolerance decimal roundoff |
| `PrimaryLinearToleranceFractionRoundOff` | [DimFractionRoundOffTypeConstants](enums.md#dimfractionroundofftypeconstants) | read/write | Sets and returns the primary linear tolerance fractional roundoff |
| `PrimaryLinearToleranceUnitLabel` | `String` | read/write | Sets and returns the primary linear tolerance unit label |
| `PrimaryLinearToleranceSubunitsLabel` | `String` | read/write | Sets and returns the primary linear tolerance subunit label |
| `PrimaryLinearToleranceMaximumSubunits` | `Int` | read/write | Sets and returns the primary linear tolerance maximum subunits |
| `PrimaryLinearToleranceFractionSeparator` | `String` | read/write | Sets and returns the primary linear tolerance fraction separator |
| `AngularToleranceUnits` | [DimAngularUnitConstants](enums.md#dimangularunitconstants) | read/write | Sets and returns the angular tolerance units |
| `AngularToleranceRoundOffType` | [DimRoundOffTypeConstants](enums.md#dimroundofftypeconstants) | read/write | Sets and returns the angular tolerance round off type |
| `AngularToleranceDMSRoundOff` | [DimDMSRoundOffTypeConstants](enums.md#dimdmsroundofftypeconstants) | read/write | Sets and returns the angular tolerance Degree Minute Second  roundoff |
| `AngularToleranceDecimalRoundOff` | [DimDecimalRoundOffTypeConstants](enums.md#dimdecimalroundofftypeconstants) | read/write | Sets and returns the angular tolerance decimal roundoff |
| `AngularToleranceFractionRoundOff` | [DimFractionRoundOffTypeConstants](enums.md#dimfractionroundofftypeconstants) | read/write | Sets and returns the angular tolerance fractional roundoff |
| `SecondaryLinearToleranceUnits` | [DimLinearUnitConstants](enums.md#dimlinearunitconstants) | read/write | Sets and returns the secondary linear tolerance units |
| `SecondaryLinearToleranceRoundOffType` | [DimRoundOffTypeConstants](enums.md#dimroundofftypeconstants) | read/write | Sets and returns the secondary linear tolerance round off type |
| `SecondaryLinearToleranceDecimalRoundOff` | [DimDecimalRoundOffTypeConstants](enums.md#dimdecimalroundofftypeconstants) | read/write | Sets and returns the secondary linear tolerance decimal roundoff |
| `SecondaryLinearToleranceFractionRoundOff` | [DimFractionRoundOffTypeConstants](enums.md#dimfractionroundofftypeconstants) | read/write | Sets and returns the secondary linear  tolerance fractional roundoff |
| `SecondaryLinearToleranceUnitLabel` | `String` | read/write | Sets and returns the secondary linear tolerance unit label |
| `SecondaryLinearToleranceSubunitsLabel` | `String` | read/write | Sets and returns the secondary linear tolerance subunit label |
| `SecondaryLinearToleranceMaximumSubunits` | `Int` | read/write | Sets and returns the secondary linear tolerance maximum subunits |
| `SecondaryLinearToleranceFractionSeparator` | `String` | read/write | Sets and returns the secondary linear tolerance fraction separator |
| `SecondaryLinearFractionSeparator` | `String` | read/write | Sets and returns the secondary linear fraction separator |
| `DualUnitPosition` | [DimDualUnitPositionConstants](enums.md#dimdualunitpositionconstants) | read/write | Sets and returns the dual unit position |
| `DualUnitJustification` | [TextHorizontalAlignmentConstants](enums.md#texthorizontalalignmentconstants) | read/write | Sets and returns the dual unit justification,Only applicable for dual unit position below primary |
| `SmartDepthSlotThru` | `String` | read/write | Sets and returns SmartDepth text for through slots. |
| `SmartDepthSlotFinite` | `String` | read/write | Sets and returns SmartDepth text for finite slots. |
| `SlotCalloutSimple` | `String` | read/write | Sets and returns text for Simple slots. |
| `SlotCalloutCounterbore` | `String` | read/write | Sets and returns text for Counterbore slots. |
| `CoordinateTextOrientation` | [DimTextOrientationConstants](enums.md#dimtextorientationconstants) | read/write | Sets and returns the text orientation of Coordinate Dimension |
| `EnableAutoJogForCoordinate` | `Boolean` | read/write | Sets and returns the option to allow enable automatic jogging on coordinate dimensions |
| `AllowNegativeValueForCoordinate` | `Boolean` | read/write | Sets and returns the option to allow to set the negative values on coordinate dimensions |
| `AllowOriginValueChangeForCoordinate` | `Boolean` | read/write | Sets and returns the option to allow to change the coordinate origin dimension value |
| `ShowOriginLineForCoordinate` | `Boolean` | read/write | Sets and returns the option to allow to display the coordinate origin dimension line |
| `OverlineExtension` | `Double` | read/write | Sets and returns the symbol overline extension |
| `SuppressSymmetricDiameterSymbol` | `Boolean` | read/write | Specifies whether or not to automatically suppress the diameter symbol when a circle is measured by a symmetric diameter dimension. |
| `UnderlineSymbolAndPrefix` | `Boolean` | read/write | Sets and returns the underline symbol and prefix options for symmetric diameter dimensions |
| `InitialStackPitch` | `Double` | read/write | Sets and returns the minimum track distance between dimension and parent geometry. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `HoleCalloutCounterdrill` | `String` | read/write | Sets and returns text for counterdrill holes. |
| `HoleCalloutCounterdrillThreaded` | `String` | read/write | Sets and returns text for threaded counterdrill holes. |
| `PrimaryStackFraction` | [DimStackFractionTypeConstants](enums.md#dimstackfractiontypeconstants) | read/write | Sets and returns the primary fraction type for a dimension. |
| `SecondaryStackFraction` | [DimStackFractionTypeConstants](enums.md#dimstackfractiontypeconstants) | read/write | Sets and returns the secondary fraction type for a dimension. |
| `PrimaryStackFractionSize` | [DimStackFractionSizeConstants](enums.md#dimstackfractionsizeconstants) | read/write | Sets and returns the primary fraction size for a dimension. |
| `SecondaryStackFractionSize` | [DimStackFractionSizeConstants](enums.md#dimstackfractionsizeconstants) | read/write | Sets and returns the secondary fraction size for a dimension. |
| `ShowHideReferenceGeometry` | `Boolean` | read/write | Adds similar sized holes as a referenced geometry to hole dimension. |
| `EnableAngularJog` | `Boolean` | read/write |  |
| `DimensionLineDisplay` | [DimLineDisplayTypeConstants](enums.md#dimlinedisplaytypeconstants) | read/write |  |

