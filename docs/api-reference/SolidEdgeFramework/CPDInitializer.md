<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / CPDInitializer

## CPDInitializer

*dispinterface* · `{B7CCF9E0-0A3C-4ED4-859B-60097E8057ED}`

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetDocuments([out] psaDocs As SAFEARRAY(Variant)*)` | `void` | Get Documents on CPD |
| `GetPropertiesInfo(bstrDocName As String, [out] pvPropInfo As Variant*)` | `void` | Gets properties on CPD for a given document |
| `SetPropertiesInfo(bstrDocName As String, vPropInfo As Variant)` | `void` | Sets Properties for a given document |
| `GetItemTypes(bstrDocName As String, [out] psaItemTypes As SAFEARRAY(Variant)*)` | `void` | Gets Item Types for a given document |
| `GetMappedPropertiesInfo(bstrDocName As String, bstrItemType As String, [out] pvPropInfo As Variant*)` | `void` | Gets mapped properties for a given document |
| `SetControlsBehavior(vbDisableAssignAllButtonAndMenu As Boolean, vbDisableRestoreButton As Boolean, vbDisableItemIDCell As Boolean, vbDisableItemRevisionCell As Boolean, vbDisableItemNameCell As Boolean, vbDisableDatasetNameCell As Boolean)` | `void` | Sets Controls behavior on CPD |
