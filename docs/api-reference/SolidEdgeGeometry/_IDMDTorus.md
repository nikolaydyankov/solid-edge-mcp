<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDTorus

## _IDMDTorus

*interface* · hidden · `{F925AA86-F74F-11D0-BC6A-0800360D1403}`

Represents the torus surface geometry to provide access to information about the faces of a solid.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `MajorRadius` | `Double` | read-only | Returns or sets the radius of the major axis for the referenced object. |
| `MinorRadius` | `Double` | read-only | Returns or sets the radius of the minor axis for the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetAxisVector([in,out] AxisVector As SAFEARRAY(Double)*)` | `void` | Returns the unit vector that defines the axis of the referenced object. |
| `GetCenterPoint([in,out] CenterPoint As SAFEARRAY(Double)*)` | `void` | Returns the point that is the center of the referenced object. |
| `GetTorusData([in,out] CenterPoint As SAFEARRAY(Double)*, [in,out] AxisVector As SAFEARRAY(Double)*, [out] MajorRadius As Double*, [out] MinorRadius As Double*)` | `void` | Returns the surface geometry data on the referenced Torus object. |
