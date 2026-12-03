<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDBody

## _IDMDBody

*interface* · hidden · `{09FCA072-DFBF-11D0-A275-080036C5ED02}`

Provides a set of interfaces that allow you to access the topological and sense data that is related to the object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Edges(EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of edges of a specified type that belong to a model, a feature, or a topology collection of faces. |
| `Faces(FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns a collection of faces of a specified type that belong to a model, a feature, or a topology object. |
| `FacesByRay(Xorigin As Double, Yorigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns a collection of faces that are intersected by the specified vector. |
| `Shells` | `Object` | read-only | Returns a Shells collection object. |
| `FacetCount(Tolerance As Double)` | `Long` | read-only | Returns the number of facets on the referenced object. |
| `Volume` | `Double` | read-only | Indicates the volume of the referenced object in cubic meters. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |
| `GeometryForm` | `Long` | read-only | Specifies the geometry form of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `IsSolid` | `Boolean` | read-only | Indicates whether or not the referenced object encloses a finite, well-defined volume. |
| `UpdatesCounter` | `Long` | read-only | Returns the number of times the referenced object has been modified. |
| `Valid` | `Boolean` | read-only | Indicates whether or not the body passes topological and geometric checks. |
| `Style` | [FaceStyle](../SolidEdgeFramework/FaceStyle.md) | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `IsOverriddenBody` | `Boolean` | read-only |  |
| `Visible` | `Boolean` | read/write |  |
| `Tag` | `Int` | read-only | Returns the Parasolid Tag of the Body. |
| `Vertices` | `Object` | read-only | Returns the set of vertices in the Body. |
| `Loops` | `Object` | read-only | Returns the set of loops in the Body. |
| `Document` | `Object` | read-only |  |
| `DisplayName` | `String` | read/write | Sets and returns display name of the body |
| `RefID` | `Int` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetFacetData(Tolerance As Double, [out] FacetCount As Long*, [in,out] Points As SAFEARRAY(Double)*, [[out] Normals As Variant*], [[out] TextureCoords As Variant*], [[out] StyleIDs As Variant*], [[out] FaceIDs As Variant*], [bHonourPrefs As Variant])` | `void` | Returns the number of facets and the number of points on the facets for the referenced object. If Tolerance <= 0, then data is returned from the geometry cache, and not from Parasolid. |
| `GetRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the minimum and maximum points of the range for the referenced object. |
| `GetExactRange([in,out] MinRangePoint As SAFEARRAY(Double)*, [in,out] MaxRangePoint As SAFEARRAY(Double)*)` | `void` | Returns the exact range for the referenced object. |
| `ComputePhysicalProperties(Density As Double, Accuracy As Double, [out] Volume As Double*, [out] Area As Double*, [out] Mass As Double*, [in,out] CenterOfGravity As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalMomentsOfInteria As SAFEARRAY(Double)*, [in,out] PrincipalAxes As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] RelativeAccuracyAchieved As Double*, [out] Status As Int*)` | `void` | Calculates the physical properties of the referenced model. |
| `GetReferenceKey([in,out] ReferenceKey As SAFEARRAY(Byte)*, [[out] KeySize As Variant*])` | `void` | Returns a reference key for the referenced object. |
| `CreateCollection(Type As TopologyCollectionTypeConstants, [NumberOfObjects As Variant], [ObjectArray As Variant])` | `Object` | Creates a collection of topological elements:  edges, faces, or vertices. |
| `CreateSmartCollection(SeedObject As Object, CollectionType As SmartCollectionTypeConstants, [AdditionalObject As Variant])` | `Object` | Creates a collection of topological elements that are associatively linked to another object. |
| `GetFaceByFaceID(FaceID As Int)` | `Object` | Returns a face using a face ID. |
| `SetFacesStyle(NumberOfFaces As Long, [in,out] FacesArray As SAFEARRAY(Object)*, Style As FaceStyle*)` | `void` | Sets the Faces style. |
| `GetEntityByID(EntityID As Int)` | `Object` | Returns an Entity using Entity ID. |
| `GetIDFromEntity(Entity As Object)` | `Int` | Returns an Entity ID using Entity. |
| `GetEntityType(Entity As Object)` | `Int` | Returns Entity TYpe. |
| `GetExtremePoint(DirectionX As Double, DirectionY As Double, DirectionZ As Double, [out] ExtremeX As Double*, [out] ExtremeY As Double*, [out] ExtremeZ As Double*)` | `void` | Returns the extreme points in a Body based on the input vector. |
| `ClearOverrides()` | `void` | Removes all color overrides from the body |
| `CalculateWallThickness(resolution As WallThicknessDisplayResolution, [out] pDUpVector As Double*, [out] pvecThicknessData As Variant*, [out] piSize As Int*, pdTransform As SAFEARRAY(Double))` | `void` | SE Calculate WallThickness |
| `GetRenderLineData(chordTol As Double, [out] pointCount As Long*, [out] Points As SAFEARRAY(Double)*, [out] lineCount As Long*, [out] pointIndices As SAFEARRAY(Long)*, [out] edgeIDs As SAFEARRAY(Long)*)` | `void` | Returns the edges and points defining them. If Tolerance <= 0, then data is returned from the geometry cache, and not from Parasolid. |
| `GetFacetDataEx(Tolerance As Double, [out] pointCount As Long*, [in,out] Points As SAFEARRAY(Double)*, [out] FacetCount As Long*, [in,out] FacetPointIndices As SAFEARRAY(Long)*, [[out] NormalCount As Variant*], [[out] Normals As Variant*], [[out] FacetNormalIndices As Variant*], [[out] TextureCoordsCount As Variant*], [[out] TextureCoords As Variant*], [[out] FacetTextureCoordsIndices As Variant*], [[out] FacetStyleIDs As Variant*], [[out] FacetFaceIDs As Variant*], [bHonourPrefs As Variant])` | `void` | Returns the number of facets and the number of points on the facets for the referenced object. If Tolerance <= 0, then data is returned from the geometry cache, and not from Parasolid. |
