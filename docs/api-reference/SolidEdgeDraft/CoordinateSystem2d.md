<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / CoordinateSystem2d

## CoordinateSystem2d

*dispinterface* · `{302D8645-AA5F-11D3-9080-00C04F79B2C6}`

Represents an occurrence of a user-defined coordinate system from a 3d model in a DrawingView.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read-only | Returns the name of the referenced object. |
| `Type` | `Long` | read-only | Specifies the type of the object being referenced. |
| `IsDefault` | `Boolean` | read-only | Specifies whether the referenced CoordinateSystem2d object represents the default coordinate system (True) or a user-defined coordinate system (False). |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetOrigin([out] XOrigin As Double*, [out] YOrigin As Double*)` | `void` | Returns the origin for the referenced object. |
| `GetAxisProperties(AxisDesignation As CoordinateSystem2dAxisConstants, [out] Name As String*, [out] AxisX As Double*, [out] AxisY As Double*)` | `void` | Returns alignment axis information for the referenced CoordinateSystem2d object. |
