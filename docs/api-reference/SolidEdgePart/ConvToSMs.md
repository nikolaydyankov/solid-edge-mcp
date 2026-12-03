<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ConvToSMs

## ConvToSMs

*dispinterface* · `{822538C3-693D-48C6-860B-8E6D50E41544}`

A collection of Convert to Sheet Metal objects.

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
| `Item(index As Variant)` | [ConvToSM*](ConvToSM.md) | The items in a collection. |
| `Add(RefFace As Object, [nEdgeNum As Long], [EdgesArray As SAFEARRAY(Object)*], [BRType As Variant], [dBRWidth As Double], [dBRLength As Double])` *(hidden)* | [ConvToSM*](ConvToSM.md) | Adds an occurrence of the referenced object. |
| `AddEx(RefFace As Object, [vtEdgeNum As Variant], [EdgesArray As SAFEARRAY(Variant)*], [vtBRType As Variant], [vtBRWidth As Variant], [vtBRLength As Variant])` | [ConvToSM*](ConvToSM.md) | Adds an occurrence of the referenced object. |
| `AddByBendDeductionOrBendAllowance(RefFace As Object, [vtEdgeNum As Variant], [EdgesArray As SAFEARRAY(Variant)*], [vtBRType As Variant], [vtBRWidth As Variant], [vtBRLength As Variant], [vtBendRadius As Variant], [vtNeutralFactor As Variant], [vtBendCalculationMethod As Variant], [vtBendCalculationMethodValue As Variant])` | [ConvToSM*](ConvToSM.md) | Converts To Sheetmetal using Bend Deduction or Bend Allowance optionally |
