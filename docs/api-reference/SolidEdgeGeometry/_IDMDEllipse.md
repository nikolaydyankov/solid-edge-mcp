<!-- SolidEdgeGeometry (geometry.tlb) -->
[SolidEdgeGeometry](README.md) / _IDMDEllipse

## _IDMDEllipse

*interface* · hidden · `{09FCA082-DFBF-11D0-A275-080036C5ED02}`

Represents the ellipse surface geometry to provide access to information about the faces of a solid.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `MinorMajorRatio` | `Double` | read-only | Returns the ratio of the minor axis length relative to the length of the major axis for the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Type` | [GNTTypePropertyConstants](enums.md#gnttypepropertyconstants) | read-only | Returns a member of the GNTTypePropertyConstants set to indicate the type of the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetAxisVector([in,out] AxisVector As SAFEARRAY(Double)*)` | `void` | Returns the unit vector that defines the axis of the referenced object. |
| `GetCenterPoint([in,out] CenterPoint As SAFEARRAY(Double)*)` | `void` | Returns the point that is the center of the referenced object. |
| `GetEllipseData([in,out] CenterPoint As SAFEARRAY(Double)*, [in,out] AxisVector As SAFEARRAY(Double)*, [in,out] MajorAxis As SAFEARRAY(Double)*, [out] MinorMajorRatio As Double*)` | `void` | Returns the surface geometry data on the referenced Ellipse object. |
| `GetMajorAxis([in,out] MajorAxis As SAFEARRAY(Double)*)` | `void` | Returns the coordinates of the major axis vector for the referenced object. |
