<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / RectangularPattern2d

## RectangularPattern2d

*dispinterface* · `{7F943B1A-4EB5-11D2-A479-080036ECF202}`

Represents an occurrence of a rectangular pattern in a sheet or profile.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `StaggerType` | [StaggerTypeConstants](enums.md#staggertypeconstants) | read/write | Sets and returns the type of stagger to be applied to the referenced RectangularPattern2d object. |
| `StaggerOffset` | `Double` | read/write | Sets and returns the row or column stagger distance. |
| `StaggerOffsetHalf` | `Boolean` | read/write | Specifies whether or not the row or column stagger distance is to half the x offset or y offset value. |
| `StaggerIncludeLast` | `Boolean` | read/write | Specifies whether or not to include the last staggered column in the pattern. |
| `OffsetType` | [PatternOffsetTypeConstants](enums.md#patternoffsettypeconstants) | read/write | Sets and returns the offset type for the referenced pattern object. |
| `Width` | `Double` | read/write | Returns the width of the referenced object. |
| `Height` | `Double` | read/write | Returns the height of the referenced object. |
| `XSpace` | `Double` | read/write | Sets and returns the distance between occurrences in the X direction for the referenced RectangularPattern2d object. |
| `YSpace` | `Double` | read/write | Sets and returns the distance between occurrences in the Y direction for the referenced RectangularPattern2d object. |
| `XCount` | `Long` | read/write | Sets and returns the number of occurrences of a pattern in the X direction for the referenced RectangularPattern2d object. |
| `YCount` | `Long` | read/write | Sets and returns the number of occurrences of a pattern in the Y direction for the referenced RectangularPattern2d object. |
| `ReferenceOccurrence` | `Long` | read/write | Sets and returns the pattern occurrence that serves as the reference occurrence. |
| `Suppressed(Occurrence As Long)` | `Boolean` | read/write | Specifies whether or not the referenced pattern object is suppressed. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetGeometry([out] Line1 As Line2d**, [out] Line2 As Line2d**, [out] Line3 As Line2d**, [out] Line4 As Line2d**)` | `void` | Returns the geometry for the referenced pattern object. |
| `GetParentGeometries()` | `SAFEARRAY(Object)` | Returns the master geometry for the referenced RectangularPattern2d object. |
