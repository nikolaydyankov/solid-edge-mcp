<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Threads

## Threads

*dispinterface* · `{5E4FB9B1-AEDF-11D1-A249-080036BFCD02}`

A collection of Thread objects.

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
| `Item(index As Variant)` | [Thread*](Thread.md) | The items in a collection. |
| `Add(HoleData As Object, NumberOfCylinders As Long, CylinderArray As Variant, CylinderEndArray As Variant, [Reserved1 As Variant], [Reserved2 As Variant])` | [Thread*](Thread.md) | Adds an occurrence of the referenced object. |
| `AddEx(HoleData As Object, NumberOfCylinders As Long, CylinderArray As Variant, CylinderEndArray As Variant, bPhysicalThread As Boolean, [Reserved1 As Variant], [Reserved2 As Variant])` | [Thread*](Thread.md) | Adds an occurrence of the referenced Physical Thread object. |
