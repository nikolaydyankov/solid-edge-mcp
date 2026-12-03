<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Study

## Study

*dispinterface* · `{01ED826E-60CF-40F9-AE87-FDBF326C83D6}`

FEA Study

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Solve(pDocument As Object, nMeshOnly As Int)` | `void` | Solve the study. |
| `SetGeometries(arrStudyGeomeProxies As SAFEARRAY(Object)*)` | `void` | Set study geometry. |
| `GetGeometries([out] sfGeometries As SAFEARRAY(Object)*)` | `void` | Get study geometry. |
| `EditOptions(arrStudyGeomeProxies As SAFEARRAY(Object)*, dThickness As Double, dwOptions As ULong, ulNumModes As ULong, dFreqRangeLow As Double, dFreqRangeHigh As Double, utNasCmdLine As String, utNasKeywordOpts As String, dwResOptions As ULong)` | `void` | Edit Study Options. |
| `GetLoadOwner([out] pFEALoadOwenr As Object*)` | `void` | Get LoadOwner Object. |
| `GetConstraintOwner([out] pFEAConstraintOwner As Object*)` | `void` | Get Constraint Owner Object. |
| `GetConnectorOwner([out] pFEAConnectorOwner As Object*)` | `void` | Get ConnectorOwner Object |
| `GetMeshOwner([out] pFEAMeshOwner As Object*)` | `void` | Get MeshOwner Object. |
| `GetResultsOwner([out] pFEAResultsOwner As Object*)` | `void` | Get ResultsOwner Object. |
| `GetPlotsOwner([out] pFEAPlotsOwner As Object*)` | `void` | Get Active PlotsOwner Object. |
| `GetModesOwner([out] pFEAModesOwner As Object*)` | `void` | Get Active ModesOwner Object. |
| `GetOptimizationOwner([out] pFEAOptimizationOwner As Object*)` | `void` | Get Active OptimizationOwner Object. |
| `GetMode([out] pFEAMode As Object*)` | `void` | Get Active Mode Object. |
| `CreateSimulationReport(nATPRunning As Int)` | `void` |  |
| `Delete()` | `void` | Delete a particular study. |
| `SetNastranOptions(dwOptions As ULong, ulNumModes As ULong, dFreqRangeLow As Double, dFreqRangeHigh As Double, bstrNasCmdLine As String, bstrNasKeywordOpts As String)` | `void` | Set various options on NASTRAN solver. |
| `GetNastranOptions([out] dwOptions As ULong*, [out] ulNumModes As ULong*, [out] dFreqRangeLow As Double*, [out] dFreqRangeHigh As Double*, [out] bstrNasCmdLine As String*, [out] bstrNasKeywordOpts As String*)` | `void` | Get various options set on NASTRAN solver. |
| `SetResultOptions(dwResOpts As ULong)` | `void` | Set results options like stress, displacement etc on study. |
| `GetResultOptions([out] dwResOpts As ULong*)` | `void` | Get results options from study. |
| `GetNastranErrorMessage([out] bstrScratchDirLoc As String*)` | `void` | Get NASTRAN error message string. |
| `ConvertToOrdered()` | `void` | Convert a sync study to ordered. |
| `GetStudyType([out] eStudyType As FEAStudyTypeEnum_Auto*)` | `void` | Get the study type. |
| `GetMeshType([out] eMeshType As FEAMeshTypeEnum_Auto*)` | `void` | Get the mesh type. |
| `GetStudyGeomThickness([out] dThickness As Double*)` | `void` | Get the study geometry thickness value. |
| `GetStudyGeomType(pDocument As Object, arrStudyGeomeProxies As SAFEARRAY(Object)*, [out] eStudyGeomType As FEAStudyGeomTypeEnum_Auto*)` | `void` | Get the study geometry type. |
| `GetStudyName([out] strStudyName As String*)` | `void` | Get the study name. |
| `SetThermalStudyOptions(dwThrmlOptions As ULong, dEnclouserAmbientEle As Double, dConvectionExponent As Double)` | `void` | Set Thermal options like Convection Exponent, Enclosure Ambient Element etc on Heat Transfer study. |
| `GetThermalStudyOptions([out] dwThrmlOptions As ULong*, [out] dEnclouserAmbientEle As Double*, [out] dConvectionExponent As Double*)` | `void` | Get Thermal options from Heat Transfer study. |
| `ViewResults()` | `void` | View study results in the results environemnt. |
| `ShowMeshOnClose(bShowMeshOnClose As Long)` | `void` | Show mesh on closing mesh dialog. |
| `GetNumberOfProcessors([out] bUseMultiProcessors As Long*, [out] nNumOfProcessors As Int*)` | `void` | Get 'use multiple processors' option and number of processors set on the system |
| `SetNumberOfProcessors(bUseMultiProcessors As Long, nNumOfProcessors As Int)` | `void` | Set 'use multiple processors' option and number of processors on the system |
| `GetStudyStatus(eStudyStatus As StudyStatusType_Auto, [out] pvbValue As Boolean*)` | `void` | Get stats of study and other objects |
| `CreateCopy([out] ppNewStudy As Object*)` | `void` | Create copy of current study |
| `WriteFEADataToFile(eFileType As FEAFileType_Auto, utFilePath As String)` | `void` | Write FEA data to file for study |
| `AddAllComponents(pDocument As Object)` | `void` | Add all assembly components as study geometry. |
| `SetConnectorOptions(eConnectorType As FEAConnectorTypeEnum_Auto, bSingleConnPerFace As Long, dPenaltyValue As Double, dPenaltyValue_Linear As Double, MinSearchDist As Double, CoefficientStcFrct As Double, FEAIniPentrationType As FEAInitialPenetrationTypeEnum_Auto)` | `void` | Set connector options on study. |
| `EditStudyType(eStudyType As FEAStudyTypeEnum_Auto)` | `void` | Edit the study type of an existing study. |
| `SetTransientHeatTransferOptions(dTHTEndTime As Double, dTHTCalculationTimeIncrement As Double, dTHTOutputTimeIncrement As Double, bIsConstantInterval As Long)` | `void` | Sets Transient Heat Transfer Analysis Options for the study. |
| `GetTransientHeatTransferOptions([out] pdTHTEndTime As Double*, [out] pdTHTCalculationTimeIncrement As Double*, [out] pdTHTOutputTimeIncrement As Double*, [out] pbIsConstantInterval As Long*)` | `void` | Gets Transient Heat Transfer Analysis Options for the study. |
| `SaveStudyGraph(nNumNodes As Int, pdArrOfXCoordinates As SAFEARRAY(Double)*, pdArrOfYCoordinates As SAFEARRAY(Double)*, pdArrOfZCoordinates As SAFEARRAY(Double)*)` | `void` | Creates and Saves graph of input nodes in Simulation Study. |
| `SaveStudyGraphAsImage(nNumNodes As Int, pdArrOfXCoordinates As SAFEARRAY(Double)*, pdArrOfYCoordinates As SAFEARRAY(Double)*, pdArrOfZCoordinates As SAFEARRAY(Double)*, strImagePath As String)` | `void` | Creates and Saves graph of input nodes in Simulation Study and saves image of it. |
| `GetFunctionOwner([out] pFEAFunctionOwner As Object*)` | `void` | Gets Function Owner Object. |
| `SetHarmonicResponseFreqRange(dFirstFrequency As Double, dEndFrequency As Double, dFrequencyIncrement As Double)` | `void` | Sets frequency range to Harmonic Response study. |
| `GetHarmonicResponseFreqRange([out] pDFirstFrequency As Double*, [out] pDEndFrequency As Double*, [out] pDFrequencyIncrement As Double*)` | `void` | Gets frequency range from Harmonic Response study. |
| `SetHarmonicResponseFreqList(ulNumFrequecies As ULong, pDFrequencyList As SAFEARRAY(Double)*)` | `void` | Sets frequency list to Harmonic Response study. |
| `GetHarmonicResponseFreqList([out] ulNumFrequecies As ULong*, [in,out] pDFrequencyList As SAFEARRAY(Double)*)` | `void` | Gets frequency list from Harmonic Response study. |
| `SetDampingCoefficient(bUseConstantCoefficient As Long, [dConstantCoefficientValue As Double], [pDampingCoefficientFunction As Object])` | `void` | Sets Damping Coefficient to Harmonic Response study. |
| `GetDampingCoefficient([out] pBUseConstantCoefficient As Long*, [out] pDConstantCoefficientValue As Double*, [out] pDampingCoefficientFunction As Object*)` | `void` | Gets Damping Coefficient from Harmonic Response study. |
| `GetEquilibriumResults(bExportEquilibrium As Boolean, bstrPath As String, [out] pdTotalSum As SAFEARRAY(Double)*)` | `void` | Get the total summation & export the equilibrium results. |
| `UnloadResults()` | `Boolean` | Unloads the results from the study. |
| `SetGeomSuppressed(arrGeomeProxies As SAFEARRAY(Object)*, bGeomSuppress As Long)` | `void` | Suppress/Unsuppress the array of geometries in study. |
| `GetGeomSuppressed(ppGeomeProxies As Object, [out] bGeomSuppress As Long*)` | `void` | Get the state of geometry of study if suppressed/unsuppressed. |
| `SetRigidLinksOptions(dAutoRigidLinkMaxLength As Double, bFEAAutoRigidLinkOptionsForStudy As Long)` | `void` | Sets Rigid Links Options for the study. |
| `GetRigidLinksOptions([out] pdAutoRigidLinkMaxLength As Double*, [out] pbFEAAutoRigidLinkOptionsForStudy As Long*)` | `void` | Gets Rigid Links Options from the study. |
| `CreateAutoRigidLinks(arrStudyGeomeProxies As SAFEARRAY(Object)*, dAutoRigidLinkMaxLength As Double*)` | `void` | Creates Rigid Links for the study. |
| `GetAllRigidLinks([out] sfRigidLinks As SAFEARRAY(Object)*)` | `Long` | Get all Rigid Links from the study. |
| `GetRigidLinkName(pRigidLink As Object, [out] strRigidLinkName As String*)` | `void` | Get Rigid Links name for the study. |
| `SetRigidLinkName(pRigidLink As Object, strStudyName As String)` | `void` | Set Rigid Links name from the study. |
| `DeleteRigidLink(pRigidLink As Object)` | `void` | Deletes Rigid Links from the study. |
| `CreateManualRigidLink(pFramePartSource As Object, SourcepathSegmentOid As Long, bSourcePoint As Long, dRatioSource As Double, pFramePartTarget As Object, TargetpathSegmentOid As Long, bTargetPoint As Long, dRatioTarget As Double)` | `void` | Creates Manual Rigid Links for the study. |
| `CreateCopyWithMesh([out] ppNewStudy As Object*)` | `void` | Create copy of current study with mesh |
