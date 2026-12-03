<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / CurveSegment

## CurveSegment

*dispinterface* · `{553CADF8-5004-43E0-B22F-A592EDEB9F4A}`

Represents an occurrence of a curve segment element.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Validation` | [CurveSegmentValidationConstants](enums.md#curvesegmentvalidationconstants) | read-only | Determines curve validity. |
| `WhichKeypoints` | [CurveSegmentWhichKeypointsConstants](enums.md#curvesegmentwhichkeypointsconstants) | read/write | Specifies the keypoints used to compute the curve. |
| `StartDerivativeMagnitude` | `Double` | read/write | Sets and returns the start derivative magnitude. |
| `EndDerivativeMagnitude` | `Double` | read/write | Sets and returns the end derivative magnitude. |
| `PathSegmentsCount` | `Long` | read-only | Returns the number of input path objects. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddPathSegment(pPathSegment As Object, [out] AdditionStatus As CurveSegmentPathAdditionStatusConstants*)` | `void` | Adds a path segment. |
| `RemovePathSegment(pPathSegment As Object, [out] RemovalStatus As CurveSegmentPathRemovalStatusConstants*)` | `void` | Removes a path segment. |
| `ShowPathSegments()` | `void` | Shows the input path segments. |
| `HidePathSegments()` | `void` | Hides the input path segments. |
| `GetPathSegment(Index As Variant)` | `Object` | Returns the input object specified by the index. |
| `Delete()` | `void` | Deletes the referenced object. |
