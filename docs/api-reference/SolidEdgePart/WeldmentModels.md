<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WeldmentModels

## WeldmentModels

*dispinterface* · `{A75FE42E-1BA6-11D4-A41E-0004AC96A939}`

A collection of WeldmentModel objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [WeldmentModel*](WeldmentModel.md) | The items in a collection. |
| `AddAssemblyWeldmentByDocument(AssemblyDocument As Object, OccurrencesOptions As AssemblyWeldmentOccurrencesOptionsConstants, [NumberOfOccurrences As Variant], [Occurrences As Variant])` | [WeldmentModel*](WeldmentModel.md) | Adds an assembly weldment by document. |
| `AddAssemblyWeldmentByFile(AssemblyFileName As String, OccurrencesOptions As AssemblyWeldmentOccurrencesOptionsConstants, [NumberOfReferenceKeys As Variant], [SizesOfReferenceKeys As Variant], [ReferenceKeys As Variant], [[out] NumberOfNonBindingReferenceKeys As Variant*], [[out] NonBindingReferenceKeys As Variant*])` | [WeldmentModel*](WeldmentModel.md) | Adds an assembly weldment by file. |
