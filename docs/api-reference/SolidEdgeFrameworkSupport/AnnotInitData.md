<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / AnnotInitData

## AnnotInitData

*dispinterface* · `{D943A5EB-D2ED-4FF8-8325-F7394EAC4831}`

Stores the data required to create an annotation. Use with AddPMIAnnotations() method. This is the only way to create PMI annotations.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetTerminatorElement(Object As Object, IsKeyPoint As Boolean, UseVirtualEdge As Boolean, x As Double, y As Double, z As Double)` *(hidden)* | `void` | Sets terminator element data. Object must be 2d geometry, reference, or edge or vertex (for PMI).UseVirtualEdge is used for PMI. |
| `ClearTerminatorElement()` | `void` | Clears the terminator element data. |
| `SetConnectElement(Object As Object, IsKeyPoint As Boolean, UseVirtualEdge As Boolean, x As Double, y As Double, z As Double)` *(hidden)* | `void` | Sets connect element data. Object must be 2d geometry, reference, or edge or vertex (for PMI).UseVirtualEdge is used for PMI. |
| `ClearConnectElement()` | `void` | Clears the connect element data. |
| `ClearCreationData()` | `void` | Resets all the data in this AnnotInitData object. |
| `SetPlane(Plane As Object)` | `void` | Sets the plane in which the annotation will be created.  This is used only for creating PMI annotations. (XY plane is the default plane) |
| `ClearPlane()` | `void` | Clears the annotation plane. |
| `SetTerminatorElementEx(Object As Object, IsKeyPoint As Boolean, x As Double, y As Double, z As Double)` | `void` | Sets terminator element data. Object must be 2d geometry, reference, or edge or vertex (for PMI). |
| `SetConnectElementEx(Object As Object, IsKeyPoint As Boolean, x As Double, y As Double, z As Double)` | `void` | Sets connect element data. Object must be 2d geometry, reference, or edge or vertex (for PMI). |
| `SetFirstElement(Object As Object, IsKeyPoint As Boolean, x As Double, y As Double, z As Double)` | `void` | Sets first element data. Object must be 2d geometry, reference, or edge or vertex (for PMI). |
| `ClearFirstElement()` | `void` | Clears the first element data. |
| `SetSecondElement(Object As Object, IsKeyPoint As Boolean, x As Double, y As Double, z As Double)` | `void` | Sets second element data. Object must be 2d geometry, reference, or edge or vertex (for PMI). |
| `ClearSecondElement()` | `void` | Clears the second element data. |
| `SetThirdElement(Object As Object, IsKeyPoint As Boolean, x As Double, y As Double, z As Double)` | `void` | Sets third element data. Object must be 2d geometry, reference, or edge or vertex (for PMI). |
| `ClearThirdElement()` | `void` | Clears the third element data. |
