<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / Documents

## Documents

*dispinterface* · `{290D47B0-F718-11CD-8B57-080036181E02}`

A collection of Document objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | [Application*](Application.md) | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `TemplatePath` | `String` | read-only | Returns the path to the user's template files. |
| `AutoCadConfigFile` | `String` | read/write |  |
| `TemplateManager` | [TemplateManager*](TemplateManager.md) | read-only | Returns the TemplateManager object, which is used to manage template documents and template lists |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Close()` | `void` | Closes the referenced object. |
| `Add([ProgID As Variant], [TemplateDoc As Variant])` | `Object` | Adds an occurrence of the referenced object. |
| `Item(Index As Variant)` | `Object` | The items in a collection. |
| `Open(Filename As String, [DocRelationAutoServer As Variant], [AltPath As Variant], [RecognizeFeaturesIfPartTemplate As Variant], [RevisionRuleOption As Variant], [StopFileOpenIfRevisionRuleNotApplicable As Variant])` | `Object` | Opens a specified document. |
| `OpenWithTemplate(Filename As String, Template As String, [RecognizeFeaturesIfPartTemplate As Variant])` | `Object` | Opens a specified document with a specified template. |
| `SetForeignFileConfigValue(DocumentProgID As String, Filename As String, SectionName As String, Name As String, Value As String)` | `void` |  |
| `GetForeignFileConfigValue(DocumentProgID As String, Filename As String, SectionName As String, Name As String)` | `String` |  |
| `CloseDocument(Filename As String, [SaveChanges As Variant], [SaveAsFileName As Variant], [RouteWorkbook As Variant], [DoIdle As Variant])` | `void` | Closes the referenced object. |
| `OpenWithFileOpenDialog([Filename As Variant], [DialogTitle As Variant], [Flags As Variant])` | `Object` | Opens a specified document using the file open dialog user interface. |
