<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDSphere

## _IDMDSphere

*interface* · hidden · `{F925AA84-F74F-11D0-BC6A-0800360D1403}`

Represents the sphere surface geometry to provide access to information about the faces of a solid.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Radius` | `Double` | read-only | Returns the radius of the referenced object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetCenterPoint([in,out] CenterPoint As SAFEARRAY(Double)*)` | `void` | Returns the point that is the center of the referenced object. |
| `GetSphereData([in,out] CenterPoint As SAFEARRAY(Double)*, [out] Radius As Double*)` | `void` | Returns the surface geometry data on the referenced Sphere object. |
