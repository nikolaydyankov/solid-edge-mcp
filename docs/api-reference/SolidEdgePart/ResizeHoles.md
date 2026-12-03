<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ResizeHoles

## ResizeHoles

*dispinterface* · `{7FA0C575-D78B-470F-8AEA-625A91486052}`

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
| `Item(index As Variant)` | [ResizeHole*](ResizeHole.md) |  |
| `Add(NumOfHoleFaces As Long, FaceArray As SAFEARRAY(Object)*, dDiameter As Double, ExtTypeValue As FeaturePropertyConstants, ThreadHoleData As HoleData*)` | [ResizeHole*](ResizeHole.md) |  |
