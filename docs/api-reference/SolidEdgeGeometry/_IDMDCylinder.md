<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDCylinder

## _IDMDCylinder

*interface* · hidden · `{F925AA82-F74F-11D0-BC6A-0800360D1403}`

Represents the cylinder surface geometry to provide access to information about the faces of a solid.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Radius` | `Double` | read-only | Returns the radius of the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetAxisVector([in,out] AxisVect As SAFEARRAY(Double)*)` | `void` | Returns the unit vector that defines the axis of the referenced object. |
| `GetBasePoint([in,out] BasePoint As SAFEARRAY(Double)*)` | `void` | Returns the center of the base of the referenced object. |
| `GetCylinderData([in,out] BasePoint As SAFEARRAY(Double)*, [in,out] AxisVector As SAFEARRAY(Double)*, [out] Radius As Double*)` | `void` | Returns the surface geomtry data on the referenced cylinder object. |
