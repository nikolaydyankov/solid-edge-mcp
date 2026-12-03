<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _ISEDCurveVertex

## _ISEDCurveVertex

*interface* · hidden · `{AD43AA19-68A3-4550-A7CF-DEE36DF9C731}`

Holds the topological position of the endpoint of an Edge.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |
| `UpdatesCounter` | `Long` | read-only | Returns the number of times the referenced object has been modified. |
| `ID` | `Int` | read-only | Returns the Parasolid ID of the Vertex. |
| `Tag` | `Int` | read-only | Returns the Parasolid Tag of the Vertex. |
| `Body` | `Object` | read-only | Returns the Body of the Vertex. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetPointData([in,out] Point As SAFEARRAY(Double)*)` | `void` | Returns the point data for the referenced object. |
| `GetReferenceKey([in,out] ReferenceKey As SAFEARRAY(Byte)*, [[out] KeySize As Variant*])` | `void` | Returns a reference key for the referenced object. |
