<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / MatTable

## MatTable

*dispinterface* · `{E25441E6-A8EC-4907-B3C5-0454EE164E1D}`

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetMaterialList([out] plNumMaterials As Long*, [out] listOfMaterials As Variant*)` | `void` |  |
| `SetActiveDocument(pDocument As Object)` | `void` |  |
| `AddMaterial(bstrMatName As String, lNumProps As Long, varPropList As Variant, bstrFaceStyle As String, bstrFillStyle As String, bstrVSPlusStyle As String)` | `void` |  |
| `GetMatPropValue(bstrMatName As String, lPropIndex As MatTablePropIndex, [out] varPropValue As Variant*)` | `void` |  |
| `SetMatPropValue(bstrMatName As String, lPropIndex As MatTablePropIndex, varPropValue As Variant)` | `void` |  |
| `DeleteMaterial(bstrMatName As String)` | `void` |  |
| `ApplyMaterial(pDocument As Object, bstrMatName As String)` | `void` |  |
| `GetMatLibFileName([out] varMatLibName As Variant*)` | `void` |  |
| `WriteMatLibFileFromXML(bstrXMLFile As String, bstrMatLibName As String)` | `void` |  |
| `WriteMaterialDataToXML(bstrXMLFile As String)` | `void` |  |
| `GetPSMGaugeListFromExcel(bstrGageTableName As String, [out] plNumGages As Long*, [out] listOfGages As Variant*)` | `void` |  |
| `GetPSMGaugeInfoForDoc(pDocument As Object, [out] bstrGageName As String*, [out] bstrGageFilePath As String*, [out] iMTLUsingExcel As Int*, [out] bstrMTLGageTableName As String*, [out] iDocUsingExcel As Int*, [out] bstrDocGageTableName As String*, [out] iCountBendRadiusVals As Int*, [out] iCountBendAngleVals As Int*, [out] iCountNFVals As Int*)` | `void` |  |
| `GetDefaultGageFileName([out] strGageFileName As String*)` | `void` |  |
| `PerformGageDataValidation(strExcelFile As String, strGageTable As String, strGage As String)` | `Boolean` |  |
| `SetMaterialToGageTableAssociation(pDocument As Object, bstrMaterialName As String, bstrMaterialGageTableName As String, bAddAssociation As Boolean)` | `void` |  |
| `SetDocumentToGageTableAssociation(pDocument As Object, bstrDocGageName As String, bstrDocGageTableName As String, bUseNeutralFactorFromExcel As Boolean, bAddAssociation As Boolean)` | `void` |  |
| `UseNeutralFactorFromExcel(pDocument As Object, bUseNeutralFactorFromExcel As Boolean)` | `void` |  |
| `EditOpenGageExcelFile(bstrDocGageTableName As String)` | `void` |  |
| `GetCurrentGageName(pDocument As Object, [out] bstrGageName As String*)` | `void` |  |
| `GetCurrentMaterialName(pDocument As Object, [out] bstrMaterialName As String*)` | `void` |  |
| `GetMaterialListFromLibrary(bstrLibraryName As String, [out] plNumMaterials As Long*, [out] listOfMaterials As Variant*)` | `void` |  |
| `AddMaterialToLibrary(bstrMatName As String, bstrLibrary As String, bstrMaterialPath As String, lNumProps As Long, varPropList As Variant, bstrFaceStyle As String, bstrFillStyle As String)` | `void` |  |
| `DeleteMaterialFromLibrary(bstrMatName As String, bstrLibraryName As String)` | `void` |  |
| `GetMaterialPropValueFromLibrary(bstrMatName As String, bstrLibraryName As String, lPropIndex As MatTablePropIndex, [out] varPropValue As Variant*)` | `void` |  |
| `SetMaterialPropValueToLibrary(bstrMatName As String, bstrLibraryName As String, lPropIndex As MatTablePropIndex, varPropValue As Variant)` | `void` |  |
| `GetMaterialPropValueFromDoc(pDocument As Object, lPropIndex As MatTablePropIndex, [out] varPropValue As Variant*)` | `void` |  |
| `ApplyMaterialToDoc(pDocument As Object, bstrMatName As String, bstrLibraryName As String)` | `void` |  |
| `AddMaterialToFavorites(bstrMaterialName As String, bstrLibraryName As String)` | `void` |  |
| `GetFavoriteMaterialList([out] MaterialNames As Variant*, [out] LibraryNames As Variant*, [out] plNumMaterials As Long*)` | `void` |  |
| `GetMRUMaterialList([out] MaterialNames As Variant*, [out] LibraryNames As Variant*, [out] plNumMaterials As Long*)` | `void` |  |
| `SetMRUMaterialLimit(nNoOfMRUMtls As Int)` | `void` |  |
| `GetMRUMaterialLimit([out] nNoOfMRUMtls As Int*)` | `void` |  |
| `ClearMRUList()` | `void` |  |
| `AddCustomProperty(bstrMatName As String, bstrMatLibName As String, bstrPropName As String, ePropUnitType As UnitTypeConstants, varPropValue As Variant)` | `void` |  |
| `DeleteCustomProperty(bstrMatName As String, bstrMatLibName As String, nPropIndex As Int)` | `void` |  |
| `GetCountOfCustomProperties(bstrMatName As String, bstrMatLibName As String, [out] nNumOfCustProps As Int*)` | `void` |  |
| `GetCustomMaterialPropertyFromLibrary(bstrMatName As String, bstrMatLibName As String, nPropIndex As Int, [out] bstrPropName As String*, [out] ePropUnitType As UnitTypeConstants*, [out] varPropValue As Variant*)` | `void` |  |
| `GetCustomMaterialPropertyFromDoc(pDocument As Object, nPropIndex As Int, [out] bstrPropName As String*, [out] ePropUnitType As UnitTypeConstants*, [out] varPropValue As Variant*)` | `void` |  |
| `GetMaterialsFolderPath([out] bstrMtlFolderPath As String*)` | `void` |  |
| `GetMaterialLibraryFileList([out] MaterialLibList As Variant*, [out] plNumMaterialLibraries As Long*)` | `void` |  |
| `CreateNewMaterialLibrary(bstrLibInputName As String)` | `void` |  |
| `CreateNewDirectory(bstrLibname As String, bstrDirectoryPath As String)` | `void` |  |
| `RenameMaterial(bstrMatOldName As String, bstrLibname As String, bstrMatNewName As String)` | `void` |  |
| `RenameLibrary(bstrLibOldName As String, bstrLibNeName As String)` | `void` |  |
| `RenameDirectory(bstrDirOldName As String, bstrLibname As String, bstrDirNewName As String)` | `void` |  |
| `ExportMaterialDataToFile(bstrMaterialLibraryName As String, bstrXMLFile As String)` | `void` |  |
| `ImportMaterialDataFromFile(bstrXMLFile As String, bstrMatLibFile As String)` | `void` |  |
| `SetMaterialsFolderPath(bstrMtlFolderPath As String)` | `void` |  |
| `DeleteDirectory(bstrDirName As String, bstrLibname As String)` | `void` |  |
| `GetMaterialLibraryList([out] MaterialLibList As Variant*, [out] plNumMaterialLibraries As Long*)` | `void` |  |
| `ApplyMaterialToFile(bstrFilename As String, bstrMatName As String, bstrLibraryName As String)` | `void` | Apply Material to the File |
| `GetOODStatusofMaterialAndGage(pDoc As Object, [out] vbMaterialPropOOD As Boolean*, [out] vbGagePropOOD As Boolean*)` | `void` | Checks Out of Date Material and Gage properties in the Material Table |
| `UpdateOODMaterialAndGageProperties(pDoc As Object, vbUpdateMaterialProp As Boolean, vbUpdateGageProp As Boolean)` | `void` | Update Out of Date Material and Gage properties in the Material Table |
| `GetNeutralFactor(pDoc As Object, dBendAngle As Double, dBendRadius As Double, [out] dNeutralFactor As Double*)` | `void` | Get Neutral factor value from excel |
| `ApplyGageFromLibraryToDoc(pDocument As Object, bstrGage As String, bstrLibraryName As String)` | `void` | Apply Gage to a document from input library. |
| `ApplyGageFromGageTableToDoc(pDocument As Object, bstrGage As String, bstrGageTableName As String)` | `void` | Apply Gage to a document from Gage table excel. |
| `ApplyMaterialToInternalComponents(pDocument As Object, NumOfInternalComponents As Long, psaInternalComponents As SAFEARRAY(Object)*, bstrMatName As String, bstrLibraryName As String)` | `void` |  |
| `ApplyGageFromLibraryToInternalComponents(pDocument As Object, NumOfInternalComponents As Long, psaInternalComponents As SAFEARRAY(Object)*, bstrGage As String, bstrLibraryName As String)` | `void` |  |
| `ApplyGageFromGageTableToInternalComponents(pDocument As Object, NumOfInternalComponents As Long, psaInternalComponents As SAFEARRAY(Object)*, bstrGage As String, bstrGageTableName As String)` | `void` |  |
