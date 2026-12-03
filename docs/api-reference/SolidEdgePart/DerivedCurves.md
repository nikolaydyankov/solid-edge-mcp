<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / DerivedCurves

## DerivedCurves

*dispinterface* · `{2024C0D2-4B6A-4403-9745-391AA31AA3A5}`

Represents a collection of DerivedCurve objects.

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
| `Item(index As Variant)` | [DerivedCurve*](DerivedCurve.md) | The items in a collection. |
| `Add(NumberOfInputEdges As Long, EdgesArray As SAFEARRAY(Object)*, CurveType As DerivedCurveTypeConstants)` | [DerivedCurve*](DerivedCurve.md) | Adds an occurrence of the referenced object. |
