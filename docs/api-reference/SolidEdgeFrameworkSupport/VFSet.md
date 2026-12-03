<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / VFSet

## VFSet

*dispinterface* · `{8D842BA2-E9F0-11CE-9DFD-08003601E012}`

A View Filter Set object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetCriteria(Name As String, Scope As Long, Color As Long, Width As Double, LINESTYLE As String, DISPLAY As Boolean, Locate As Boolean, flagsToSet As Long)` | `void` | Sets the criteria for the referenced VFSet object. |
| `GetCriteria(Name As String, Scope As Long, [out] Color As Long*, [out] Width As Double*, [out] LINESTYLE As String*, [out] DISPLAY As Boolean*, [out] Locate As Boolean*, flagsToSet As Long)` | `void` | Returns the criteria for the referenced VFSet object. |
| `ResetAll(Scope As Long)` | `void` | Resets the criteria for the referenced VFSet object. |
| `SetAll(Scope As Long, Color As Long, Width As Double, LINESTYLE As String, DISPLAY As Boolean, Locate As Boolean, flagsToSet As Long)` | `void` |  |
| `CheckForDefault([out] bSetting As Boolean*)` | `void` |  |
