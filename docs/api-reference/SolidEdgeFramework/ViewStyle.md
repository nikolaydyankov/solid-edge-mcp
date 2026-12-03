<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ViewStyle

## ViewStyle

*dispinterface* · `{CEED3412-D723-11CE-8173-08003601E504}`

Contains a collection of properties that control view rendering.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `StyleName` | `String` | read/write | Sets and returns the name of the style that is applied to the referenced object. |
| `Parent` | `String` | read/write | Returns the parent object for the referenced object. |
| `RenderMode` | `Long` | read/write |  |
| `AllowOverrides` | `Int` | read/write | Specifies whether or not overrides can be applied to the referenced ViewStyle object. |
| `AntialiasWireframe` | `Int` | read/write |  |
| `AntialiasSurface` | `Int` | read/write |  |
| `DepthFading` | `Int` | read/write |  |
| `Perspective` | `Int` | read/write |  |
| `FocalLength` | `Long` | read/write |  |
| `NumLights` | `Long` | read-only |  |
| `AmbientColor` | `Long` | read/write | Sets and returns the ambient color for the referenced ViewStyle object. |
| `AmbientIntensity` | `Single` | read/write | Sets and returns the intensity of the ambient color for the referenced ViewStyle object. |
| `AmbientRed` | `Single` | read/write | Sets and returns the red component of the ambient color. |
| `AmbientGreen` | `Single` | read/write | Sets and returns the green component of the ambient color. |
| `AmbientBlue` | `Single` | read/write | Sets and returns the blue component of the ambient color. |
| `HiddenLineMode` | `Long` | read/write |  |
| `DimPercentage` | `Single` | read/write |  |
| `IsBackgroundImageDisplayed` | `Int` | read-only |  |
| `RenderModeType` | [SeRenderModeType](enums.md#serendermodetype) | read/write | Sets and returns the render mode used in the referenced ViewStyle object. |
| `SilhouettesEnabled` | `Boolean` | read/write | Sets and returns the flag in the referenced ViewStyle object that determines whether silhouettes will be displayed in Smooth with VHL overlay render mode. |
| `StyleID` | `Long` | read-only | Returns the ID number of the referenced style object. |
| `BackgroundType` | [SeBackgroundType](enums.md#sebackgroundtype) | read/write | Sets and returns the type of background used in the referenced ViewStyle object. |
| `BackgroundImageFile` | `String` | read/write | Sets and returns the background image file used in the referenced ViewStyle object. |
| `SkyboxType` | [SeSkyboxType](enums.md#seskyboxtype) | read/write | Sets and returns the type of skybox used in the referenced ViewStyle object. |
| `BackgroundMirrorX` | `Long` | read/write |  |
| `BackgroundMirrorY` | `Long` | read/write |  |
| `Textures` | `Long` | read/write |  |
| `Reflections` | `Long` | read/write |  |
| `Bumpmaps` | `Long` | read/write |  |
| `FloorReflection` | `Long` | read/write |  |
| `CastShadows` | `Long` | read/write |  |
| `DropShadow` | `Long` | read/write |  |
| `AntialiasLevel` | [SeAntiAliasLevel](enums.md#seantialiaslevel) | read/write |  |
| `Silhouettes` | `Long` | read/write |  |
| `HiddenLines` | [SeHiddenLineMode](enums.md#sehiddenlinemode) | read/write |  |
| `HighQuality` | `Long` | read/write |  |
| `AmbientShadows` | `Long` | read/write |  |
| `FloorShadow` | `Long` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `BeginPropertyBuffer()` | `void` |  |
| `FlushPropertyBuffer()` | `void` | Flushes the property buffer for the referenced FaceStyle or ViewStyle object. |
| `AddLight(fRed As Single, fGreen As Single, fBlue As Single, fTheta As Single, fPhi As Single, [out] pnLight As Long*)` | `void` | Adds a light to the referenced ViewStyle object. |
| `DeleteLight(nLight As Long)` | `void` | Deletes a light from the referenced ViewStyle object. |
| `GetLight(nLight As Long, [out] pfRed As Single*, [out] pfGreen As Single*, [out] pfBlue As Single*, [out] pfTheta As Single*, [out] pfPhi As Single*)` | `void` | Returns the parameters of a specified light for the referenced ViewStyle object. |
| `SetLight(nLight As Long, fRed As Single, fGreen As Single, fBlue As Single, fTheta As Single, fPhi As Single)` | `void` | Sets the parameters of a specified light for the referenced ViewStyle object. |
| `GetLightColor(nLight As Long, [out] plLightColor As Long*)` | `void` | Returns the color of a specified light for the referenced ViewStyle object. |
| `SetLightColor(nLight As Long, lLightColor As Long)` | `void` | Sets the color of a specified light for the referenced ViewStyle object. |
| `GetLightIntensity(nLight As Long, [out] pfIntensity As Single*)` | `void` | Returns the intensity of a specified light for the referenced ViewStyle object. |
| `SetLightIntensity(nLight As Long, fIntensity As Single)` | `void` | Sets the intensity of a specified light for the referenced ViewStyle object. |
| `GetLightTheta(nLight As Long, [out] pfTheta As Single*)` | `void` | Returns the angle of the sweep in a spherical coordinate system of a specified light relative to the target for the referenced ViewStyle object. |
| `SetLightTheta(nLight As Long, fTheta As Single)` | `void` | Sets the angle of the sweep in a spherical coordinate system of a specified light relative to the target for the referenced ViewStyle object. |
| `GetLightPhi(nLight As Long, [out] pfPhi As Single*)` | `void` | Returns the angle of the rotation in a spherical coordinate system of a specified light relative to the target for the referenced ViewStyle object. |
| `SetLightPhi(nLight As Long, fPhi As Single)` | `void` | Sets the angle of the rotation in a spherical coordinate system of a specified light relative to the target for the referenced ViewStyle object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `GetAnalysisParameters([out] peState As SeAnalysisStateType*, [[out] peMode As SeAnalysisModeType*], [[out] pQualityScale As Variant*], [[out] pArg1 As Variant*], [[out] pArg2 As Variant*], [[out] pArg3 As Variant*], [[out] pArg4 As Variant*])` | `void` | Returns the analysis parameters of the referenced ViewStyle object. |
| `SetAnalysisParameters(eState As SeAnalysisStateType, [eMode As SeAnalysisModeType], [QualityScale As Variant], [Arg1 As Variant], [Arg2 As Variant], [Arg3 As Variant], [Arg4 As Variant])` | `void` | Sets the analysis parameters of the referenced ViewStyle object. |
| `SetSkyboxSkyFile(sFilename As String)` | `void` | Sets the name of the sky file used to define the skybox in the referenced ViewStyle object. |
| `SetSkyboxSideFilename(nSide As Int, sFilename As String)` | `void` | Sets the file name of the image used on one side of the skybox in the referenced ViewStyle object. |
| `GetSkyboxSideFilename(nSide As Int)` | `String` | Returns the file name of the image used on one side of the skybox in the referenced ViewStyle object. |
| `SkyboxClear(nSide As Int)` | `void` | Clears the image from one side of the skybox in the referenced ViewStyle object. |
| `SkyboxClearAll()` | `void` | Clears the images from all sides of the skybox in the referenced ViewStyle object. |
| `GetSkyboxOrientation([out] pfxDirection As Single*, [out] pfyDirection As Single*, [out] pfzDirection As Single*, [out] pfxUp As Single*, [out] pfyUp As Single*, [out] pfzUp As Single*, [out] pfFieldOfView As Single*)` | `void` | Returns the orientation of the skybox used in the referenced ViewStyle object. |
| `SetSkyboxOrientation(fxDirection As Single, fyDirection As Single, fzDirection As Single, fxUp As Single, fyUp As Single, fzUp As Single, fFieldOfView As Single)` | `void` | Sets the orientation of the skybox used in the referenced ViewStyle object. |
| `SetGradientBackground(eType As SeGradientType, crColor1 As Long, crColor2 As Long, [SpotCenterX As Variant], [SpotCenterY As Variant])` | `void` |  |
| `GetGradientBackground([out] peType As SeGradientType*, [out] pcrColor1 As Long*, [out] pcrColor2 As Long*, [[out] pSpotCenterX As Variant*], [[out] pSpotCenterY As Variant*])` | `void` |  |
| `SetGradientColor(nColor As Int, crColor As Long)` | `void` |  |
| `GetGradientColor(nColor As Int)` | `Long` |  |
| `ResetSkyboxOrientation()` | `void` |  |
| `DeleteSkybox()` | `void` |  |
| `GetLightFlags(nLight As Long, [out] pnFlags As Long*)` | `void` |  |
| `SetLightFlags(nLight As Long, nFlags As Long)` | `void` |  |
