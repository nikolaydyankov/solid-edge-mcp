<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / View

## View

*dispinterface* · `{45BAE7F1-B014-11D0-98E4-08003616CE02}`

Provides methods and properties that allow you to manipulate Solid Edge window views.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Window` | [Window*](Window.md) | read-only | Returns the Window object. |
| `DrawDC` | `Long` | read-only | Returns the Device Context into which the drawing is done. |
| `ViewEvents` | [ViewEvents*](ViewEvents.md) | read-only | Returns the ViewEvents object. |
| `DisplayEvents` | [DisplayEvents*](DisplayEvents.md) | read-only | Returns the DisplayEvents object. |
| `GLDisplayEvents` | [GLDisplayEvents*](GLDisplayEvents.md) | read-only | Returns the GLDisplayEvents object. |
| `RenderEvents` | [RenderEvents*](RenderEvents.md) | read-only | Returns the RenderEvents object. |
| `AnimationEvents` | [AnimationEvents*](AnimationEvents.md) | read-only | Returns the AnimationEvents object. |
| `DisplayEnabled` | `Boolean` | read/write | Specifies whether or not a referenced view is displayed. |
| `CullingEnabled` | `Boolean` | read/write | Specifies whether or not culling will be used in the display. |
| `StyleFallbackEnabled` | `Boolean` | read/write | Specifies whether or not style fallback will be used in the display. |
| `SharpnessLevelCount` | `Int` | read-only | Returns the maximum sharpness level of the display. |
| `SharpnessLevel` | `Int` | read/write | Sets or returns the sharpness level of the display. |
| `StereoEnabled` | `Boolean` | read/write | Enables and disables the display state of the referenced View. |
| `StereoAngle` | `Double` | read/write | Sets or returns the half-angle (specified in degrees) between the two displays of a stereoscopic display. |
| `StereoDeviation` | `Double` | read/write | Sets or returns the planar shift away from the center of the view plane necessary to distinctly focus the two displays of a stereoscopic display. |
| `GDIBufferModified` | `Boolean` | read/write | Specified whether or not the GDI buffer has been modified. |
| `ViewStyle` | `Object` | read/write | Sets or returns the view style used in this view. |
| `Style` | `String` | read/write | For collection objects, Body objects, RefPlane objects, Sketch objects, CoordinateSystem objects, CommandBarButton objects, SmartFrame2d objects, View objects, and TextCharStyle objects, Style is read-write. For all other objects, Style is read-only. |
| `RenderModeType` | [SeRenderModeType](enums.md#serendermodetype) | read/write | Sets and returns the render mode used in this view. |
| `SilhouettesEnabled` | `Boolean` | read/write | Sets and returns the flag in the referenced View object that determines whether silhouettes will be displayed in Smooth with VHL overlay render mode. |
| `SectionPlanesEnabled` | `Boolean` | read/write | Sets and returns the flag in the referenced View object that determines whether section planes will be active. |
| `MovieFrameRate` | `ULong` | read/write | The movie's frame rate (frames per second). Must be greater than 0. |
| `MovieBitRate` | `ULong` | read/write | The movie's bit rate (bits per second). Must be greater than 0. Higher values give better quality but larger file sizes. A value of 2500000 or above is recommended. |
| `MovieCodec` | `String` | read/write | The movie's recording codec. |
| `MovieQuality` | `ULong` | read/write | The movie's recording quality. Must be in the range 1 - 100. |
| `MovieTitle` | `String` | read/write | The movie's title. Not supported for .avi format movies. |
| `MovieSubTitle` | `String` | read/write | The movie's sub title. Not supported for .avi format movies. |
| `MovieCopyright` | `String` | read/write | The movie's recording codec. |
| `MovieAuthor` | `String` | read/write | The movie's author. Not supported for .avi format movies. |
| `MovieAuthorURL` | `String` | read/write | The movie author's URL. Not supported for .avi format movies. |
| `MovieDescription` | `String` | read/write | The movie's description. Not supported for .avi format movies. |
| `SharpenLevel` | [seSharpenLevelConstants](enums.md#sesharpenlevelconstants) | read/write | Sharpen level |
| `SectionPlanesOptions` | `Variant` | read/write | Section Planes Options |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Fit()` | `void` | Changes the scale of the referenced object to fit within a frame. |
| `ModelToDC([in,out] Matrix As SAFEARRAY(Double)*)` | `void` | Transforms model coordinates to Device Context coordinates. |
| `ModelToView([in,out] Matrix As SAFEARRAY(Double)*)` | `void` | Transforms model coordinates to View coordinates. |
| `ViewToGLProjection([in,out] Matrix As SAFEARRAY(Double)*)` | `void` | Transforms View coordinates to OpenGL projection coordinates. |
| `Update()` | `void` | Updates the referenced object. |
| `ShowDrawDC()` | `void` | Displays the Device Context into which the drawing is done. |
| `SwapBuffers()` | `void` | Swap drawing buffers in this view. |
| `GetCamera([out] EyeX As Double*, [out] EyeY As Double*, [out] EyeZ As Double*, [out] TargetX As Double*, [out] TargetY As Double*, [out] TargetZ As Double*, [out] UpX As Double*, [out] UpY As Double*, [out] UpZ As Double*, [out] Perspective As Boolean*, [out] ScaleOrAngle As Double*)` | `void` | Returns the settings of the camera. |
| `BeginCameraDynamics()` | `void` | Starts the dynamic effects of the camera view. |
| `SetCamera(EyeX As Double, EyeY As Double, EyeZ As Double, TargetX As Double, TargetY As Double, TargetZ As Double, UpX As Double, UpY As Double, UpZ As Double, Perspective As Boolean, ScaleOrAngle As Double)` | `void` | Specifies the settings of the camera. |
| `EndCameraDynamics()` | `void` | Ends the dynamic effects of the camera view. |
| `RotateCamera(Angle As Double, CenterX As Double, CenterY As Double, CenterZ As Double, AxisX As Double, AxisY As Double, AxisZ As Double)` | `void` | Rotates the camera Angle degrees about an axis centered at (CenterX, CenterY, CenterZ), with the axis pointing in the direction (AxisX, AxisY, AxisZ). |
| `PanCamera(dX As Int, dY As Int)` | `void` | Pans the camera view (dx, dy) pixels across the screen. |
| `ZoomCamera(__MIDL___IViewAuto0000 As Double)` | `void` | Zooms the camera view by a scale factor. |
| `OrientCamera(cmdtype As Int, X1 As Int, Y1 As Int, X2 As Int, Y2 As Int, X3 As Int, Y3 As Int)` | `void` | Orients the camera. Converts three mouse positions on the screen into one of three motions: rotate when cmdtype = 1, pan when cmdtype = 2, or zoom when cmdtype = 3. |
| `TransformModelToDC(ModelX As Double, ModelY As Double, ModelZ As Double, [out] DeviceX As Long*, [out] DeviceY As Long*)` | `void` | Converts Model coordinates to device context coordinates. |
| `TransformDCToModel(DeviceX As Long, DeviceY As Long, [out] ModelX As Double*, [out] ModelY As Double*, [out] ModelZ As Double*)` | `void` | Converts device context coordinates to model coordinates. |
| `TransformModelToView(ModelX As Double, ModelY As Double, ModelZ As Double, [out] ViewX As Double*, [out] ViewY As Double*, [out] ViewZ As Double*)` | `void` | Converts Model coordinates to View coordinates. |
| `TransformViewToModel(ViewX As Double, ViewY As Double, ViewZ As Double, [out] ModelX As Double*, [out] ModelY As Double*, [out] ModelZ As Double*)` | `void` | Converts View coordinates to Model coordinates. |
| `TransformGLProjectionToView(GLX As Double, GLY As Double, GLlZ As Double, [out] ViewX As Double*, [out] ViewY As Double*, [out] ViewZ As Double*)` | `void` | Converts OpenGL Projection coordinates to View coordinates. |
| `TransformViewToGLProjection(ViewX As Double, ViewY As Double, ViewZ As Double, [out] GLX As Double*, [out] GLY As Double*, [out] GLZ As Double*)` | `void` | Converts View coordinates to OpenGL projection coordinates. |
| `GetCounter(Type As Int, bReset As Boolean, [out] dCounter As Double*)` | `void` | Returns a counter value chosen by Type from the current view. If bReset is false, the count is cumulative. |
| `SaveAsImage(Filename As String, [Width As Variant], [Height As Variant], [AltViewStyle As Variant], [Resolution As Variant], [ColorDepth As Variant], [ImageQuality As SeImageQualityType], [Invert As Boolean])` | `void` | Saves the current view as an image. |
| `SetRenderMode(mode As Variant)` | `void` | Sets the render mode used in this view. |
| `SetDisplayDepths(dFront As Double, dBack As Double, [FrontFaceStyle As Variant*], [BackFaceStyle As Variant*], [Monument As Variant*])` | `void` | Sets in the referenced View object the definitions of the active display depths. |
| `GetDisplayDepths([out] pdFront As Double*, [out] pdBack As Double*, [[out] FrontFaceStyle As Variant*], [[out] BackFaceStyle As Variant*], [[out] Monument As Variant*])` | `void` | Gets in the referenced View object the definitions of the active display depths. |
| `SetSectionPlanes(nPlanes As Long, [Positions As Variant*], [Normals As Variant*], [FaceStyles As Variant*])` | `void` | Sets in the referenced View object the definitions of the active section planes [0 will remove all planes]. |
| `GetSectionPlanes([out] pnPlanes As Long*, [[out] Positions As Variant*], [[out] Normals As Variant*], [[out] FaceStyles As Variant*])` | `void` | Gets in the referenced View object the definitions of the active section planes. |
| `SetAttribute(Attribute As Long, AttributeData As Variant)` | `void` | Sets in the referenced View object the named attribute value. |
| `GetAttribute(Attribute As Long, [out] AttributeData As Variant*)` | `void` | Gets in the referenced View object the named attribute value. |
| `ClearRotationFocus()` | `void` | Clear view rotation focus parameters. |
| `GetRotationFocus([out] pdPointX As Double*, [out] pdPointY As Double*, [out] pdPointZ As Double*, [out] pdDirectionX As Double*, [out] pdDirectionZ As Double*, [out] pdDirectionY As Double*, [out] pdFront As Double*, [out] pdBack As Double*, [out] pdRadius As Double*, [out] puOptions As Long*)` | `void` | Get view rotation focus parameters. |
| `SetRotationPoint(dPointX As Double, dPointY As Double, dPointZ As Double)` | `void` | Set view rotation focus point. |
| `SetRotationAxis(dPointX As Double, dPointY As Double, dPointZ As Double, dDirectionX As Double, dDirectionY As Double, dDirectionZ As Double)` | `void` | Set view rotation focus axis. |
| `SetRotationFocus(dPointX As Double, dPointY As Double, dPointZ As Double, dDirectionX As Double, dDirectionZ As Double, dDirectionY As Double, dFront As Double, dBack As Double, dRadius As Double, uOptions As Long)` | `void` | Set view rotation focus parameters. |
| `Locate(lPointX As Long, lPointY As Long, lRadius As Long, [out] pdHitPointX As Double*, [out] pdHitPointY As Double*, [out] pdHitPointZ As Double*)` | `void` | Return the closest point at the specified screen location. |
| `GetModelRange([out] pdLowX As Double*, [out] pdLowY As Double*, [out] pdLowZ As Double*, [out] pdHighX As Double*, [out] pdHighY As Double*, [out] pdHighZ As Double*)` | `void` | Return the model range. |
| `OrientCameraEx(lFlags As Long, lButtons As Long, dX As Double, dY As Double, dZ As Double, dYaw As Double, dPitch As Double, dRoll As Double)` | `void` | Orients the camera. Converts three mouse positions on the screen into one of three motions: rotate when cmdtype = 1, pan when cmdtype = 2, or zoom when cmdtype = 3. |
| `GetCameraEx([out] lFlags As Long*, [out] dEyeX As Double*, [out] dEyeY As Double*, [out] dEyeZ As Double*, [out] dTargetX As Double*, [out] dTargetY As Double*, [out] dTargetZ As Double*, [out] dUpX As Double*, [out] dUpY As Double*, [out] dUpZ As Double*, [out] dNearClip As Double*, [out] dFarClip As Double*, [out] dFrameWidth As Double*, [out] dFrameHeight As Double*, [out] dFrameEyeX As Double*, [out] dFrameEyeY As Double*, [out] dFrameScale As Double*)` | `void` | Returns the settings of the camera. |
| `SetCameraEx(lFlags As Long, dEyeX As Double, dEyeY As Double, dEyeZ As Double, dTargetX As Double, dTargetY As Double, dTargetZ As Double, dUpX As Double, dUpY As Double, dUpZ As Double, dNearClip As Double, dFarClip As Double, dFrameWidth As Double, dFrameHeight As Double, dFrameEyeX As Double, dFrameEyeY As Double, dFrameScale As Double)` | `void` | Specifies the settings of the camera. |
| `SaveCurrentView(Name As Variant)` | `void` | Save current view to named view. |
| `ApplyNamedView(Name As Variant)` | `void` | Apply a named view. |
| `AreaZoomCamera(X1 As Int, Y1 As Int, X2 As Int, Y2 As Int)` | `void` | Zooms the camera view to the specified window area. |
| `CreateUserRange([out] pidUserRange As Long*)` | `void` | Creates a user range identifier. |
| `DeleteUserRange(idUserRange As Long)` | `void` | Deletes a user range by identifier. |
| `GetUserRange(idUserRange As Long, [out] pdLowX As Double*, [out] pdLowY As Double*, [out] pdLowZ As Double*, [out] pdHighX As Double*, [out] pdHighY As Double*, [out] pdHighZ As Double*)` | `void` | Gets a user range limits by identifier. |
| `SetUserRange(idUserRange As Long, dLowX As Double, dLowY As Double, dLowZ As Double, dHighX As Double, dHighY As Double, dHighZ As Double)` | `void` | Sets a user range limits by identifier. |
| `GetAvailableMovieCodecs([out] AvailableCodecs As SAFEARRAY(String)*)` | `void` | Returns a list of the available recording codecs for the current movie format. |
| `SetMovieResolution(StandardMovieResolution As seMovieStandardResolutionConstants)` | `void` | Sets a standard movie resolution. |
| `SetCustomMovieResolution(nWidth As Int, nHeight As Int)` | `void` | Sets a custom movie resolution. |
| `CreateMovieRecorder(Format As seMovieFormatConstants)` | `void` | Creates a movie recorder. |
| `DestroyMovieRecorder()` | `void` | Destroys a movie recorder if there is one. |
| `BeginMovieRecording(Filename As String)` | `void` | Starts the movie recording process. |
| `AddFrameToMovie(KeyFrame As Boolean, [out] pNewFrameCount As Int*)` | `void` | Adds a single frame to the current movie being recorded. |
| `EndMovieRecording()` | `void` | Stops the movie recording process and finishes the movie on disk. |
| `RangeZoomCamera(dLowX As Double, dLowY As Double, dLowZ As Double, dHighX As Double, dHighY As Double, dHighZ As Double)` | `void` | Zooms the camera view to the specified range coordinates |
| `UserRangeZoomCamera(idUserRange As Long)` | `void` | Zooms the camera view to the specified user range limits definition |
| `RefreshView(nOptions As Long)` | `void` | Refresh the view (with options) |
| `SetSectionPlanesParams(Options As Variant, PlaneCount As Variant, [Positions As Variant*], [Normals As Variant*], [Colors As Variant*])` | `void` | Sets in the referenced View object the definitions of the active section planes [0 will remove all planes]. |
| `GetSectionPlanesParams([out] Options As Variant*, [[out] PlaneCount As Variant*], [[out] Positions As Variant*], [[out] Normals As Variant*], [[out] Colors As Variant*])` | `void` | Gets in the referenced View object the definitions of the active section planes. |
