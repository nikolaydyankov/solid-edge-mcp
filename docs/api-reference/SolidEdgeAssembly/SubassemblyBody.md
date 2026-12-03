<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / SubassemblyBody

## SubassemblyBody

*dispinterface* · `{EBC9FC09-0804-45A9-92AD-52F2F0CE2CA4}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read-only | Returns the name of the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | A member of the ObjectType constant set. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `TopLevelDocument` | [AssemblyDocument*](AssemblyDocument.md) | read-only | Returns the toplevel AssemblyDocument object. |
| `Body` | `Object` | read-only |  |
| `Visible` | `Boolean` | read/write |  |
| `AssemblyBodyType` | [seAssemblyBodyTypeConstants](enums.md#seassemblybodytypeconstants) | read-only |  |
| `ThisAsAssemblyBody` | [AssemblyBody*](AssemblyBody.md) | read-only |  |
| `Reference` | [Reference*](../SolidEdgeFramework/Reference.md) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetReferenceKey([in,out] ReferenceKey As SAFEARRAY(Byte)*, [[out] KeySize As Variant*])` | `void` | Returns a reference key for the referenced object. |
| `GetMaterial([in,out] DiffuseColor As SAFEARRAY(Double)*, [in,out] AmbientColor As SAFEARRAY(Double)*, [in,out] SpecularColor As SAFEARRAY(Double)*, [in,out] EmissionColor As SAFEARRAY(Double)*, [out] Shininess As Double*, [out] Opacity As Double*)` | `void` |  |
| `GetSectionedFacetData([out] FacetDataPresence As OccurrenceSectionedFacetDataConstants*, [out] FacetCount As Long*, [in,out] Points As SAFEARRAY(Double)*, [in,out] Normals As SAFEARRAY(Double)*, [in,out] TextureCoords As SAFEARRAY(Double)*, [in,out] StyleIDs As SAFEARRAY(Long)*, [in,out] FaceIDs As SAFEARRAY(Long)*)` | `void` | Returns the facet information for the sectioned graphics against the referenced object. |
