<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / TemplateManager

## TemplateManager

*dispinterface* · `{B6861A91-0AE6-465D-A7E8-9CE03269B9CD}`

TemplateManager object to manage template documents and template lists

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetActiveTemplates([out] bstrActiveListPath As String*, [out] eActiveListType As TemplatesListType*, [out] astrActiveTemplates As SAFEARRAY(String)*)` | `void` | Return list of active templates |
