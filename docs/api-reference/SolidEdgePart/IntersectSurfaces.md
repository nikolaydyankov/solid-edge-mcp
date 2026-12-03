<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / IntersectSurfaces

## IntersectSurfaces

*dispinterface* · `{38AE8F1B-4A43-4512-90B7-177DF1B0FA4A}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [IntersectSurface*](IntersectSurface.md) |  |
| `AddByPointOnFace(NumberOfCordinates As Long, PointOnFaceArray As SAFEARRAY(Double)*, NumberOfDirectionCordinates As Long, DirectionArray As SAFEARRAY(Double)*, NumberOfSurfaces As Long, Surfaces As SAFEARRAY(Object)*, NumberOfEdgesToExtend As Long, EdgesToExtend As SAFEARRAY(Object)*, StitchBodies As Boolean, HealBodies As Boolean, StitchTolerence As Double, EdgeExtensionType As ExtendSurfaceExtentTypeConstants)` | [IntersectSurface*](IntersectSurface.md) |  |
| `AddByPointOnFaceEx(NumberOfCordinates As Long, PointOnFaceArray As SAFEARRAY(Double)*, NumberOfDirectionCordinates As Long, DirectionArray As SAFEARRAY(Double)*, NumberOfSurfaces As Long, Surfaces As SAFEARRAY(Object)*, NumberOfEdgesToExtend As Long, EdgesToExtend As SAFEARRAY(Object)*, StitchBodies As Boolean, HealBodies As Boolean, StitchTolerence As Double, EdgeExtensionType As ExtendSurfaceExtentTypeConstants, Invert As Boolean)` | [IntersectSurface*](IntersectSurface.md) |  |
| `AddByAutoTrim(NumberOfSurfaces As Long, Surfaces As SAFEARRAY(Object)*, Invert As Boolean, StitchBodies As Boolean, HealBodies As Boolean, StitchTolerence As Double)` | [IntersectSurface*](IntersectSurface.md) |  |
