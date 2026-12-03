<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / SectionViews

## SectionViews

*dispinterface* · `{138A7BCF-8256-41AD-99B7-466370FFC7CE}`

Collection of section views.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Count` | `Int` | read-only | Returns number of section views. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | `Object` | read-only | Returns the application. |
| `Parent` | `Object` | read-only | Returns the parent of the collection. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | `Object` | Returns the section view at the given index. |
| `Add(nNumProfiles As Long, pProfiles As SAFEARRAY(IUnknown)*, szCaption As String, dExtent As Double, eExtentSide As SectionViewExtentSide, eProfileSide As SectionViewProfileSide, bCutHardwareParts As Long)` | `Object` | Adds a section view to the collection. |
| `AddByPlane(nNumPlanes As Long, pPlanes As SAFEARRAY(Object)*, PlaneCutDirections As SAFEARRAY(Long)*, eExtentType As SectionViewPlaneExtentTypeConstant, szCaption As String, bCutHardwareParts As Long)` | `Object` | Allows creating a section view by plane object.  Upto 3 planes can be input; each plane's cut direction have to be FeaturePropertyConstants, igNormal or igReverseNormal. |
| `AddByPlaneEx(nNumPlanes As Long, pPlanes As SAFEARRAY(Object)*, PlaneCutDirections As SAFEARRAY(Long)*, SectionViewPlaneTypes As SAFEARRAY(SectionViewPlaneType)*, eExtentType As SectionViewPlaneExtentTypeConstant, szCaption As String, bCutHardwareParts As Boolean)` | `Object` | Allows creating a section view by plane object.  Up to 3 planes can be input; specify a plane type of igDynamic or igAssociative. Each dynamic plane's cut direction have to be FeaturePropertyConstants, igNormal or igReverseNormal.  Specify igReverseNormal for |
