<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / HatchPatternStyle

## HatchPatternStyle

*dispinterface* · `{6457BB93-1AE1-11CF-8ED0-080036062402}`

A vector pattern that is used to fill a closed boundary.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Parent` | `String` | read/write | Returns the parent object for the referenced object. |
| `Units` | `Long` | read/write | Sets and returns the units in which the line width is defined. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `DashGapCount(nDisplayIndex As Long)` | `Long` | read-only | For geometry 2d styles, returns the number of dashes and gaps in the dash definition.  For HatchPatternStyle and LinearStyle objects, returns the DashGap count. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `MasterRotation` *(hidden)* | `Double` | read/write | Sets and returns the angle of rotation for the referenced HatchPatternStyle object. |
| `MasterScale` *(hidden)* | `Double` | read/write | Sets and returns the scale of the referenced HatchPatternStyle object. |
| `SourceRotation` | `Double` | read/write | Sets and returns the angle of rotation for the referenced HatchPatternStyle object. |
| `SourceScale` | `Double` | read/write | Sets and returns the scale of the referenced HatchPatternStyle object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddHatch(dRotation As Double, dXOrigin As Double, dYOrigin As Double, dSpacing As Double, dShift As Double, nColor As Long, dWidth As Double, DashTypeName As String)` | `Long` | Creates a linear element to be used in the referenced hatch pattern. |
| `GetHatch(nDisplayIndex As Long, [out] lpdRotation As Double*, [out] lpdXOrigin As Double*, [out] lpdYOrigin As Double*, [out] lpdSpacing As Double*, [out] lpdShift As Double*, [out] lpnColor As Long*, [out] lpdWidth As Double*, [out] DashTypeName As String*)` | `void` | Returns the parameters for the referenced hatch line. |
| `SetHatch(nDisplayIndex As Long, dRotation As Double, dXOrigin As Double, dYOrigin As Double, dSpacing As Double, dShift As Double, nColor As Long, dWidth As Double, DashTypeName As String)` | `void` | Modifies one or more characteristics of an existing linear element used in a hatch pattern. |
| `RemoveHatch(nDisplayIndex As Long)` | `void` | Removes the specified hatch line from the referenced HatchPatternStyle object. |
| `SetRotation(nDisplayIndex As Long, dRotation As Double)` | `void` | Specifies a new angle of rotation for a specified linear element used in a HatchPatternStyle object. |
| `GetRotation(nDisplayIndex As Long)` | `Double` | Returns the rotation of the reference hatch line. |
| `SetOrigin(nDisplayIndex As Long, dX As Double, dY As Double)` | `void` | Redefines the offset between the lower left corner of the window and the object's origin. |
| `GetOrigin(nDisplayIndex As Long, [out] lpdX As Double*, [out] lpdY As Double*)` | `void` | Returns the origin for the referenced object. |
| `SetSpacing(nDisplayIndex As Long, dSpacing As Double)` | `void` | Specifies a new horizontal distance at which a specified linear element used in a HatchPatternStyle object is repeated. |
| `GetSpacing(nDisplayIndex As Long)` | `Double` | Returns the spacing of the specified hatch line. |
| `SetShift(nDisplayIndex As Long, dShift As Double)` | `void` | Sets the shift of the specified hatch line. |
| `GetShift(nDisplayIndex As Long)` | `Double` | Returns the shift of the specified hatch line. |
| `SetColor(nDisplayIndex As Long, nColor As Long)` | `void` | Specifies a new color for a specified linear element used in a HatchPatternStyle object. |
| `GetColor(nDisplayIndex As Long)` | `Long` | Returns the color currently applied to a specified linear element used in a HatchPatternStyle object. |
| `SetWidth(nDisplayIndex As Long, dWidth As Double)` | `void` | Sets the width of the specified hatch line. |
| `GetWidth(nDisplayIndex As Long)` | `Double` | Returns the width of the specified hatch line. |
| `SetDashType(nDisplayIndex As Long, DashTypeName As String)` | `void` | Specifies the new linear style to apply to a specified linear element used in a HatchPatternStyle object. |
| `GetDashType(nDisplayIndex As Long)` | `String` | Returns the linear style that is currently applied to a specified linear element used in a HatchPatternStyle object. |
| `SetDisplayIndex(nCurrentIndex As Long, nNewIndex As Long)` | `void` | Changes the display index number of an element. |
| `SetDashGap(nDisplayIndex As Long, nCount As Long, dDashGap As SAFEARRAY(Double)*)` | `void` | Defines the dash and gap characteristics of a linear element. |
| `GetDashGap(nDisplayIndex As Long, [out] pnCount As Long*, [out] dDashGap As SAFEARRAY(Double)*)` | `void` | Returns the dash and gap characteristics of the referenced style object. |
| `SetMasterColor(nColor As Long)` *(hidden)* | `void` | Changes the color of each hatch line in the referenced HatchPatternStyle object. |
| `SetMasterWidth(dWidth As Double)` *(hidden)* | `void` | Changes the width of each hatch line in the referenced HatchPatternStyle object. |
| `AddHatchWithOption(dRotation As Double, dXOrigin As Double, dYOrigin As Double, dSpacing As Double, dShift As Double, nColor As Long, dWidth As Double, DashTypeName As String, elementType As HatchElementType, ellipseCenterLocation As RadialHatchElementCenterLocation, dEllipseAxisRatio As Double)` | `Long` | Same as AddHatch with extra option for creating linear or radial element and center location and axis ratio if radial element |
| `GetHatchWithOption(nDisplayIndex As Long, [out] lpdRotation As Double*, [out] lpdXOrigin As Double*, [out] lpdYOrigin As Double*, [out] lpdSpacing As Double*, [out] lpdShift As Double*, [out] lpnColor As Long*, [out] lpdWidth As Double*, [out] DashTypeName As String*, [out] elementType As HatchElementType*, [out] ellipseCenterLocation As RadialHatchElementCenterLocation*, [out] dEllipseAxisRatio As Double*)` | `void` | Same as GetHatch with extra option for getting linear or radial element and center location and axis ratio if radial element |
| `SetHatchWithOption(nDisplayIndex As Long, dRotation As Double, dXOrigin As Double, dYOrigin As Double, dSpacing As Double, dShift As Double, nColor As Long, dWidth As Double, DashTypeName As String, elementType As HatchElementType, ellipseCenterLocation As RadialHatchElementCenterLocation, dEllipseAxisRatio As Double)` | `void` | Same as SetHatch with extra option for setting linear or radial element and center location and axis ratio if radial element |
| `SetElementType(nDisplayIndex As Long, elementType As HatchElementType)` | `void` | Set the element type - Linear or Radial |
| `GetElementType(nDisplayIndex As Long)` | [HatchElementType](enums.md#hatchelementtype) | Get the element type - Linear or Radial |
| `SetRadialElementCenterLocation(nDisplayIndex As Long, ellipseCenterLocation As RadialHatchElementCenterLocation)` | `void` | Set the location of ellipse center for radial elements |
| `GetRadialElementCenterLocation(nDisplayIndex As Long)` | [RadialHatchElementCenterLocation](enums.md#radialhatchelementcenterlocation) | Get the location of ellipse center for radial elements |
| `SetRadialElementAxisRatio(nDisplayIndex As Long, dEllipseAxisRatio As Double)` | `void` | Set the axis ratio of ellipse for radial elements |
| `GetRadialElementAxisRatio(nDisplayIndex As Long)` | `Double` | Get the axis ratio of ellipse for radial elements |
| `SetSourceColor(nColor As Long)` | `void` | Changes the color of each hatch line in the referenced HatchPatternStyle object. |
| `SetSourceWidth(dWidth As Double)` | `void` | Changes the width of each hatch line in the referenced HatchPatternStyle object. |
