<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WeldMirrors

## WeldMirrors

*dispinterface* · `{3F1B4A23-E8A1-11D4-BB96-00C04F79BEA5}`

Represents a collection of WeldMirror objects.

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
| `Item(index As Variant)` | [WeldMirror*](WeldMirror.md) | The items in a collection. |
| `Add(PatternPlane As Object, NumberOfFeatures As Long, FeatureArray As SAFEARRAY(Object)*, PatternType As PatternTypeConstants)` | [WeldMirror*](WeldMirror.md) | Adds an occurrence of the referenced object. |
