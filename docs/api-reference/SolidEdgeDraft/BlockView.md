<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / BlockView

## BlockView

*dispinterface* · `{CD8078AE-BB16-41AD-8BD9-7BDDFBB37D8D}`

Represents a block view.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Lines2d` | [Lines2d*](../SolidEdgeFrameworkSupport/Lines2d.md) | read-only | Returns the Lines2d collection object for the referenced object. |
| `Circles2d` | [Circles2d*](../SolidEdgeFrameworkSupport/Circles2d.md) | read-only | Returns the Circles2d collection object for the referenced object. |
| `Arcs2d` | [Arcs2d*](../SolidEdgeFrameworkSupport/Arcs2d.md) | read-only | Returns the Arcs2d collection object for the referenced object. |
| `Ellipses2d` | [Ellipses2d*](../SolidEdgeFrameworkSupport/Ellipses2d.md) | read-only | Returns the Ellipses2d collection object for the referenced object. |
| `BsplineCurves2d` | [BSplineCurves2d*](../SolidEdgeFrameworkSupport/BSplineCurves2d.md) | read-only | Returns the BSplineCurves2d collection object for the referenced object. |
| `Points2d` | [Points2d*](../SolidEdgeFrameworkSupport/Points2d.md) | read-only | Returns the Points2d collection object for the referenced object. |
| `EllipticalArcs2d` | [EllipticalArcs2d*](../SolidEdgeFrameworkSupport/EllipticalArcs2d.md) | read-only | Returns the EllipticalArcs2d collection object for the referenced object. |
| `Curves2d` | [Curves2d*](../SolidEdgeFrameworkSupport/Curves2d.md) | read-only | Returns the Curves2d collection object for the referenced object. |
| `LineStrings2d` | [LineStrings2d*](../SolidEdgeFrameworkSupport/LineStrings2d.md) | read-only | Returns the LineStrings2d collection object for the referenced object. |
| `ComplexStrings2d` | [ComplexStrings2d*](../SolidEdgeFrameworkSupport/ComplexStrings2d.md) | read-only | Returns the ComplexStrings2d collection object for the referenced object. |
| `Boundaries2d` | [Boundaries2d*](../SolidEdgeFrameworkSupport/Boundaries2d.md) | read-only | Returns the Boundaries2d collection object for the referenced object. |
| `Dimensions` | [Dimensions*](../SolidEdgeFrameworkSupport/Dimensions.md) | read-only | Returns the Dimensions collection object for the referenced object. |
| `Leaders` | [Leaders*](../SolidEdgeFrameworkSupport/Leaders.md) | read-only | Returns the Leaders collection object for the referenced object. |
| `Balloons` | [Balloons*](../SolidEdgeFrameworkSupport/Balloons.md) | read-only | Returns the Balloons collection object for the referenced object. |
| `TextBoxes` | [TextBoxes*](../SolidEdgeFrameworkSupport/TextBoxes.md) | read-only | Returns the TextBoxes collection object for the referenced object. |
| `Relations2d` | [Relations2d*](../SolidEdgeFrameworkSupport/Relations2d.md) | read-only | Returns the Relations2d collection. |
| `SmartFrames2d` | [SmartFrames2d*](../SolidEdgeFrameworkSupport/SmartFrames2d.md) | read-only | Returns the SmartFrames2d collection. |
| `DatumFrames` | [DatumFrames*](../SolidEdgeFrameworkSupport/DatumFrames.md) | read-only | Returns the DatumFrames collection object for the referenced object. |
| `FeatureControlFrames` | [FeatureControlFrames*](../SolidEdgeFrameworkSupport/FeatureControlFrames.md) | read-only | Returns the FeatureControlFrames collection object for the referenced object. |
| `SurfaceFinishSymbols` | [SurfaceFinishSymbols*](../SolidEdgeFrameworkSupport/SurfaceFinishSymbols.md) | read-only | Returns the SurfaceFinishSymbols collection object for the referenced object. |
| `WeldSymbols` | [WeldSymbols*](../SolidEdgeFrameworkSupport/WeldSymbols.md) | read-only | Returns the WeldSymbols collection object for the referenced object. |
| `CenterMarks` | [CenterMarks*](../SolidEdgeFrameworkSupport/CenterMarks.md) | read-only | Returns the CenterMarks collection object for the referenced object. |
| `CenterLines` | [CenterLines*](../SolidEdgeFrameworkSupport/CenterLines.md) | read-only | Returns the CenterLines collection object for the referenced object. |
| `DatumTargets` | [DatumTargets*](../SolidEdgeFrameworkSupport/DatumTargets.md) | read-only | Returns the DatumTargets collection object for the referenced object. |
| `DatumPoints` | [DatumPoints*](../SolidEdgeFrameworkSupport/DatumPoints.md) | read-only | Returns the DatumPoints collection object for the referenced object. |
| `CornerAnnotations` | [CornerAnnotations*](../SolidEdgeFrameworkSupport/CornerAnnotations.md) | read-only | Returns the CornerAnnotations collection object for the referenced object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `BoltHoleCircles` | [BoltHoleCircles*](../SolidEdgeFrameworkSupport/BoltHoleCircles.md) | read-only | Returns the BoltHoleCircles collection object for the referenced object. |
| `Connectors` | [Connectors*](../SolidEdgeFrameworkSupport/Connectors.md) | read-only |  |
| `DrawingViews` | [DrawingViews*](DrawingViews.md) | read-only | Returns the DrawingViews collection. |
| `BlockOccurrences` | [BlockOccurrences*](BlockOccurrences.md) | read-only | Returns the BlockOccurrences collection. |
| `BlockLabels` | [BlockLabels*](BlockLabels.md) | read-only | Returns the collection of block labels for the block view |
| `Images2d` | [Images2d*](../SolidEdgeFrameworkSupport/Images2d.md) | read-only | Returns the Images2d collection. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `SetOrigin(x As Double, y As Double)` | `void` | Set the origin position of the block view. |
| `GetOrigin([out] x As Double*, [out] y As Double*)` | `void` | Get the origin position of the block view. |
| `ReplaceGraphics([DeleteSelectedGraphics As Variant])` | `void` | Replace block view contents with the contents in the select set. |
| `UpdatePreview()` | `void` | Updates the block preview after edit of a block. |
