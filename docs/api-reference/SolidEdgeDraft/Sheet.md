<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / Sheet

## Sheet

*dispinterface* · `{FFB20FA0-339B-11CE-956A-08003601DFE5}`

Represents a sheet in a document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `DrawingObjects` | [DrawingObjects*](../SolidEdgeFrameworkSupport/DrawingObjects.md) | read-only | Returns a collection of drawing objects. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Key` | `String` | read-only | Returns a key (a string) to find the object relative to its owning parents. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Section` | [Section*](Section.md) | read-only | Returns the section to which the sheet belongs. Sheets are grouped into sections: WorkingSection, BackgroundSection, and 2dModelSection. |
| `SectionType` | [SheetSectionTypeConstants](enums.md#sheetsectiontypeconstants) | read-only | Specifies the type of the referenced Sheet object. |
| `SheetSetup` | [SheetSetup*](SheetSetup.md) | read-only | Returns a SheetSetup object for setting model-to-paper scale, paper size, and so forth. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Background` | [Sheet*](Sheet.md) | read/write | Sets and returns the background sheet assigned to the referenced sheet. |
| `BackgroundVisible` | `Boolean` | read/write | Specifies whether or not the Background Sheet for this Sheet object is visible.  Only valid for sheets in the WorkingSection. |
| `Lines2d` | [Lines2d*](../SolidEdgeFrameworkSupport/Lines2d.md) | read-only | Returns the Lines2d collection object for the referenced object. |
| `Circles2d` | [Circles2d*](../SolidEdgeFrameworkSupport/Circles2d.md) | read-only | Returns the Circles2d collection object for the referenced object. |
| `Arcs2d` | [Arcs2d*](../SolidEdgeFrameworkSupport/Arcs2d.md) | read-only | Returns the Arcs2d collection object for the referenced object. |
| `Ellipses2d` | [Ellipses2d*](../SolidEdgeFrameworkSupport/Ellipses2d.md) | read-only | Returns the Ellipses2d collection object for the referenced object. |
| `BsplineCurves2d` | [BSplineCurves2d*](../SolidEdgeFrameworkSupport/BSplineCurves2d.md) | read-only | Returns the BSplineCurves2d collection object for the referenced object. |
| `Points2d` | [Points2d*](../SolidEdgeFrameworkSupport/Points2d.md) | read-only | Returns the Points2d collection object for the referenced object. |
| `EllipticalArcs2d` | [EllipticalArcs2d*](../SolidEdgeFrameworkSupport/EllipticalArcs2d.md) | read-only | Returns the EllipticalArcs2d collection object for the referenced object. |
| `Curves2d` | [Curves2d*](../SolidEdgeFrameworkSupport/Curves2d.md) | read-only | Returns the Curves2d collection object for the referenced object. |
| `LineStrings2d` | [LineStrings2d*](../SolidEdgeFrameworkSupport/LineStrings2d.md) | read-only | Returns the LineStrings2d collection object for the referenced object. |
| `ComplexStrings2d` | [ComplexStrings2d*](../SolidEdgeFrameworkSupport/ComplexStrings2d.md) | read-only | Returns the ComplexStrings2d collection object for the referenced object. |
| `Boundaries2d` | [Boundaries2d*](../SolidEdgeFrameworkSupport/Boundaries2d.md) | read-only | Returns the Boundaries2d collection object for the referenced object. |
| `Images2d` | [Images2d*](../SolidEdgeFrameworkSupport/Images2d.md) | read-only | Returns the Images2d collection. |
| `Dimensions` | `Object` | read-only | Returns the Dimensions collection object for the referenced object. |
| `Leaders` | `Object` | read-only | Returns the Leaders collection object for the referenced object. |
| `Balloons` | `Object` | read-only | Returns the Balloons collection object for the referenced object. |
| `TextBoxes` | `Object` | read-only | Returns the TextBoxes collection object for the referenced object. |
| `TextProfiles` | [TextProfiles*](../SolidEdgeFrameworkSupport/TextProfiles.md) | read-only | Returns the TextProfiles collection object for the referenced Sheet. |
| `Relations2d` | [Relations2d*](../SolidEdgeFrameworkSupport/Relations2d.md) | read-only | Returns the Relations2d collection. |
| `Symbols` | `Object` | read-only | Returns the Symbols collection object for the referenced object. |
| `SmartFrames2d` | `Object` | read-only | Returns the SmartFrames2d collection. |
| `Layers` | [Layers*](../SolidEdgeFramework/Layers.md) | read-only | Returns the Layers collection object. |
| `VFS(Path As Object)` | `Object` | read-only | Returns the ViewFilterSet for the referenced Sheet. |
| `DrawingViews` | [DrawingViews*](DrawingViews.md) | read-only | Returns the DrawingViews collection object for the referenced Sheet. |
| `CuttingPlanes` *(hidden)* | `Object` | read-only | Returns the CuttingPlanes collection object for the referenced Sheet. |
| `DatumFrames` | `Object` | read-only | Returns the DatumFrames collection object for the referenced object. |
| `FeatureControlFrames` | `Object` | read-only | Returns the FeatureControlFrames collection object for the referenced object. |
| `SurfaceFinishSymbols` | `Object` | read-only | Returns the SurfaceFinishSymbols collection object for the referenced object. |
| `WeldSymbols` | `Object` | read-only | Returns the WeldSymbols collection object for the referenced object. |
| `CenterMarks` | `Object` | read-only | Returns the CenterMarks collection object for the referenced object. |
| `CenterLines` | `Object` | read-only | Returns the CenterLines collection object for the referenced object. |
| `DatumTargets` | `Object` | read-only | Returns the DatumTargets collection object for the referenced object. |
| `DatumPoints` | `Object` | read-only | Returns the DatumPoints collection object for the referenced object. |
| `CornerAnnotations` | `Object` | read-only | Returns the CornerAnnotations collection object for the referenced object. |
| `Groups` | `Object` | read-only | Returns the Groups collection object for the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `BoltHoleCircles` | `Object` | read-only | Returns the BoltHoleCircles collection object for the referenced object. |
| `Connectors` | `Object` | read-only | Returns the Connectors collection. |
| `DefaultTextScale` | `Double` | read/write | Get or set the default text scale for the sheet.  The text scale is used by dimension and annotation commands. |
| `BlockOccurrences` | [BlockOccurrences*](BlockOccurrences.md) | read-only | Returns the BlockOccurrences collection. |
| `BlockLabels` | [BlockLabels*](BlockLabels.md) | read-only | Returns the collection of block labels for the selected sheet. |
| `AreaPropertiesCollection` | [AreaPropertiesCollection*](../SolidEdgeFrameworkSupport/AreaPropertiesCollection.md) | read-only | Returns the AreaPropertiesCollection collection object for the referenced Sheet. |
| `GostWeldSymbols` | `Object` | read-only | Returns the GostWeldSymbols collection object for the referenced object. |
| `SectionBoundaries2d` | [SectionBoundaries2d*](SectionBoundaries2d.md) | read-only | Returns the Boundaries2d collection object for the referenced object. |
| `Number` | `Long` | read/write | Index of sheet within section tab bar. This value is the same as the property text sheet number. |
| `SheetGroup` | `Object` | read-only | Returns the SheetGroup to which this working sheet belongs. This property is only valid for working sheets. |
| `AnnotAlignmentShapes` | `Object` | read-only | Returns the Alignment shapes collection object for the referenced object. |
| `TechnicalRequirements` | `Object` | read-only | Returns the TechnicalRequirements collection object for the referenced Sheet. |
| `Conics2d` | [Conics2d*](../SolidEdgeFrameworkSupport/Conics2d.md) | read-only | Returns the ConicCurves2d collection object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Activate()` | `void` | Makes the referenced object the active one. |
| `Delete()` | `void` | Deletes the referenced object. |
| `CreateVFS(Path As Object, [out] VFS As Object*)` | `void` | Creates a ViewFilterSet object. |
| `DeleteVFS(VFS As Object)` | `void` | Deletes a ViewFilterSet object from the referenced Sheet. |
| `CopyEMFToClipboard()` | `void` | Copies an enhanced metafile to the operating system clipboard. |
| `GetAreaProperties(AreaPointXArray As SAFEARRAY(Double)*, AreaPointYArray As SAFEARRAY(Double)*, NumPoints As Long, [LineStyle As Variant], [TextStyle As Variant], [DisplayResults As Variant], [CopyToClipboard As Variant], [[out] Area As Variant*], [[out] Center As Variant*], [[out] GlobalMomentsOfInertia As Variant*], [[out] PrincipalAngle As Variant*], [[out] PrincipalXOrientation As Variant*], [[out] PrincipalYOrientation As Variant*], [[out] PrincipalMomentsOfInertia As Variant*])` | `void` | Returns the properties of an area, based on a point or group of points on the active sheet.  The points must be inside areas of existing elements. |
| `ConvertToCurve(NumberOfElements As Long, ElementArray As SAFEARRAY(Object)*, [[out] NumConvertedElements As Variant*], [[in,out] ConvertedElements As Variant*])` | `void` | Converts the specified element(s) to a b-spline curve. |
| `SmartSelect(pSourceObject As Object, vbColor As Boolean, vbType As Boolean, vbLayer As Boolean, vbLineType As Boolean, vbLineWidth As Boolean)` | [SelectSet*](../SolidEdgeFramework/SelectSet.md) | Selects objects with the same specified characteristics as the specified object. |
| `CleanGeometry2d(nElements As Long, pElementArray As SAFEARRAY(Object)*, options As CleanProfileOptions, bCleanPoints As Boolean, bCleanBSplines As Boolean, bCleanIdentical As Boolean, bCleanSmall As Boolean, vLayer As Variant, vSmallTolerance As Variant)` | `void` | Cleans the selected 2d geometry elements on the sheet. |
| `ChainLocate(x As Double, y As Double)` | `void` | Returns the end connected elements starting from the element located at the input point. This function will clear the SelectSet and add the located elements to the SelectSet. |
| `Offset2d(offsetSideX As Double, offsetSideY As Double, offsetDistance As Double)` | `void` | Offsets the end connected elements from the SelectSet in the direction of the 2d point by the given distance. This function will clear the SelectSet and add the offset elements to the SelectSet. |
| `FenceLocate(dLeft As Double, dTop As Double, dRight As Double, dBottom As Double)` | `void` | Clears the SelectSet, then adds all objects located within the specified rectangular fence to the SelectSet. |
| `ArrangeDimensionsInSelectSet(iStackPitchMultiplier As Double, bAssociative As Boolean)` | `void` | Arranges the dimensions in the select set. API SolidEdgeDraft.DrawingView.AddConnectedDimensionsToSelectSet() can be used to add dimensions to select set which are connected to DV |
| `ScaleSelectSet(dScale As Double, AboutPt_x As Double, AboutPt_y As Double)` | `void` | Scales the objects in the select set about the specified point. All of the selected objects must belong to the sheet. |
| `MoveSelectSet(FromPt_x As Double, FromPt_y As Double, ToPt_x As Double, ToPt_y As Double)` | `void` | Moves the objects in the select set. All of the selected objects must belong to the sheet. |
| `RotateSelectSet(dAngle As Double, AboutPt_x As Double, AboutPt_y As Double)` | `void` | Rotates the objects in the select set about the specified point. All of the selected objects must belong to the sheet. |
| `PrintArea(LowerLeftX As Double, LowerLeftY As Double, UpperRightX As Double, UpperRightY As Double, [Printer As Variant], [NumCopies As Variant], [Orientation As Variant], [PaperSize As Variant], [Scale As Variant], [PrintToFile As Variant], [OutputFileName As Variant], [ColorAsBlack As Variant], [Collate As Variant], [ScaleLineWidths As Variant], [ScaleLineTypes As Variant], [UsePrinterClipping As Variant])` | `void` | Prints the specified area. |
| `PrintSheet([Printer As Variant], [NumCopies As Variant], [Orientation As Variant], [PaperSize As Variant], [Scale As Variant], [PrintToFile As Variant], [OutputFileName As Variant], [ColorAsBlack As Variant], [Collate As Variant], [ScaleLineWidths As Variant], [ScaleLineTypes As Variant], [UsePrinterClipping As Variant])` | `void` | Prints the sheet. |
| `ReplaceBackground(DraftFileName As String, BackgroundSheetName As String)` | `void` | Replaces the content of input background sheet on the sheet. |
| `LineupText(Source As Object, Target As SAFEARRAY(Object)*, AlignOption As LineupTextAlignOptionConstants, OffsetGap As Long)` | `void` | Copy the text alignment from source dimension/annotation/textbox to target dimensions/annotations/textboxes. |
| `LineupTextEx(Source As Object, Target As SAFEARRAY(Object)*, AlignOption As LineupTextAlignOptionConstants, OffsetGap As Double)` | `void` | Copy the text alignment from source dimension/annotation/textbox to target dimensions/annotations/textboxes. |
| `ReplaceBackgroundEx(DraftFileName As String, BackgroundSheetName As String, bReplaceBlocksOfSameName As Boolean)` | `void` | Replaces the content of background sheet. |
| `LocateGeometry(x As Double, y As Double, dwLocateOption As ULong)` | `void` | Returns the elements located at the input point. This function will clear the SelectSet and add the located elements to the SelectSet. |
