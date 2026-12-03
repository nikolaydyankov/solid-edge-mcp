<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / UserDefinedPatterns

## UserDefinedPatterns

*dispinterface* · `{A87EC199-E3C9-11CE-9336-080036B65002}`

A collection of User-DefinedPattern objects.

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
| `Item(index As Variant)` | [UserDefinedPattern*](UserDefinedPattern.md) | The items in a collection. |
| `AddByProfiles(NumberOfProfiles As Long, ProfilesArray As Variant, SeedFeature As Object)` | [UserDefinedPattern*](UserDefinedPattern.md) | Adds a UserDefinedPattern object. |
