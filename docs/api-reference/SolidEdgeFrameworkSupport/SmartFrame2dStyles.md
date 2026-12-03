<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / SmartFrame2dStyles

## SmartFrame2dStyles

*dispinterface* · `{E1C88630-37AC-11CE-BB8E-08003601BB4E}`

A collection of SmartFrame2dStyle objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [SmartFrame2dStyle*](SmartFrame2dStyle.md) | The items in a collection. |
| `Add(Name As String, Parent As String)` | [SmartFrame2dStyle*](SmartFrame2dStyle.md) | Adds an occurrence of the referenced object. |
