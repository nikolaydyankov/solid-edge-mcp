<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / OverProp

## OverProp

*dispinterface* · `{772D4F69-A5FA-4AC3-8FF4-8BB95E53CE5D}`

Study Owner Interface

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Delete a particular OverrideProperty object. |
| `SetMaterial(bstrMatlName As String)` | `void` | Set material on the face selected for applying override property. |
| `GetMaterial([out] bstrMatlName As String*)` | `void` | Get material applied on the the face selected for override property. |
| `SetPlatePropID(nPlatePropID As Int)` | `void` | Set Prop id. |
| `GetPlatePropID([out] nPlatePropID As Int*)` | `void` | Get Prop id. |
| `SetGeometries(arrStudyGeomeProxies As SAFEARRAY(Object)*)` | `void` | Set edges/faces/vertices etc as geometry to apply override property on. |
| `GetGeometries([out] arrStudyGeomeProxies As SAFEARRAY(Object)*)` | `void` | Get an array of geometry objects on which the override property has been applied. |
