<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SubdivisionFeature

## SubdivisionFeature

*dispinterface* · `{FA682D91-7F1F-4E71-A220-A06E64010FB7}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `ShowDimensions` | `Boolean` | read/write | Controls the display of dimensions for the feature object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by a specified vector. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `ExactRange([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` |  |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `DropParents()` | `void` | Removes associative connection with parents, so that it can not edited or recomputed. |
| `AddBox(Center As SAFEARRAY(Double)*, OrientationX As SAFEARRAY(Double)*, OrientationY As SAFEARRAY(Double)*, OrientationZ As SAFEARRAY(Double)*, Length As Double, Width As Double, Height As Double, SegmentsX As Long, SegmentsY As Long, SegmentsZ As Long, [out] SubdivisionBody As Object*)` | `Object` |  |
| `AddCylinder(Center As SAFEARRAY(Double)*, Orientation1 As SAFEARRAY(Double)*, Orientation2 As SAFEARRAY(Double)*, Orientation3 As SAFEARRAY(Double)*, Radius As Double, Height As Double, RadialSegments As Long, HeightSegments As Long, [out] SubdivisionBody As Object*)` | `Object` |  |
| `AddSphere(Center As SAFEARRAY(Double)*, OrientationX As SAFEARRAY(Double)*, OrientationY As SAFEARRAY(Double)*, OrientationZ As SAFEARRAY(Double)*, Length As Double, Width As Double, Height As Double, Level As Long, [out] SubdivisionBody As Object*)` | `Object` |  |
| `AddTorus(Center As SAFEARRAY(Double)*, OrientationX As SAFEARRAY(Double)*, OrientationY As SAFEARRAY(Double)*, OrientationZ As SAFEARRAY(Double)*, CrossSecRotationalAngle As Double, CrossSecRadius As Double, GuideProfileRadius As Double, SegmentsRadial As Long, SegmentsCircular As Long, [out] SubdivisionBody As Object*)` | `Object` |  |
| `GetSubdivisionBodies([out] NumBodies As Long*, [out] CageBodies As SAFEARRAY(Object)*, [out] SubdivisionBodies As SAFEARRAY(Object)*)` | `void` |  |
| `GetBlendValue(TopologyEntity As Object, [out] BlendValue As Double*)` | `void` |  |
| `SetBlendValue(TopologyEntity As Object, BlendValue As Double)` | `void` |  |
| `SplitFacesUniform(NumberOfSplits As Long, NumberOfFacesToSplit As Long, FacesToSplit As SAFEARRAY(Object)*, StartReferenceEdge As SAFEARRAY(Object)*, EndReferenceEdge As SAFEARRAY(Object)*)` | `void` | Split Subdivision Cage Faces uniformly by the given count |
| `SplitFacesNonUniform(NumberOfFacesToSplit As Long, FacesToSplit As SAFEARRAY(Object)*, StartReferenceEdge As SAFEARRAY(Object)*, EndReferenceEdge As SAFEARRAY(Object)*, NumberOfSplits As Long, FirstFaceStartReferenceEdgeSplitPositions As SAFEARRAY(Double)*, FirstFaceEndReferenceEdgeSplitPositions As SAFEARRAY(Double)*)` | `void` | Split Subdivision Cage Faces at the supplied points on Start Reference Edge for each Face |
| `DeleteCageElements(NumberOfElementsToDelete As Long, ElementsToDelete As SAFEARRAY(Object)*)` | `void` | Delete Subdivision Cage Bodies/Faces/Edges/Vertices from the feature. |
| `FillCage(Edges As SAFEARRAY(Object)*)` | `void` | Fills Subdivision Cage from the input edges adjoining a void area. |
| `StartSymmetry(Plane As Object, symmetrySide As FeaturePropertyConstants)` | `void` | Begins Symmetry of Subdivision Bodies across given plane |
| `StopSymmetry()` | `void` | Finishes the Symmetry mode and generates the resulting cages |
| `SplitFacesWithOffset(NumberOfFacesToSplit As Long, FacesToSplit As SAFEARRAY(Object)*, OffsetPercentage As Double)` | `void` | Split input faces by a percentage of the distance between face centroid and its vertices |
| `CreateBridge(NumberOfSourceEntities As Long, SourceEntities As SAFEARRAY(Object)*, StartBridgeVertex As Object, [NumberOfTargetEntities As Long], [TargetEntities As SAFEARRAY(Object)*], [EndBridgeVertex As Object], [NumberOfGuideCurveEntities As Long], [GuideCurve As SAFEARRAY(Object)*], [NumberOfSegments As Long])` | `void` | Create a bridge between source/target entities of cage bodies |
| `AlignCageVerticesToCurve(NumberOfVerticesToAlign As Long, VerticesToAlign As SAFEARRAY(Object)*, AlignmentDirectionX As Double, AlignmentDirectionY As Double, AlignmentDirectionZ As Double, AlignmentPlaneRootPointX As Double, AlignmentPlaneRootPointY As Double, AlignmentPlaneRootPointZ As Double, AlignmentPlaneNormalX As Double, AlignmentPlaneNormalY As Double, AlignmentPlaneNormalZ As Double, NumberOfAlignCurveSegments As Long, AlignCurveSegments As SAFEARRAY(Object)*)` | `void` | Align the given cage(s) vertices to the given curve |
