<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / CopyConstruction

## CopyConstruction

*dispinterface* · `{20033070-90F0-11D1-A24E-0800362BDC02}`

Represents an occurrence of a Copy Construction construction element.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `FileName` | `String` | read/write | Sets and Returns the file name of the referenced document. |
| `Plane` | [RefPlane*](RefPlane.md) | read/write | For dimensions, returns the planar object used by the dimension to measure an object.  For profiles, CopiedPart objects, and CopyConstruction objects, sets and returns the associated RefPlane object. |
| `FamilyOfPartsMember` | `String` | read/write | Specifies whether or not the referenced object is a Family of Parts member. |
| `ShowDimensions` | `Boolean` | read/write | Controls the display of dimensions for the feature object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by a specified vector. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `SuppressVariable` | [SuppressVariable*](SuppressVariable.md) | read-only | Returns the suppress variable object. |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `IsBroken` | `Boolean` | read-only | Returns the broken status of object |
| `CoordinateSystem` | [CoordinateSystem*](CoordinateSystem.md) | read/write | Sets or Retrieves CoordinateSystem collection. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `IncludeDesignBody` | `Boolean` | read/write |  |
| `IncludeConstructionSolidBodies` | `Boolean` | read/write |  |
| `IncludeConstructionSurfaceBodies` | `Boolean` | read/write |  |
| `IncludeConstructionCurveBodies` | `Boolean` | read/write |  |
| `CopyColors` | `Boolean` | read/write |  |
| `ConfigName` | `String` | read/write | Sets and return assembly configuration. |
| `DeleteVoids` | `Boolean` | read/write | Delete internal voids. |
| `IncludeCoordinateSystems` | `Boolean` | read/write | Include coordinate systems. |
| `IncludeReferencePlanes` | `Boolean` | read/write | Include reference planes. |
| `IncludeSketches` | `Boolean` | read/write | Include sketches. |
| `NumCopiedCoordinateSystems` | `Long` | read-only | Returns the number of copied coordinate systems. |
| `CopiedCoordinateSystem(index As Variant)` | `Object` | read-only | Returns the requested copied coordinate system. |
| `NumCopiedReferencePlanes` | `Long` | read-only | Returns the number of copied reference planes. |
| `CopiedReferencePlane(index As Variant)` | `Object` | read-only | Returns the requested copied reference plane. |
| `NumCopiedSketches` | `Long` | read-only | Returns the number of copied sketches. |
| `CopiedSketch(index As Variant)` | `Object` | read-only | Returns the requested copied sketch. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetScale(XScale As Double, YScale As Double, ZScale As Double)` | `void` | Sets the scale of the referenced object. |
| `GetScale([out] XScale As Double*, [out] YScale As Double*, [out] ZScale As Double*)` | `void` | Returns the scale of the referenced object. |
| `Range([out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the high and low range values for the referenced object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `Reorder(TargetFeature As Object, InsertBefore As Boolean)` | `void` | Inserts the referenced object in front of or behind another feature. |
| `RollToFeature()` | `void` | Rolls the referenced Model object back to a specified feature. |
| `DropParents()` | `void` | Removes associative connection with parents, so that it can not edited or recomputed. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `BreakLinks()` | `void` | Breaks external links of the referenced object |
| `Update()` | `void` | Updates the external links of the referenced object |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
| `GetBodySelection([out] IncludeDesignBody As Boolean*, [out] IncludeConstructionSolidBodies As Boolean*, [out] IncludeConstructionSurfaceBodies As Boolean*, [out] IncludeConstructionCurveBodies As Boolean*, [out] NumberOfIncludeBodies As Long*, [in,out] IncludeBodies As SAFEARRAY(Object)*)` | `void` |  |
| `SetBodySelection([IncludeDesignBody As Variant], [IncludeConstructionSolidBodies As Variant], [IncludeConstructionSurfaceBodies As Variant], [IncludeConstructionCurveBodies As Variant], [NumberOfIncludeBodies As Variant], [IncludeBodies As Variant])` | `void` |  |
| `GetIncludeBodies([out] NumberOfIncludeBodies As Long*, [in,out] IncludeBodies As SAFEARRAY(Object)*)` | `void` | Returns the scale of the referenced object. |
| `SetIncludeBodies(NumberOfIncludeBodies As Long, [IncludeBodies As Variant])` | `void` | Sets the scale of the referenced object. |
