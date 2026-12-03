<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEAssemblyConfigurationChangeEvents

## ISEAssemblyConfigurationChangeEvents

*interface* · `{0D615FCE-D0B2-4FE4-8E31-6719619B3FF3}`

Fires AssemblyConfigurationChange user interface events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `OnBeforeAssemblyConfigurationChange(theDocument As Object, varConfigNames As Variant*, nConfigNameCount As Int)` | `void` | Occurs before assembly configuration is changed. |
| `OnAfterAssemblyConfigurationChange(theDocument As Object, varConfigNames As Variant*, nConfigNameCount As Int)` | `void` | Occurs when assembly configuration is changed. |
