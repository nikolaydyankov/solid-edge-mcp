<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / AssemblyWeldment

## AssemblyWeldment

*dispinterface* · `{3690932F-A84E-4FCA-A16E-062D7B47ECE8}`

Represents an insert weldment feature created from an assembly.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [FeatureTypeConstants](enums.md#featuretypeconstants) | read-only | Specifies the type of the object being referenced. |
| `LinkStatus` | [WeldmentLinkStatusConstants](enums.md#weldmentlinkstatusconstants) | read-only | Returns the status of the links for the referenced object. |
| `GetEdgesByModel(WeldPartModel As WeldPartModel*, EdgeType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns the edges of a part occurrence specified by the input model. |
| `GetFacesByModel(WeldPartModel As WeldPartModel*, FaceType As FeatureTopologyQueryTypeConstants)` | `Object` | read-only | Returns the faces of a part occurrence specified by the input model. |
| `GetFacesByModelAndRay(WeldPartModel As WeldPartModel*, xOrigin As Double, yOrigin As Double, Zorigin As Double, Xdir As Double, Ydir As Double, Zdir As Double)` | `Object` | read-only | Returns the faces of a part occurrence specified by the input model and a ray. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `UpdateLink()` | `void` | Updates the links in the referenced object. |
| `BindWeldPartModelToKey(WeldPartModel As WeldPartModel*, [out] KeySize As Long*, [in,out] ReferenceKey As SAFEARRAY(Byte)*)` | `void` | Returns a reference key from the assembly occurrence corresponding to the input model. |
| `BindKeyToWeldPartModel(KeySize As Long, [in,out] ReferenceKey As SAFEARRAY(Byte)*)` | [WeldPartModel*](WeldPartModel.md) | Returns a model corresponding to the input reference key. |
| `EditByDocument(AssemblyDocument As Object, OccurrencesOptions As AssemblyWeldmentOccurrencesOptionsConstants, [NumberOfOccurrences As Variant], [Occurrences As Variant])` | `void` | Specifies the assembly document to edit based on the input document. |
| `EditByFile(AssemblyFileName As String, OccurrencesOptions As AssemblyWeldmentOccurrencesOptionsConstants, [NumberOfReferenceKeys As Variant], [SizesOfReferenceKeys As Variant], [ReferenceKeys As Variant], [[out] NumberOfNonBindingReferenceKeys As Variant*], [[out] NonBindingReferenceKeys As Variant*])` | `void` | Specifies the assembly document to edit based on the input file name. |
| `GetRangeByModel(WeldPartModel As WeldPartModel*, [out] x1 As Double*, [out] y1 As Double*, [out] Z1 As Double*, [out] x2 As Double*, [out] y2 As Double*, [out] Z2 As Double*)` | `void` | Returns the range of a part occurrence specified by an input model. |
| `SetStyleByModel(WeldPartModel As WeldPartModel*, Style As FaceStyle*)` | `void` | Sets style of a part occurrence on the referenced object, specified by the input weld part model. |
| `GetStyleByModel(WeldPartModel As WeldPartModel*)` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns an object that describes the style of the referenced feature. |
