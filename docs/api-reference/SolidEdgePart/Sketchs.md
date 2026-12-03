<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Sketchs

## Sketchs

*dispinterface* · `{64BB0AAD-BD80-11D0-944D-080036D42202}`

Represents a collection of Sketch objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `FeatureGroups` | [FeatureGroups*](FeatureGroups.md) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [Sketch*](Sketch.md) | The items in a collection. |
| `Add()` | [Sketch*](Sketch.md) | Adds an occurrence of the referenced object. |
| `AddByMirror(SketchToMirror As Sketch*, MirrorPlane As Object)` | [Sketch*](Sketch.md) |  |
| `AddByTearOff(ProfileCurveBodyEdges As SAFEARRAY(Object)*, TearOffSketchPlane As Object, bAssociative As Boolean, bCopy As Boolean)` | [Sketch*](Sketch.md) |  |
| `AddByPlane(pPlane As Object)` | [Sketch*](Sketch.md) | Adds a non-merging sketch on the specified plane. |
| `AddByPlaneGeometry(OriginX As Double, OriginY As Double, OriginZ As Double, NormalX As Double, NormalY As Double, NormalZ As Double, UDirX As Double, UDirY As Double, UDirZ As Double)` | [Sketch*](Sketch.md) | Adds a non-merging sketch on the specified plane. |
| `AddByPlanarFace(Face As Object)` | [Sketch*](Sketch.md) | Adds a non-merging sketch on the specified plane. |
| `CreateSectionSketches(psaObjects As SAFEARRAY(Object)*, RefPlane As Object, [out] SketchesGenerated As SAFEARRAY(Object)*, [out] SketchCount As Long*, [out] enumErrorCode As SectionSketchesErrorCode*, [NumOfPlanes As Long], [enumReferenceSide As SectionSketchesPlanesDirection], [dPlaneOffset As Double], [bRecognizeLines As Long = -1], [bRecognizeArcs As Long = -1], [bRecognizeCircles As Long = -1], [bRecognizeEllipses As Long = -1])` | `void` | Creates sketches for Plane and Body Intersection |
