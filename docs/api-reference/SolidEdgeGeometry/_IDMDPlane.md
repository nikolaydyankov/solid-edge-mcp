<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDPlane

## _IDMDPlane

*interface* · hidden · `{8E2F94D0-EBA2-11D0-BC5E-0800360D1403}`

Represents the plane surface geometry to provide access to information about the faces of a solid.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetNormalVector([in,out] NormalVector As SAFEARRAY(Double)*)` | `void` | Returns a unit vector that is perpendicular to the referenced plane. |
| `GetPlaneData([in,out] RootPoint As SAFEARRAY(Double)*, [in,out] NormalVector As SAFEARRAY(Double)*)` | `void` | Returns the surface geometry data on the referenced Plane object. |
| `GetRootPoint([in,out] RootPoint As SAFEARRAY(Double)*)` | `void` | Returns the coordinates of a point that is on the referenced object. |
| `GetPlaneProperties(ReqRelAccy As Double, [out] Area As Double*, [in,out] RootPoint As SAFEARRAY(Double)*, [in,out] Moments As SAFEARRAY(Double)*, [in,out] PrincipalAxes As SAFEARRAY(Double)*, [out] RelAccyAchieved As Double*)` | `void` | Returns the properties of the referenced Plane object. |
