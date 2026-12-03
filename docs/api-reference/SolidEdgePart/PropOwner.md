<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / PropOwner

## PropOwner

*dispinterface* · `{62638455-F2E7-43FA-ACB2-D3BF4A3533ED}`

Study Owner Interface

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [OverProp*](OverProp.md) | Get override property object from propowner. The count strats from 1. |
| `AddFEAProperty(arrstudyGeomProxies As SAFEARRAY(Object)*, [out] ppMeshCtrl As Object*)` | `void` | Create a new property object. |
| `EditFEAProperty(ppMeshCtrl As Object, arrstudyGeomProxies As SAFEARRAY(Object)*)` | `void` | Edit existing property by modifying parameters like material, thickness etc. |
