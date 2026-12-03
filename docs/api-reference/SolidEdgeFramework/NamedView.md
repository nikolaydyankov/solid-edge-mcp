<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / NamedView

## NamedView

*dispinterface* · `{F53E5BEC-5E2A-4570-BC6E-AED209928FF7}`

A Named View objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Get/Set the NamedView name |
| `Description` | `String` | read/write | Get/Set the NamedView description |
| `IncludeIn3dPdfPublish` | `Boolean` | read/write | Set and Get whether or not to include the NamedView in 3D PDF Publish |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetCamera([out] EyeX As Double*, [out] EyeY As Double*, [out] EyeZ As Double*, [out] TargetX As Double*, [out] TargetY As Double*, [out] TargetZ As Double*, [out] UpX As Double*, [out] UpY As Double*, [out] UpZ As Double*, [out] Perspective As Boolean*, [out] ScaleOrAngle As Double*)` | `void` | Get the NamedView camera |
| `SetCamera(EyeX As Double, EyeY As Double, EyeZ As Double, TargetX As Double, TargetY As Double, TargetZ As Double, UpX As Double, UpY As Double, UpZ As Double, Perspective As Boolean, ScaleOrAngle As Double)` | `void` | Set the NamedView camera |
| `GetCameraEx([out] plFlags As Long*, [out] pdEyeX As Double*, [out] pdEyeY As Double*, [out] pdEyeZ As Double*, [out] pdTargetX As Double*, [out] pdTargetY As Double*, [out] pdTargetZ As Double*, [out] pdUpX As Double*, [out] pdUpY As Double*, [out] pdUpZ As Double*, [out] pdNearClip As Double*, [out] pdFarClip As Double*, [out] pdFrameWidth As Double*, [out] pdFrameHeight As Double*, [out] pdFrameEyeX As Double*, [out] pdFrameEyeY As Double*, [out] pdFrameScale As Double*)` | `void` | Get the NamedView camera |
| `SetCameraEx(lFlags As Long, dEyeX As Double, dEyeY As Double, dEyeZ As Double, dTargetX As Double, dTargetY As Double, dTargetZ As Double, dUpX As Double, dUpY As Double, dUpZ As Double, dNearClip As Double, dFarClip As Double, dFrameWidth As Double, dFrameHeight As Double, dFrameEyeX As Double, dFrameEyeY As Double, dFrameScale As Double)` | `void` | Set the NamedView camera |
