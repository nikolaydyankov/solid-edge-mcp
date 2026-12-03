<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Profile

## Profile

*dispinterface* · `{5E772660-389B-11CE-BA48-080036250302}`

One or more endpoint-connected geometric elements that do not intersect with one another.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Plane` | `Object` | read/write | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `Size` | `Long` | read-only | Returns the number of elements that are contained in the wireframe geometry of the referenced profile. |
| `Form` | [Geom2dFormConstants](../SolidEdgeFrameworkSupport/enums.md#geom2dformconstants) | read-only | Returns the closure state of the referenced profile. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Holes2d` | [Holes2d*](Holes2d.md) | read-only | Returns the Holes2d collection object for the referenced Profile object. |
| `Lines2d` | [Lines2d*](../SolidEdgeFrameworkSupport/Lines2d.md) | read-only | Returns the Lines2d collection object for the referenced Profile object. |
| `Arcs2d` | [Arcs2d*](../SolidEdgeFrameworkSupport/Arcs2d.md) | read-only | Returns the Arcs2d collection object for the referenced Profile object. |
| `Circles2d` | [Circles2d*](../SolidEdgeFrameworkSupport/Circles2d.md) | read-only | Returns the Circles2d collection object for the referenced Profile object. |
| `Ellipses2d` | [Ellipses2d*](../SolidEdgeFrameworkSupport/Ellipses2d.md) | read-only | Returns the Ellipses2d collection object for the referenced Profile object. |
| `EllipticalArcs2d` | [EllipticalArcs2d*](../SolidEdgeFrameworkSupport/EllipticalArcs2d.md) | read-only | Returns the EllipticalArcs2d collection object for the referenced Profile object. |
| `BSplineCurves2d` | [BSplineCurves2d*](../SolidEdgeFrameworkSupport/BSplineCurves2d.md) | read-only | Returns the BSplineCurves2d collection object for the referenced Profile object. |
| `Dimensions` | `Object` | read-only | Returns the Dimensions collection object for the referenced Profile object. |
| `Relations2d` | `Object` | read-only | Returns the Relations2d collection object for the referenced Profile object. |
| `DrawingObjects` | `Object` | read-only | Returns the DrawingObjects collection object for the referenced Profile object. |
| `FeatureControlFrames` | [FeatureControlFrames*](../SolidEdgeFrameworkSupport/FeatureControlFrames.md) | read-only | Returns the FeatureControlFrames collection. |
| `Boundaries2d` | [Boundaries2d*](../SolidEdgeFrameworkSupport/Boundaries2d.md) | read-only | Returns the Boundaries2d collection object for the referenced object. |
| `TextProfiles` | [TextProfiles*](../SolidEdgeFrameworkSupport/TextProfiles.md) | read-only | Returns the TextProfiles collection object for the referenced object. |
| `RolledBack` | `Boolean` | read/write | Specifies whether or not the feature associated with the referenced Profile object has been rolled back. |
| `RectangularPatterns2d` | [RectangularPatterns2d*](../SolidEdgeFrameworkSupport/RectangularPatterns2d.md) | read-only | Returns the RectangularPatterns2d collection object for the referenced Profile object. |
| `CircularPatterns2d` | [CircularPatterns2d*](../SolidEdgeFrameworkSupport/CircularPatterns2d.md) | read-only | Returns the CircularPatterns2d collection object for the referenced Profile object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `CurveBody` | [CurveBody*](../SolidEdgeGeometry/CurveBody.md) | read-only | Returns the CurveBody object associated with the referenced Curve, CurvePath, or Profile object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Images2d` | [Images2d*](../SolidEdgeFrameworkSupport/Images2d.md) | read-only | Returns the Images2d collection. |
| `Points2d` | [Points2d*](../SolidEdgeFrameworkSupport/Points2d.md) | read-only | Returns the Points2d collection object for the referenced Profile object. |
| `MountingBoss2dCollection` | [MountingBoss2dCollection*](MountingBoss2dCollection.md) | read-only | Returns the MountingBoss2dCollection collection. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `ComponentImages2d` | [ComponentImages2d*](../SolidEdgeFrameworkSupport/ComponentImages2d.md) | read-only |  |
| `AreaPropertiesCollection` | [AreaPropertiesCollection*](../SolidEdgeFrameworkSupport/AreaPropertiesCollection.md) | read-only |  |
| `Nail` | `Object` | read-only | Returns the Nail associated with the feature profile. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Balloons` | `Object` | read-only | Returns the Balloons collection. |
| `CornerAnnotations` | `Object` | read-only | Returns the CornerAnnotations collection. |
| `DatumFrames` | `Object` | read-only | Returns the DatumFrames collection. |
| `DatumPoints` | `Object` | read-only | Returns the DatumPoints collection. |
| `DatumTargets` | `Object` | read-only | Returns the DatumTargets collection. |
| `Leaders` | `Object` | read-only | Returns the Leaders collection. |
| `SurfaceFinishSymbols` | `Object` | read-only | Returns the SurfaceFinishSymbols collection. |
| `WeldSymbols` | `Object` | read-only | Returns the WeldSymbols collection. |
| `GostWeldSymbols` | `Object` | read-only | Returns the GostWeldSymbols collection. |
| `BlockOccurrences` | [SketchBlockOccurrences*](SketchBlockOccurrences.md) | read-only | Returns the BlockOccurrences collection. |
| `BlockLabels` | [SketchBlockLabels*](SketchBlockLabels.md) | read-only | Returns the collection of block labels for the selected sheet. |
| `TextBoxes` | `Object` | read-only | Returns the Textboxes collection. |
| `Conics2d` | [Conics2d*](../SolidEdgeFrameworkSupport/Conics2d.md) | read-only | Returns the Conics2d collection object for the referenced Profile object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `End(ValidationCriteria As ProfileValidationType)` | `Int` | Completes the definition of a Profile object. |
| `Convert3DCoordinate(x3d As Double, y3d As Double, z3d As Double, [out] x2d As Double*, [out] y2d As Double*)` | `void` | Returns the 2-D projection of a 3-D point in the profile plane. |
| `Convert2DCoordinate(x2d As Double, y2d As Double, [out] x3d As Double*, [out] y3d As Double*, [out] z3d As Double*)` | `void` | Converts a 2-D point from the profile plane to a 3-D position. |
| `SetAxisOfRevolution(LineForAxis As Object)` | `Object` | Associates the axis of revolution with the profile. |
| `Paste()` | `void` | Copies the data from the system clipboard to the referenced object. |
| `OrderedGeometry([out] NumElements As Long*, [in,out] Elements As SAFEARRAY(Object)*)` | `void` | Returns the number of 2D elements and the 2D objects that are end point connected for the referenced Profile object. |
| `ProjectSilhoutteEdges(FaceToProject As Object, [out] Geometry2dCount As Long*, [in,out] Geometry2d As SAFEARRAY(Object)*)` *(hidden)* | `void` | Projects the silhouette edges of a specified face onto the reference plane of the Profile and returns the corresponding 2D geometry objects that represent those edges.  This is now replaced by the method ProjectSilhouetteEdges. |
| `ProjectEdge(EdgeToProject As Object)` | `Object` | Projects a specified Edge onto the Profile plane, and returns a 2D geometry object that represents the projection. |
| `IncludeEdge(Edge As Object, [[out] Geometry2d As Variant*])` | `void` | Adds a 2D geometry object (for example, Line2d, Arc2d, Circle2d, and so forth) resulting from the inclusion to the corresponding collection on the Profile. |
| `Delete()` | `void` | Deletes the referenced object. |
| `ProjectSilhouetteEdges(FaceToProject As Object, [out] Geometry2dCount As Long*, [in,out] Geometry2d As SAFEARRAY(Object)*)` | `void` | Projects the silhouette edges of a specified face onto the reference plane of the Profile and returns the corresponding 2D geometry objects that represent those edges.  This replaces the method ProjectSilhoutteEdges. |
| `ProjectRefPlane(ReferencePlane As Object)` | `Object` | Projects a reference plane to a line if it is orthogonal to the reference plane of the Profile. |
| `ToggleConstruction(Element As Object)` | `void` | Toggles the construction mode of an element in the profile. |
| `IsConstructionElement(Element As Object)` | `Boolean` | Indicates whether an element is a construction element. |
| `ConvertToCurve(NumberOfElements As Long, ElementArray As SAFEARRAY(Object)*, [[out] NumConvertedElements As Variant*], [[in,out] ConvertedElements As Variant*])` | `void` | Converts the specified element(s) into a b-spline curve object. |
| `GetElementHasAutomaticLinearStyle(Element As Object)` | `Boolean` |  |
| `SetElementToAutomaticLinearStyle(Element As Object)` | `void` |  |
| `MapGeometryToCurves(GeometricElement As Object, [out] NumberOfCurves As Long*, [[out] Curves As Variant*])` | `void` | Returns one or more curves from the curve body for one of the following geometric elements of the profile: Line2d, Arc2d, EllipticalArc2d, Circle2d, Ellipse2d, BSplineCurve2d, RectangularPattern2d, CircularPattern2d, Image2d or TextProfile2d. |
| `CleanGeometry2d(options As CleanProfileOptions, bCleanPoints As Boolean, bCleanBSplines As Boolean, bCleanIdentical As Boolean, bCleanSmall As Boolean, vLayer As Variant, vSmallTolerance As Variant)` | `void` | Cleans 2d geometries on the profile. |
| `MapPoint2dToCurveVertex(Point2d As Object, [out] CurveVertex As Object*)` | `void` | Gets a CurveVertex from a Point2d object. |
| `ChainLocate(x As Double, y As Double)` | `void` | Returns the end connected elements starting from the element located at the input point. This function will clear the SelectSet and add the located elements to the SelectSet. |
| `Offset2d(offsetSideX As Double, offsetSideY As Double, offsetDistance As Double)` | `void` | Offsets the end connected elements from the SelectSet in the direction of the 2d point by the given distance. This function will clear the SelectSet and add the offset elements to the SelectSet. |
| `GetMatrix([in,out] Matrix As SAFEARRAY(Double)*)` | `void` | Returns the transformation matrix. |
| `IncludeRegionFaces(NumberOfRegionFaces As Long, RegionFaces As SAFEARRAY(Object)*)` | `void` | Adds 2D geometry objects (for example, Line2d, Arc2d, Circle2d, and so forth) resulting from the inclusion of a Region's edges. |
| `GetRegionBody()` | `Object` | If the profile is an included profile created from a Region's edges, then this method will return the corresponding Region body. |
| `GetElementSegmentID(pElement As Object, [out] segmentID As ULong*)` | `void` |  |
