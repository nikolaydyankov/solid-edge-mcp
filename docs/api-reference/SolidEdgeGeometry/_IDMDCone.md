<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDCone

## _IDMDCone

*interface* · hidden · `{F925AA80-F74F-11D0-BC6A-0800360D1403}`

Represents the cone surface geometry to provide access to information about the faces of a solid.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Expanding` | `Boolean` | read-only | Returns True if the referenced object flares outward (increases in radius) progressing along the axis-vector from the basepoint. |
| `HalfAngle` | `Double` | read-only | Returns the acute angle subtended between the axis and a generator of the referenced cone. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Radius` | `Double` | read-only | Returns the radius of the referenced object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetAxisVector([in,out] AxisVector As SAFEARRAY(Double)*)` | `void` | Returns the unit vector that defines the axis of the referenced object. |
| `GetBasePoint([in,out] BasePoint As SAFEARRAY(Double)*)` | `void` | Returns the center of the base of the referenced object. |
| `GetConeData([in,out] BasePoint As SAFEARRAY(Double)*, [in,out] AxisVector As SAFEARRAY(Double)*, [out] Radius As Double*, [out] HalfAngle As Double*, [out] Expanding As Boolean*)` | `void` | Returns the surface geomtry data on the referenced cone object. |
