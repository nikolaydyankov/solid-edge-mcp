<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / MirrorCopies

## MirrorCopies

*dispinterface* · `{BB5B8493-16E3-11D0-9CD2-0800365D0602}`

A collection of MirrorCopy objects.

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
| `Item(index As Variant)` | [MirrorCopy*](MirrorCopy.md) | The items in a collection. |
| `Add(PatternPlane As Object, NumberOfFeatures As Long, FeatureArray As Variant)` | [MirrorCopy*](MirrorCopy.md) | Adds an occurrence of the referenced object. |
| `AddSync(NumberOfFeatures As Long, FeatureArray As SAFEARRAY(Object)*, MirrorPlane As Object, MirrorOption As Boolean*)` | [MirrorCopy*](MirrorCopy.md) | Adds an occurrence of the referenced object. |
| `AddSyncEx(NumberOfFeatures As Long, FeatureArray As SAFEARRAY(Object)*, MirrorPlane As Object, MirrorOption As MirrorOptionConstants, [out] NumberOfMirrorFeatures As Long*, [in,out] MirrorFeatures As SAFEARRAY(Object)*)` | `void` | Adds an occurrence of the referenced object. |
