<!-- PFCOM (StdParts\PFCOM.tlb) -->
[PFCOM](README.md) / _PFCOM

## _PFCOM

*dispinterface* · hidden · `{707D92A8-6F84-3574-95F8-7693073B4C2F}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `ToString` | `String` | read-only |  |
| `TargetPlatform` | `String` | read-only |  |
| `DBServer` | `String` | read-only |  |
| `DBName` | `String` | read-only |  |
| `DBType` | `String` | read-only |  |
| `SMAPFolder` | `String` | read/write |  |
| `WorkingFolder` | `String` | read/write |  |
| `StandardFolder` | `String` | read/write |  |
| `StandardPartsVersioningSubFolder` | `String` | read-only |  |
| `ParentPartsSubfolder` | `String` | read-only |  |
| `PreviewsSubfolder` | `String` | read-only |  |
| `CategoryDescriptionFolder` | `String` | read/write |  |
| `Prefix` | `String` | read/write |  |
| `Suffix` | `String` | read/write |  |
| `UseIdenticalParts` | `Boolean` | read/write |  |
| `EmbedObjectInDraft` | `Boolean` | read/write |  |
| `UseCategoryDescription` | `Boolean` | read/write |  |
| `CopyToWorkingFolder` | `Boolean` | read/write |  |
| `AccessCopyToWorkingFolder` | `Boolean` | read/write |  |
| `UseAssemblyAsWorkingFolder` | `Boolean` | read/write |  |
| `AccessUseAssemblyAsWorkingFolder` | `Boolean` | read/write |  |
| `PropertyForStoringPartName` | `Long` | read-only |  |
| `CreatingOfFolders` | `Boolean` | read/write |  |
| `VersionOfStandardParts` | `String` | read/write |  |
| `ReadOnlyAfterGenerate` | `Boolean` | read/write |  |
| `PFFilter` | `SAFEARRAY(String)` | read/write |  |
| `LastError` | `Long` | read-only |  |
| `LastErrorDescription` | `String` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Equals(obj As Variant)` | `Boolean` |  |
| `GetHashCode()` | `Long` |  |
| `GetType()` | `_Type*` |  |
| `Dispose()` | `void` |  |
| `Init(createDatabase As Boolean)` | `Boolean` |  |
| `SaveSettings([ToRegistryOnly As Boolean = False])` | `Long` |  |
| `LoadSettings([SMAPFolder As String = ''])` | `Long` |  |
| `SelectPart([filePath As String = ''], [bIgnoreVBLLicense As Boolean = False])` | `Long` |  |
| `SelectPart_2(partID As Long, [bIgnoreVBLLicense As Boolean = False])` | `Long` |  |
| `GeneratePart(partID As Long, CADVisible As Boolean, [in,out] cad As IUnknown*, [DisplayPropertyDialog As Boolean = False])` | `String` |  |
| `GenerateParts(partIDs As SAFEARRAY(Long), [in,out] cad As IUnknown*, [CADVisible As Boolean = True], [DisplayPropertyDialog As Boolean = False])` | `SAFEARRAY(String)` |  |
| `GetLicense(partID As Long)` | [LICENSE_RESULT](enums.md#license_result) |  |
| `Start()` | `void` |  |
| `Close()` | `void` |  |
| `SelectParts(partGuid As String, parentWindow As LongLong)` | `SAFEARRAY(String)` |  |
| `GetDocByGUID(guidArr As SAFEARRAY(String), cats As SAFEARRAY(String), SortBy As Long)` | `SAFEARRAY(String)` |  |
| `GetAllProperties()` | `SAFEARRAY(String)` |  |
| `GetDocByID(id As Long)` | `SAFEARRAY(String)` |  |
| `FindOriginDoc(filePath As String)` | `SAFEARRAY(String)` |  |
| `GetDocPropsByID(id As Long)` | `SAFEARRAY(String)` |  |
| `GetTeamCenterID(path As String, [in,out] ItemID As String*, [in,out] RevID As String*, [in,out] ItemName As String*)` | [TC_RESULT](enums.md#tc_result) |  |
| `IsStandardPart(FullFilePath As String)` | [SP_RESULT](enums.md#sp_result) |  |
| `AssignCharGUID(names As SAFEARRAY(String), langs As SAFEARRAY(Int), nPropClass As Long, nUnitClass As Long, [in,out] guidChar As String*)` | `Boolean` |  |
| `AssignCatGUID(names As SAFEARRAY(String), langs As SAFEARRAY(Int), guidChar As SAFEARRAY(String), partVer As Long, [in,out] guidCat As String*)` | `Boolean` |  |
| `AssignPartGUID(guidCat As String, partVer As Long, [in,out] guidPart As String*)` | `Boolean` |  |
| `AssignPropGUID(strName As String, nPropClass As Long, [in,out] guidCustom As String*)` | `Boolean` |  |
| `createDatabase(DBServer As String, DBName As String)` | `Boolean` |  |
| `FinishRegisterFile(localPath As String)` | `void` |  |
| `RegisterFile(localPath As String, variant As GUID)` | `Boolean` |  |
| `UnRegisterFile(guid As GUID)` | `Boolean` |  |
| `SelectFromAppDB(SQL As String)` | `SAFEARRAY(Variant)` |  |
