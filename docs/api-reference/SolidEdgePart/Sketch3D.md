<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Sketch3D

## Sketch3D

*dispinterface* · `{7E7E86FC-F2CD-4543-B8FA-7AD4A98B60FA}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Visible` | `Boolean` | read/write | Specifies whether or not the referenced object is displayed to the screen. |
| `Status([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | read-only | Returns the status of the specified object. |
| `Active` | `Boolean` | read/write |  |
| `EnableRegions` | `Boolean` | read/write |  |
| `CopyDimensionsToModel` | `Boolean` | read/write |  |
| `ModelingModeType` | [ModelingModeConstants](enums.md#modelingmodeconstants) | read-only |  |
| `Sketch3DFeature` | [Sketch3DFeature*](Sketch3DFeature.md) | read-only |  |
| `Sketch3DRelations` | [Sketch3DRelations*](Sketch3DRelations.md) | read-only |  |
| `Lines3D` | [Lines3D*](Lines3D.md) | read-only |  |
| `BSplineCurves3D` | [BSplineCurves3D*](BSplineCurves3D.md) | read-only |  |
| `Ellipses3D` | [Ellipses3D*](Ellipses3D.md) | read-only |  |
| `Arcs3D` | [Arcs3D*](Arcs3D.md) | read-only |  |
| `Dimensions` | `Object` | read-only | Returns the Dimensions collection object for the referenced 3D Sketch object. |
| `Points3D` | [Points3D*](Points3D.md) | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetStatusEx([[out] Description As Variant*])` | [FeatureStatusConstants](enums.md#featurestatusconstants) | Returns the status of the specified object. |
| `Delete()` | `void` |  |
| `IncludeEdge(Edge As Object)` | `Object` |  |
| `SplitClosed3DSegment(sketch3DObject As Object, x1 As Double, y1 As Double, Z1 As Double, x2 As Double, y2 As Double, Z2 As Double, [in,out] SplitElements As SAFEARRAY(Object)*)` | `void` |  |
| `Split3DSegment(sketch3DObject As Object, x1 As Double, y1 As Double, Z1 As Double)` | `Object` |  |
| `AddEx(arrPoints As SAFEARRAY(Double)*, [in,out] arrLines As SAFEARRAY(Object)*)` | `void` |  |
| `AddRoutePath(firstKeyPointObject As Object, firstKeyPointType As Sketch3DKeypointType, secondKeyPointObject As Object, secondKeyPointType As Sketch3DKeypointType, numberOfSpacePoints As Long, arrSpacePoints As SAFEARRAY(Double)*, [in,out] arrLines As SAFEARRAY(Object)*, [dPortSegmentLength As Double], [vCoordinateSystem As Variant])` | `void` |  |
| `TrimByPoint(sketch3DObject As Object, x1 As Double, y1 As Double, Z1 As Double)` | `void` | Trim 3D Sketch Entity |
| `TrimByParam(sketch3DObject As Object, par As Double)` | `void` | Trim 3D Sketch Entity |
| `Mirror(Objects As SAFEARRAY(Object)*, RefPlane As Object, [out] ppMirroredObjetcs As SAFEARRAY(Object)*)` | `void` |  |
| `AddEquationDrivenCurve(varXEqn As Variant, varYEqn As Variant, varZEqn As Variant, varStartParameter As Variant, varEndParameter As Variant, [out] enumForEDCErrorCode As EquationDrivenCurveErrorCode*)` | [BSplineCurve3D*](BSplineCurve3D.md) | Adds Equation Driven Curve |
