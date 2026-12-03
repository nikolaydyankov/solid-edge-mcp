<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / PredefineRelationProducer

## PredefineRelationProducer

*dispinterface* · `{89780597-2EEC-47C8-876F-5D87F554F217}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `DefaultGroup` | `UInt` | read/write |  |
| `Application` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GroupCount()` | `Int` |  |
| `MagneticGroupCount()` | `Int` |  |
| `HasAssemblyCaptureFitRelation()` | `Boolean` |  |
| `AddPredefineRelationGroup(bstrGroupName As String, ePolarity As PredefineRelationGroupPolarityConstants, bSetDefault As Boolean)` | `UInt` |  |
| `SetCaptureFitDefault(bCaptureFitDefault As Boolean)` | `void` |  |
| `ClearDefault()` | `void` |  |
| `SetGroupName(nGroupId As UInt, bstrGroupName As String)` | `void` |  |
| `GetGroupName(nGroupId As UInt)` | `String` |  |
| `SetGroupPolarity(nGroupId As UInt, ePolarity As PredefineRelationGroupPolarityConstants)` | `void` |  |
| `GetGroupPolarity(nGroupId As UInt)` | [PredefineRelationGroupPolarityConstants](enums.md#predefinerelationgrouppolarityconstants) |  |
| `GetRelationCount(nGroupId As UInt)` | `Int` |  |
| `GetCaptureFitRelationCount()` | `Int` |  |
| `DeleteGroups(numDeleteGroups As Int, pnDeleteGroupIds As UInt*)` | `void` |  |
| `GetRelationData(nGroupId As UInt, nRelationIndex As Int, [[out] ppElement As Object*], [[out] pRelationType As CapturedRelationshipTypeConstants*], [[out] pOffsetType As CapturedRelationshipOffsetTypeConstants*], [[out] pdOffsetOne As Double*], [[out] pdOffsetTwo As Double*])` | `void` |  |
| `SetRelationData(nGroupId As UInt, nRelationIndex As Int, pElement As Object, relationType As CapturedRelationshipTypeConstants, offsetType As CapturedRelationshipOffsetTypeConstants, dOffsetOne As Double, dOffsetTwo As Double)` | `void` |  |
| `DeleteRelation(nGroupId As UInt, nRelationIndex As Int)` | `void` |  |
| `AddMateRelation(nGroupId As UInt, pElement As Object, [pOffsetType As CapturedRelationshipOffsetTypeConstants*], [pdOffsetOne As Double*], [pdOffsetTwo As Double*])` | `void` |  |
| `AddPlanarRelation(nGroupId As UInt, pElement As Object, [pOffsetType As CapturedRelationshipOffsetTypeConstants*], [pdOffsetOne As Double*], [pdOffsetTwo As Double*])` | `void` |  |
| `AddAxialRelation(nGroupId As UInt, pElement As Object)` | `void` |  |
| `AddTangentRelation(nGroupId As UInt, pElement As Object, [pOffsetType As CapturedRelationshipOffsetTypeConstants*], [pdOffsetOne As Double*], [pdOffsetTwo As Double*])` | `void` |  |
| `AddConnectRelation(nGroupId As UInt, pElement As Object, [pOffsetType As CapturedRelationshipOffsetTypeConstants*], [pdOffsetOne As Double*], [pdOffsetTwo As Double*])` | `void` |  |
| `AddParallelRelation(nGroupId As UInt, pElement As Object, [pOffsetType As CapturedRelationshipOffsetTypeConstants*], [pdOffsetOne As Double*], [pdOffsetTwo As Double*])` | `void` |  |
