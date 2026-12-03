<!-- StdParts (StdParts\StdParts.tlb) -->
[StdParts](README.md) / IPFCOM

## IPFCOM

*dispinterface* · `{A366B2D9-FD34-49CB-AF2F-C43E545AAF03}`

IPFCOM Interface

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `PFFilter` | `SAFEARRAY(String)` | read/write | property PFFilter |
| `DBName` | `String` | read-only | property DBName |
| `DBType` | `String` | read-only | property DBType |
| `SMAPFolder` | `String` | read/write | property SMAPFolder |
| `WorkingFolder` | `String` | read/write | property WorkingFolder |
| `StandardFolder` | `String` | read/write | property StandardFolder |
| `Prefix` | `String` | read/write | property Prefix |
| `Suffix` | `String` | read/write | property Suffix |
| `CategoryDescriptionFolder` | `String` | read/write | property CategoryDescriptionFolder |
| `StandardPartsVersioningSubFolder` | `String` | read-only | property StandardPartsVersioningSubFolder |
| `ParentPartsSubfolder` | `String` | read-only | property ParentPartsSubfolder |
| `PreviewsSubfolder` | `String` | read-only | property PreviewsSubfolder |
| `UseIdenticalParts` | `Boolean` | read/write | property UseIdenticalParts |
| `EmbedObjectInDraft` | `Boolean` | read/write | property EmbedObjectInDraft |
| `UseCategoryDescription` | `Boolean` | read/write | property UseCategoryDescription |
| `CopyToWorkingFolder` | `Boolean` | read/write | property CopyToWorkingFolder |
| `AccessCopyToWorkingFolder` | `Boolean` | read/write | property AccessCopyToWorkingFolder |
| `PropertyForStoringPartName` | `Long` | read-only | property PropertyForStoringPartName |
| `CreatingOfFolders` | `Boolean` | read/write | property CreatingOfFolders |
| `VersionOfStandardParts` | `String` | read/write | property VersionOfStandardParts |
| `ReadOnlyAfterGenerate` | `Boolean` | read/write | property ReadOnlyAfterGenerate |
| `LastError` | `Long` | read-only | property LastError |
| `LastErrorDescription` | `String` | read-only | property LastErrorDescription |
| `DBServer` | `String` | read-only | property DBServer |
| `UseAssemblyAsWorkingFolder` | `Boolean` | read/write | property UseAssemblyAsWorkingFolder |
| `AccessUseAssemblyAsWorkingFolder` | `Boolean` | read/write | property AccessUseAssemblyAsWorkingFolder |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Init(createDatabase As Boolean)` | `Boolean` | method Init |
| `SelectPart(filePath As String)` | `Long` | method SelectPart |
| `Dispose()` | `void` | method Dispose |
| `GeneratePart(partID As Long, CADVisible As Boolean, [in,out] cad As IUnknown*)` | `String` | method GeneratePart |
| `GenerateParts(partIDs As SAFEARRAY(Long), [in,out] cad As IUnknown*, CADVisible As Boolean)` | `SAFEARRAY(String)` | method GenerateParts |
| `Start()` | `void` | method Start |
| `Close()` | `void` | method Close |
| `SaveSettings(ToRegistryOnly As Boolean)` | `Long` | method SaveSettings |
| `LoadSettings(SMAPFolder As String)` | `Long` | method LoadSettings |
| `GetDocByGUID(guidArr As SAFEARRAY(String), cats As SAFEARRAY(String), SortBy As Long)` | `SAFEARRAY(String)` | method GetDocByGUID |
| `GetDocByID(id As Long)` | `SAFEARRAY(String)` | method GetDocByID |
| `GetLicense(partID As Long)` | `Long` | method GetLicense |
| `GetTeamCenterID(path As String, [out] ItemID As String*, [out] RevID As String*, [out] ItemName As String*)` | `Long` | method GetTeamCenterID |
| `IsStandardPart(FullFilePath As String)` | `Long` | method IsStandardPart |
| `GetDocPropsByID(id As Long)` | `SAFEARRAY(String)` | method GetDocPropsByID |
| `SelectFromAppDB(SQL As String)` | `SAFEARRAY(Variant)` | method SelectFromAppDB |
| `SelectPartByID(partID As Long)` | `Long` | method SelectPartByID |
| `FindOriginDoc(filePath As String)` | `SAFEARRAY(String)` | method FindOriginDoc |
