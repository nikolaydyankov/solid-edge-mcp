<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / PhysicalProperties

## PhysicalProperties

*dispinterface* · `{01525383-C6B1-11CE-8BD2-08003601B7AD}`

Contains the results of physical property calculations on the referenced object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `DisplayCenterOfMass` | `Boolean` | read/write | Controls the display in the assembly of the center-of-mass graphics. |
| `DisplayCenterOfVolume` | `Boolean` | read/write | Controls the display in the assebmly of the center-of-volume graphics. |
| `DisplayPrincipalAxes` | `Boolean` | read/write | Controls the display in the assembly of the principal axes graphics. |
| `IsUpToDate` | `Boolean` | read-only | Returns and sets the status of the assembly's physical properties. |
| `UserDefinedPropertiesStatus` | `Boolean` | read/write | Controls the Writable and non writable property of the edit boxes. |
| `UpdateOnFileSaveStatus` | `Boolean` | read/write | Controls the Update operation on file save. |
| `UseQuantityOverrideMass` | `Boolean` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `WriteToFile(FileName As String)` | `void` | Creates a text file that contains the physical property information for the referenced assembly. |
| `GetAssemblyPhysicalProperties([out] Mass As Double*, [out] Volume As Double*, [out] Area As Double*, [in,out] CenterOfMass As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMoments As SAFEARRAY(Double)*, [in,out] PrincipalAxis1 As SAFEARRAY(Double)*, [in,out] PrincipalAxis2 As SAFEARRAY(Double)*, [in,out] PrincipalAxis3 As SAFEARRAY(Double)*, [in,out] PrincipalMoments As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] IsSick As Boolean*, [out] UpdateStatus As Boolean*)` | `void` | Returns the results of the last physical property calculations performed on the assembly. |
| `GetAssemblyPhysicalProperties1([out] Mass As Double*, [out] Volume As Double*, [out] Area As Double*, [in,out] CenterOfMass As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMoments As SAFEARRAY(Double)*, [in,out] PrincipalAxis1 As SAFEARRAY(Double)*, [in,out] PrincipalAxis2 As SAFEARRAY(Double)*, [in,out] PrincipalAxis3 As SAFEARRAY(Double)*, [in,out] PrincipalMoments As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] IsSick As Boolean*, [out] UpdateStatus As Boolean*, [out] OverrideMass As Double*)` | `void` |  |
| `GetSelectSetPhysicalProperties([out] Mass As Double*, [out] Volume As Double*, [out] Area As Double*, [in,out] CenterOfMass As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMoments As SAFEARRAY(Double)*, [in,out] PrincipalAxis1 As SAFEARRAY(Double)*, [in,out] PrincipalAxis2 As SAFEARRAY(Double)*, [in,out] PrincipalAxis3 As SAFEARRAY(Double)*, [in,out] PrincipalMoments As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*)` | `void` | Returns the physical property calculations for the active select set. |
| `Update()` | `void` | Updates the referenced object. |
| `GetAsmPhysicalPropsRelativeToCoordSystem(CoordinateSystem As Object, [out] Mass As Double*, [out] Volume As Double*, [out] Area As Double*, [in,out] CenterOfMass As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMoments As SAFEARRAY(Double)*, [in,out] PrincipalAxis1 As SAFEARRAY(Double)*, [in,out] PrincipalAxis2 As SAFEARRAY(Double)*, [in,out] PrincipalAxis3 As SAFEARRAY(Double)*, [in,out] PrincipalMoments As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*, [out] IsSick As Boolean*, [out] UpdateStatus As Boolean*)` | `void` | Returns the results of the last physical property calculations performed on the assembly relative to a coordinate system. |
| `GetSelectSetPhysicalPropsRelativeToCoordSystem(CoordinateSystem As Object, [out] Mass As Double*, [out] Volume As Double*, [out] Area As Double*, [in,out] CenterOfMass As SAFEARRAY(Double)*, [in,out] CenterOfVolume As SAFEARRAY(Double)*, [in,out] GlobalMoments As SAFEARRAY(Double)*, [in,out] PrincipalAxis1 As SAFEARRAY(Double)*, [in,out] PrincipalAxis2 As SAFEARRAY(Double)*, [in,out] PrincipalAxis3 As SAFEARRAY(Double)*, [in,out] PrincipalMoments As SAFEARRAY(Double)*, [in,out] RadiiOfGyration As SAFEARRAY(Double)*)` | `void` | Returns the physical property calculations for the active selection set relative to a coordinate system. |
| `SetUserDefinedAssemblyPhysicalProperties(Volume As Double*, Area As Double*, Mass As Double*, CenterOfMass As SAFEARRAY(Double)*, CenterOfVolume As SAFEARRAY(Double)*, GlobalMoments As SAFEARRAY(Double)*, PrincipalMoments As SAFEARRAY(Double)*, PrincipalAxis1 As SAFEARRAY(Double)*, PrincipalAxis2 As SAFEARRAY(Double)*, PrincipalAxis3 As SAFEARRAY(Double)*, RadiiOfGyration As SAFEARRAY(Double)*, OverrideMass As Double*)` | `void` | Sets the user defined values to the physical properties object. |
| `UpdateV2([out] ParFileNamesWithoutDensity As SAFEARRAY(String)*)` | `void` |  |
