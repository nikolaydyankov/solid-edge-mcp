<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SplitCurves

## SplitCurves

*dispinterface* · `{1A61EFEF-4857-4218-A450-07AC95511E46}`

Represents a collection of SplitCurve objects.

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
| `Item(index As Variant)` | [SplitCurve*](SplitCurve.md) | The items in a collection. |
| `Add(NumberOfCurves As Long, CurvesArray As SAFEARRAY(Object)*, NumberOfSecondaries As Long, SecondaryArray As SAFEARRAY(Object)*)` | [SplitCurve*](SplitCurve.md) | Adds an occurrence of the referenced object. |
| `AreCurvesValid(NumberOfCurves As Long, CurvesArray As SAFEARRAY(Object)*)` | `Boolean` | Verifies that the input curves for the referenced SplitCurves collection are construction curves. |
