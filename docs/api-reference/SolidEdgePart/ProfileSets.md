<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ProfileSets

## ProfileSets

*dispinterface* · `{FB6BF141-F4F4-11CE-8BB6-080036ACF801}`

A collection of ProfileSet objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [ProfileSet*](ProfileSet.md) | The items in a collection. |
| `Add()` | [ProfileSet*](ProfileSet.md) | Adds an occurrence of the referenced object. |
| `CreateIncludedProfile(pSketchProfileDisp As Object)` | [Profile*](Profile.md) | Creating included profile from sketch profile |
| `CreateIncludeProfileFromRegionFaces(NumberOfRegionFaces As Long, RegionFaces As SAFEARRAY(Object)*)` | [Profile*](Profile.md) | Creates included profile from a non-sync sketch's region body's faces |
