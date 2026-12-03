<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SolidSweptProtrusions

## SolidSweptProtrusions

*dispinterface* · `{78DEF6C5-B6C1-45E7-9056-572B84C7335A}`

A collection of Solid Swept Protrusion objects.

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
| `Add(pTargetBody As Object, pToolBody As Object, pPath As Object, pRotationAxis As Object, pLockDirection As Object, bToolOnPath As Boolean, bProtrusion As Boolean)` | [SolidSweptProtrusion*](SolidSweptProtrusion.md) | Adds an occurrence of the referenced object. |
| `AddEx(pTargetBody As Object, pToolBody As Object, pPath As Object, pRotationAxis As Object, pLockDirection As Object, bToolOnPath As Boolean, bToolNormSurface As Boolean)` | [SolidSweptProtrusion*](SolidSweptProtrusion.md) | Adds an occurrence of the referenced object. |
