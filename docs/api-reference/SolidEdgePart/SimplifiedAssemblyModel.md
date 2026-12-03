<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SimplifiedAssemblyModel

## SimplifiedAssemblyModel

*dispinterface* · hidden · `{78CF089A-4E04-4413-9F6A-078A8D163CF6}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Variables` | `Object` | read-only | Returns the Variables collection object for the referenced document. |
| `InterpartLinks` | `Object` | read-only |  |
| `ProfileSets` | [ProfileSets*](ProfileSets.md) | read-only | Returns the ProfileSets collection object for the referenced document object. |
| `RefPlanes` | [RefPlanes*](RefPlanes.md) | read-only | Returns the RefPlanes collection object for the referenced document object. |
| `RefAxes` | [RefAxes*](RefAxes.md) | read-only | Returns the RefAxes collection object for the referenced document object. |
| `Models` | [Models*](Models.md) | read-only | Returns the Models collection object for the referenced document object. |
| `HoleDataCollection` | [HoleDataCollection*](HoleDataCollection.md) | read-only | Returns the HoleDataCollection object for the referenced document object. |
| `Sketches` | [Sketchs*](Sketchs.md) | read-only | Returns the Sketches collection object for the referenced document object. |
| `Constructions` | [Constructions*](Constructions.md) | read-only | Returns the Constructions collection object. |
| `CoordinateSystems` | [CoordinateSystems*](CoordinateSystems.md) | read-only | Represents a collection of CoordinateSystem objects. |
| `BodyCheck` | `Boolean` | read/write | Specifies whether or not the referenced document object contains a valid parasolid body. |
| `ViewStyles` | `Object` | read-only | Returns the ViewStyles collection object for the referenced document. |
| `FaceStyles` | `Object` | read-only | Returns the FaceStyles collection object for the referenced document. |
| `DesignBodyVisible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `ShowCurvatureCombs` | `Boolean` | read/write | Toggles the display of curvature combs for the referenced object. |
| `GeometricVersion` | `Long` | read-only | Returns a value that is incremented each time the geometry of an associated document is changed. |
| `DesignEdgebarFeatures` | [EdgebarFeatures*](EdgebarFeatures.md) | read-only |  |
| `DimensionStyles` | [DimensionStyles*](../SolidEdgeFrameworkSupport/DimensionStyles.md) | read-only |  |
| `PMI` *(hidden)* | [PMI*](../SolidEdgeFrameworkSupport/PMI.md) | read-only |  |
| `LinearStyles` | `Object` | read-only | Returns the LinearStyles collection object for the referenced document. |
| `FillStyles` | `Object` | read-only | Returns the FillStyles collection object for the referenced document. |
| `HatchPatternStyles` | `Object` | read-only | Returns the HatchPatternStyles collection object for the referenced document. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `FreezeAllInterpartLinks()` | `void` |  |
| `BreakAllInterpartLinks()` | `void` |  |
| `ThawAllInterpartLinks()` | `void` |  |
| `HasInterpartLinks(pbHasInterpartLinks As Boolean*)` | `void` |  |
| `GetInContextAssemblyNameForInterpartLinks(pbstrAssemblyName As String*)` | `void` |  |
| `ToggleRefPlanesDisplay(Display As Boolean)` | `void` | Controls the display of the reference planes. |
| `BindKeyToObject([in,out] ReferenceKey As SAFEARRAY(Byte)*, [out] Object As Object*)` | `void` | Binds a specified reference key to a specified Occurrence, SubOccurrence, or TopologyReference object. |
| `BindKeyToObjectEx(TopologyOnly As Boolean, [in,out] ReferenceKey As SAFEARRAY(Byte)*, [out] Object As Object*)` | `void` | Binds a specified reference key to a specified Occurrence, SubOccurrence, or TopologyReference object. |
| `QueryByProperty(QueryType As PropertyTableConstants, [TableName As Variant], [NumProps As Variant], [PropName As Variant], [PropType As Variant], [PropVal As Variant])` | `Object` | Returns a SEGenericCollection object that consists of AttachedProperty objects that match all of the query inputs. |
| `MinimumDistance(Element1 As Object, Element2 As Object, [out] Distance As Double*, [in,out] Point1 As SAFEARRAY(Double)*, [in,out] Point2 As SAFEARRAY(Double)*)` | `void` | Measures the minimum distance between two elements. |
| `Undo([NumTransactions As Variant])` | `void` | Reversed a specified number of actions. |
| `Redo([NumTransactions As Variant])` | `void` | Reapplies actions reversed via Undo. |
| `MeasureAngle(Element1 As Object, Element2 As Object, [out] TrueAngle As Double*, [out] ApparentAngle As Double*, [Element3 As Variant])` | `void` | Measures the sharp angle between lines or planes or keypoints. |
| `NormalDistance(Element1 As Object, Element2 As Object, [out] TrueDistance As Double*, [out] ApparentDistance As Double*, [out] DeltaX As Double*, [out] DeltaY As Double*, [out] DeltaZ As Double*, [CoordinateSystem As Variant])` | `void` | Measures the normal distance between lines or planes. |
| `GetBaseStyle(BaseStyleType As PartBaseStylesConstants, [out] BaseStyle As FaceStyle**)` | `void` | Returns the base style. |
| `SetBaseStyle(BaseStyleType As PartBaseStylesConstants, BaseStyle As FaceStyle*)` | `void` | Returns the base style. |
| `ImportStyles(FileName As String, [Overwrite As Variant])` | `void` | Imports the styles from the document given by Filename into the referenced document. If Overwrite is true, any duplicate styles will be overwritten. |
| `AddMeasureVariable(Type As MeasureVariableTypeConstants, ValueType As MeasureVariableValueConstants, Geom1 As Object, Geom2 As Object, [Geom3 As Variant])` | [MeasureVariable*](MeasureVariable.md) | Returns the measure variable object. |
| `ShowParentsAndChildren()` | `void` |  |
| `GoalSeek(NameTargetVariable As String, NameVariableToChange As String, dTargetValue As Double, dTimeLimitInSecs As Double, NumIterationsLimit As Long, [out] dTimeElapsed As Double*, [out] NumIterations As Long*, [out] TimeLimitExceeded As Boolean*, [out] IterationsLimitExceeded As Boolean*)` | `void` |  |
| `QueryByEntity(Entity As Object)` | `Object` |  |
| `PMI_ByModelState([out] PMIObj As PMI**, [PMIModelState As PMIModelStateConstants])` | `void` | Get PMI dimensions and annotations by model state. Returns failure for invalid states. |
| `GetRayIntersections([in,out] Bodies As SAFEARRAY(Object)*, [in,out] Origins As SAFEARRAY(Double)*, [in,out] Directions As SAFEARRAY(Double)*, NumRays As Long, Radius As Double, Offset As Double, [out] NumIntersections As Long*, [in,out] BodyIndex As SAFEARRAY(Long)*, [in,out] IntersectionPoints As SAFEARRAY(Double)*, [in,out] IntersectionNormals As SAFEARRAY(Double)*, [in,out] RayIndex As SAFEARRAY(Long)*, [in,out] Entity As SAFEARRAY(RayIntersectionEntityConstants)*, [[out] Type As Variant*])` | `void` | Returns intersection points, normal at points, intersection types and intersection information for a set of bodies and set of rays |
