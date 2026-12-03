<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Profiles

## Profiles

*dispinterface* · `{85D1C190-389B-11CE-BA48-080036250302}`

A collection of Profile objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `FeatureCommandType` | `Long` | read/write | Sets and returns the type of feature for which the profile is being created. |
| `FeatureCommand` *(hidden)* | `Long` | read/write | Sets and returns an interface pointer to the command that will be restarted when the profile environment is exited. |
| `ValidationCriteria` *(hidden)* | `ULong` | read/write | Specifies the validation criteria of a Profile Validation type. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [Profile*](Profile.md) | The items in a collection. |
| `Add(pRefPlaneDisp As Object)` | [Profile*](Profile.md) | Adds an occurrence of the referenced object. |
