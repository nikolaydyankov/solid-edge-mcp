<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / HelicalCurve

## HelicalCurve

*dispinterface* · `{E2B10366-DC64-4252-9BF1-7F63A8F0EBAF}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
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
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `ShowCurvatureComb` | `Boolean` | read/write |  |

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
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` |  |
| `putHelicalCurveRotation(RightHanded As Boolean)` | `void` |  |
| `putHelicalCurveDirection(DirectionStartToEnd As Boolean)` | `void` |  |
| `putSingleSectionHelicalCurveTaper(TaperType As HelicalCurveTaperByType, StartDiameter As Double, EndDiameterOrTaperAngle As Double, Outward As Boolean)` | `void` |  |
| `putHelicalCurveMethod(MethodType As HelicalCurveMethodType, Height As Double, Turns As Double, Pitch As Double)` | `void` |  |
| `putSingleSectionHelicalCurvePitch(PitchTypeVariable As Boolean, StartPitch As Double, EndPitch As Double)` | `void` |  |
| `EditMultiSectionHelicalCurve(MethodType As HelicalCurveMethodType, SectionPointId As Long, Height As Double, Pitch As Double, Turns As Double, Diameter As Double)` | `void` |  |
| `getHelicalCurveData(NumOfSections As Long, [out] MethodType As HelicalCurveMethodType*, [out] TaperType As HelicalCurveTaperByType*, [out] RightHanded As Boolean*, [out] DirectionStartToEnd As Boolean*, [out] Height As SAFEARRAY(Double)*, [out] Pitch As SAFEARRAY(Double)*, [out] Turns As SAFEARRAY(Double)*, [out] Diameter As SAFEARRAY(Double)*)` | `void` |  |
