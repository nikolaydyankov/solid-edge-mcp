<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / Layouts

## Layouts

*dispinterface* · `{3C883F04-9BDF-11D3-A473-00500471D7AC}`

Collection of Assembly Layouts.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Visible` | `Boolean` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Layout*](Layout.md) | The items in a collection. |
| `Add(AsmRefPlane As AsmRefPlane*, [ReturnExisting As Variant], [[out] Status As Variant*])` | [Layout*](Layout.md) | Adds an occurrence of the Layout object. |
| `AddByTearOff(ProfileCurveBodyEdges As SAFEARRAY(Object)*, TearOffSketchPlane As Object, bAssociative As Boolean, bCopy As Boolean, [[out] Status As Variant*])` | [Layout*](Layout.md) | Creates an assembly tearoff sketch (layout) in the local assembly. |
