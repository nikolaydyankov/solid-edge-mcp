<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Points3D

## Points3D

*dispinterface* · `{6F7F088F-F1F5-4B76-81D2-44D9A7A2A1ED}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Style(index As Long)` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [Point3D*](Point3D.md) |  |
| `Add(NumberOfValues As Long, Array As SAFEARRAY(Double)*)` | [Point3D*](Point3D.md) |  |
| `GetPointByIndex(nPointIDKnown As ULong)` | `SAFEARRAY(Double)` |  |
| `GetPointByPosition(x As Double, y As Double, z As Double)` | `ULong` |  |
| `GetDispatchByIndex(PointID As ULong)` | `SAFEARRAY(Double)` |  |
| `SetStyle(index As Long, Style As Object*)` | `void` |  |
| `Edit(index As Long, NumberOfValues As Long, Array As SAFEARRAY(Double)*)` | `void` |  |
