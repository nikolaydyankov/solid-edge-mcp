<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / WirePath

## WirePath

*dispinterface* · `{830CBD35-5F67-4F05-B0CB-B3FB7ED3764D}`

An occurrence of a wire path.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Segments` | [WirePathSegments*](WirePathSegments.md) | read-only | Returns the WirePathSegments collection object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Color` | `Long` | read/write | Sets and returns the color in which the active object is drawn. |
| `ColorName` | `String` | read/write | Sets and returns the color name. |
| `Material` | `String` | read/write | Sets and returns the material. |
| `Diameter` | `Double` | read/write | Sets and returns the diameter. |
| `Length` | `Double` | read/write | Specifies the length of the referenced object. |
| `StartConnector` | `String` | read/write | Sets and returns the start connector string. |
| `EndConnector` | `String` | read/write | Sets and returns the end connector string. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `AssemblyProperty` | [AssemblyProperty*](AssemblyProperty.md) | read-only | Returns the AssemblyProperty object. |
| `Type` *(hidden)* | [WirePathConstants](enums.md#wirepathconstants) | read/write | Sets and returns the wire path type. |
| `CableMaster` *(hidden)* | [WirePath*](WirePath.md) | read-only | Returns the cable master WirePath object. |
| `CableMembers` | [WirePathCableMembers*](WirePathCableMembers.md) | read-only | Returns the WirePathCableMembers collection object. |
| `CableSource` | [WirePath*](WirePath.md) | read-only | Returns the cable master WirePath object. |
| `TypeEx` | [WirePathConstantsEx](enums.md#wirepathconstantsex) | read/write | Sets and returns the wire path type. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddSegment(Segment As Object, [out] Status As TubeSegmentAdditionStatusConstants*)` | `void` | Adds a segment. |
| `RemoveSegment(Segment As Object, [out] Status As TubeSegmentRemovalStatusConstants*)` | `void` | Removes a segment. |
| `AddCableMember(WirePath As WirePath*)` | `void` | Adds a cable member. |
| `RemoveCableMember(WirePath As WirePath*)` | `void` | Removes a cable member. |
| `SetCableMemberIndex(WirePath As WirePath*, Index As Long)` | `void` | Sets the cable member index. |
| `GetCableMemberIndex(WirePath As WirePath*, [out] Index As Long*)` | `void` | Returns the cable member index. |
