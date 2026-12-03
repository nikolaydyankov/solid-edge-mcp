<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SweptSurfaces

## SweptSurfaces

*dispinterface* · `{557EEDE7-CA15-11D2-9791-080036EDE102}`

Represents a collection of SweptSurface objects.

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
| `Item(index As Variant)` | [SweptSurface*](SweptSurface.md) | The items in a collection. |
| `Add(NumCurves As Long, TraceCurves As SAFEARRAY(Object)*, TraceCurveTypes As FeaturePropertyConstants, NumSections As Long, CrossSections As SAFEARRAY(Object)*, CrossSectionTypes As FeaturePropertyConstants, Origins As SAFEARRAY(Object)*, OriginRefs As Long*, StartExtentType As FeaturePropertyConstants, EndExtentType As FeaturePropertyConstants, [WantEndCaps As Boolean])` | [SweptSurface*](SweptSurface.md) | Adds an occurrence of the referenced object. |
| `AddEx(NumCurves As Long, TraceCurves As SAFEARRAY(Object)*, TraceCurveTypes As FeaturePropertyConstants, NumSections As Long, CrossSections As SAFEARRAY(Object)*, CrossSectionTypes As FeaturePropertyConstants, Origins As Variant, OriginRefs As Long*, StartExtentType As FeaturePropertyConstants, EndExtentType As FeaturePropertyConstants, [WantEndCaps As Boolean])` | [SweptSurface*](SweptSurface.md) | Adds an occurrence of the referenced object. |
