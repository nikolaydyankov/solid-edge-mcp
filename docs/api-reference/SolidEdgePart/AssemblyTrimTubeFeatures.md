<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / AssemblyTrimTubeFeatures

## AssemblyTrimTubeFeatures

*dispinterface* · `{0F8078F1-357A-48D5-A943-258B746A5490}`

Represents a collection of Assembly Tube Trim Feature objects.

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
| `Item(index As Variant)` | [AssemblyTrimTubeFeature*](AssemblyTrimTubeFeature.md) | The items in a collection. |
| `Add(pPrimaryTube As Object, ulNumSecondaryTubes As ULong, pSecondaryTubes As SAFEARRAY(Object)*)` | [AssemblyTrimTubeFeature*](AssemblyTrimTubeFeature.md) | Adds an occurrence of the referenced object. |
