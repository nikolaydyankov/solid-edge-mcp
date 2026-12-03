<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / ComplexStrings2d

## ComplexStrings2d

*dispinterface* · `{2BD8E8D0-912B-11CE-976E-08003601E26D}`

A collection of ComplexString2d objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [ComplexString2d*](ComplexString2d.md) | The items in a collection. |
| `AddByObjects(ArraySize As Long, members As SAFEARRAY(Object)*)` | [ComplexString2d*](ComplexString2d.md) | For Boundary2d objects, create an object that fills a region defined by the flood point and specified geometric objects.  For ComplexString2d objects, creates an object from an array of end-connected graphic objects. |
