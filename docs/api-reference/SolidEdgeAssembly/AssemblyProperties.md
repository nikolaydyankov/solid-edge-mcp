<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyProperties

## AssemblyProperties

*dispinterface* · `{282CF056-A43A-453D-9C3A-DEC7CE854411}`

Collection of AssemblyProperty objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `DefaultCustomOccurrenceProperties` | [DefaultCustomOccurrenceProperties*](DefaultCustomOccurrenceProperties.md) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [AssemblyProperty*](AssemblyProperty.md) | The items in a collection. |
| `AddProperty(MemberName As String)` | [AssemblyProperty*](AssemblyProperty.md) | Adds a new property. |
| `LoadCustomOccurrenceProperties()` | `void` |  |
| `DeleteCustomOccurrenceProperties(CustomOccurrencePropertyNames As SAFEARRAY(String)*)` | `void` |  |
