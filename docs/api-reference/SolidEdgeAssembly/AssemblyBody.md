<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyBody

## AssemblyBody

*dispinterface* · `{5566EAEF-DB58-467B-A937-94A2AB85C1B5}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read-only | Returns the name of the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | A member of the ObjectType constant set. |
| `Visible` | `Boolean` | read/write | Controls the display of the referenced object. |
| `Style` | `String` | read/write | Returns the style for the referenced object. |
| `FaceStyle` | `Object` | read/write | Sets and returns the FaceStyle object for the referenced occurrence. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `TopLevelDocument` | [AssemblyDocument*](AssemblyDocument.md) | read-only | Returns the toplevel AssemblyDocument object. |
| `Body` | `Object` | read-only |  |
| `AssemblyBodyType` | [seAssemblyBodyTypeConstants](enums.md#seassemblybodytypeconstants) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetReferenceKey([in,out] ReferenceKey As SAFEARRAY(Byte)*, [[out] KeySize As Variant*])` | `void` | Returns a reference key for the referenced object. |
| `GetFaceStyle2(vbHonourPrefs As Boolean)` | `Object` |  |
| `Mirror(pPlane As Object)` | `void` |  |
| `GetSectionedFacetData([out] FacetDataPresence As OccurrenceSectionedFacetDataConstants*, [out] FacetCount As Long*, [in,out] Points As SAFEARRAY(Double)*, [in,out] Normals As SAFEARRAY(Double)*, [in,out] TextureCoords As SAFEARRAY(Double)*, [in,out] StyleIDs As SAFEARRAY(Long)*, [in,out] FaceIDs As SAFEARRAY(Long)*)` | `void` | Returns the facet information for the sectioned graphics against the referenced object. |
