<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / CrossCurves

## CrossCurves

*dispinterface* · `{3ABC1FC4-4934-428E-8F97-E9ACE7EC6090}`

Represents a collection of CrossCurve objects.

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
| `Item(index As Variant)` | [CrossCurve*](CrossCurve.md) | The items in a collection. |
| `Add(NumberOfProfilesInSet1 As Long, ProfileSet1 As SAFEARRAY(Object)*, NumberOfProfilesInSet2 As Long, ProfileSet2 As SAFEARRAY(Object)*)` | [CrossCurve*](CrossCurve.md) | Adds an occurrence of the referenced object. |
