<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / ModelLink

## ModelLink

*dispinterface* · `{A32FC151-10C7-11D0-A1C3-08003627CF02}`

Represents a member of the ModelLinks collection object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `FileName` | `String` | read-only | Sets and returns the file name for the referenced object. |
| `ModelType` | [ModelLinkTypeConstants](enums.md#modellinktypeconstants) | read-only | Returns the model type for the referenced ModelLink or ModelNode object. |
| `ModelDocument` | `Object` | read-only | Returns the document object of the source model file for the referenced ModelLink object. |
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `ModelNodes` | [ModelNodes*](ModelNodes.md) | read-only | Returns the ModelNodes collection object for the referenced ModelLink or ModelNode object. |
| `GeometricVersion` | `Long` | read-only | Returns a value that is incremented each time the geometry of an associated document is changed. |
| `ModelWelds` *(hidden)* | [ModelWelds*](ModelWelds.md) | read-only | Returns the ModelWelds collection object. |
| `IsAssemblyFamilyMember` | `Boolean` | read-only | Returns True if the ModelLink is one of an AssemblyFamilyMember. |
| `AssemblyFamilyMemberName` | `String` | read-only | Returns the AssemblyFamilyMember name for the referenced object. |
| `ModelOutOfDate` | `Boolean` | read-only | Returns wether or not the underlying model is out-of-date. |
| `IndexReference` | `Long` | read-only | Returns the 1 based index of the model link. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Range2d(view As ViewOrientationConstants, [out] lowX As Double*, [out] lowY As Double*, [out] highX As Double*, [out] highY As Double*, [ConfigFileName As Variant], [ConfigurationName As Variant])` *(hidden)* | `void` | Returns the view-projected 2-D range of the model. |
| `Range3d([out] lowX As Double*, [out] lowY As Double*, [out] lowZ As Double*, [out] highX As Double*, [out] highY As Double*, [out] highZ As Double*, [ConfigFileName As Variant], [ConfigurationName As Variant])` *(hidden)* | `void` | Returns the view-projected 3-D range of the model. |
| `UpdateViews()` | `void` | Updates all views with the referenced model link. |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetFilesToUpdate([out] NumFiles As Long*, [in,out] FilesToUpdate As SAFEARRAY(String)*)` | `void` | Returns an array of the filenames that need to be updated in this model. |
| `ChangeSource(FullPath As String, [Member As Variant])` | `void` | Changes the link source of the model. |
| `ForceUpdateViews()` | `void` | Forces associated drawing views to update. |
