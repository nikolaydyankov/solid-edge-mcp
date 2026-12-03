<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Subtracts

## Subtracts

*dispinterface* · `{D0C9F70D-C750-42A7-8B55-0220803D3026}`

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
| `Item(index As Variant)` | [Subtract*](Subtract.md) | The items in a collection. |
| `Add(nNumTargets As Long, TargetArray As SAFEARRAY(Object)*, nNumTools As Long, ToolsArray As SAFEARRAY(Object)*, DirectionArray As SAFEARRAY(SESubtractDirection)*, TargetDesignBodyOption As SETargetDesignBodyOption, TargetConstructionBodyOption As SETargetConstructionBodyOption)` | [Subtract*](Subtract.md) |  |
| `AddEx(nNumTargets As Long, TargetArray As SAFEARRAY(Object)*, nNumTools As Long, ToolsArray As SAFEARRAY(Object)*, DirectionArray As SAFEARRAY(SESubtractDirection)*, TargetDesignBodyOption As SETargetDesignBodyOption, TargetConstructionBodyOption As SETargetConstructionBodyOption, vbRecognizeHole As Boolean, vbRecognizeThreads As Boolean, vbApplyNearestLargerStandardHole As Boolean, vbDoNotRecognizeHolesGreaterThan As Boolean, RecognizeMaxHoleDiaLimit As Double)` | [Subtract*](Subtract.md) |  |
| `AddWithRegions(nNumTargets As Long, TargetArray As SAFEARRAY(Object)*, nNumTools As Long, ToolsArray As SAFEARRAY(Object)*, DirectionArray As SAFEARRAY(SESubtractDirection)*, nNumToolFacesForRegion As Long, ToolFacesArrayForRegion As SAFEARRAY(Object)*, TargetDesignBodyOption As SETargetDesignBodyOption, TargetConstructionBodyOption As SETargetConstructionBodyOption, vbRecognizeHole As Boolean, vbRecognizeThreads As Boolean, vbApplyNearestLargerStandardHole As Boolean, vbDoNotRecognizeHolesGreaterThan As Boolean, RecognizeMaxHoleDiaLimit As Double)` | [Subtract*](Subtract.md) |  |
