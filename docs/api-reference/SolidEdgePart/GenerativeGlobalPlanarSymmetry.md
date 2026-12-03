<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / GenerativeGlobalPlanarSymmetry

## GenerativeGlobalPlanarSymmetry

*dispinterface* · `{865BD71E-7E2F-4548-935A-FC397B4F63E4}`

Generative Design global planar symmetry constraint object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Suppress` | `Boolean` | read/write | Whether or not the global planar symmetry constraint is suppressed from participating in the Generative Design study. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `SetPlanarSymmetryOptions(PlanarSymmetryType As GenerativePlanarSymmetryTypeConstants, pPlanes As SAFEARRAY(Object)*)` | `void` | Sets the global planar symmetry constraint options like planar symmetry type and plane(s). |
| `GetPlanarSymmetryOptions([out] PlanarSymmetryType As GenerativePlanarSymmetryTypeConstants*, [out] pPlanes As SAFEARRAY(Object)*)` | `void` | Returns the global planar symmetry constraint options like planar symmetry type and plane(s). |
