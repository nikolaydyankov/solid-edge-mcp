<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / CircularPattern2d

## CircularPattern2d

*dispinterface* · `{7F943B1C-4EB5-11D2-A479-080036ECF202}`

Represents an occurrence of a circular pattern in a sheet or profile.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `GeometryType` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Returns the type of the geometry for the referenced CircularPattern2d object. |
| `OffsetType` | [PatternOffsetTypeConstants](enums.md#patternoffsettypeconstants) | read/write | Sets and returns the offset type for the referenced pattern object. |
| `Count` | `Long` | read/write | Returns the number of objects in the referenced collection. |
| `AngularSpacing` | `Double` | read/write | Sets and returns the angular spacing between pattern occurrences. |
| `ReferenceOccurrence` | `Long` | read/write | Sets and returns the pattern occurrence that serves as the reference occurrence. |
| `Suppressed(Occurrence As Long)` | `Boolean` | read/write | Specifies whether or not the referenced pattern object is suppressed. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetGeometry()` | `Object` | Returns the geometry for the referenced pattern object. |
| `GetParentGeometries()` | `SAFEARRAY(Object)` | Returns the master geometry for the referenced CircularPattern2d object. |
