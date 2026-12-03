<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SolidSweptCutouts

## SolidSweptCutouts

*dispinterface* · `{A32253C8-33B4-45C5-AD63-B81CFCA364C7}`

A collection of Solid Swept Cutout objects.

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
| `Add(pTargetBody As Object, pToolBody As Object, pPath As Object, pRotationAxis As Object, pLockDirection As Object, bToolOnPath As Boolean, bProtrusion As Boolean)` | [SolidSweptCutout*](SolidSweptCutout.md) | Adds an occurrence of the referenced object. |
| `AddEx(pTargetBody As Object, pToolBody As Object, pPath As Object, pRotationAxis As Object, pLockDirection As Object, bToolOnPath As Boolean, bToolNormSurface As Boolean)` | [SolidSweptCutout*](SolidSweptCutout.md) | Adds an occurrence of the referenced object. |
