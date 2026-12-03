<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / CPDInitializerBiDM

## CPDInitializerBiDM

*dispinterface* · `{10B0F1EC-377E-4D9F-A133-AA79F510E831}`

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetDocuments([out] psaDocs As SAFEARRAY(Variant)*)` | `void` | Get Documents on CPD |
| `GetPropertiesInfo(bstrDocName As String, [out] pvPropInfo As Variant*)` | `void` | Gets properties on CPD for a given document |
| `SetPropertiesInfo(bstrDocName As String, vPropInfo As Variant)` | `void` | Sets Properties for a given document |
| `SetControlsBehavior(vbDisableAssignAllButtonAndMenu As Boolean, vbDisableDocumentNumberCell As Boolean, vbDisableRevisionIDCell As Boolean)` | `void` | Sets Controls behavior on CPD |
