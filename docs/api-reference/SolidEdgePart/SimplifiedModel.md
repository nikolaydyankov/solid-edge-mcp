<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / SimplifiedModel

## SimplifiedModel

*dispinterface* · `{C2001A3E-16D5-11D4-A9A5-00C04F79B2B4}`

Represents a collection of features that define a single simplified part.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `ExtrudedProtrusions` | [ExtrudedProtrusions*](ExtrudedProtrusions.md) | read-only | Returns the ExtrudedProtrusions collection object for the referenced Model. |
| `RevolvedProtrusions` | [RevolvedProtrusions*](RevolvedProtrusions.md) | read-only | Returns the RevolvedProtrusions collection object for the referenced Model. |
| `ExtrudedCutouts` | [ExtrudedCutouts*](ExtrudedCutouts.md) | read-only | Returns the ExtrudedCutouts collection object for the referenced Model. |
| `RevolvedCutouts` | [RevolvedCutouts*](RevolvedCutouts.md) | read-only | Returns the RevolvedCutouts collection object for the referenced Model. |
| `DeleteFaces` | [DeleteFaces*](DeleteFaces.md) | read-only | Represents a collection of delete face objects. |
| `DeleteRegions` | [DeleteRegions*](DeleteRegions.md) | read-only | Represents a collection of delete region objects. |
| `DeleteHoles` | [DeleteHoles*](DeleteHoles.md) | read-only | Represents a collection of delete hole objects. |
| `DeleteBlends` | [DeleteBlends*](DeleteBlends.md) | read-only | Represents a collection of delete blend objects. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Features` | [Features*](Features.md) | read-only | Returns the Features collection object for the referenced Model. |
| `Document` | `Object` | read-only | Returns the document to which the referenced object belongs. |
| `Body` | `Object` | read-only | Returns the Body object for the referenced object. |
| `HoleGeometries` | [HoleGeometries*](HoleGeometries.md) | read-only | Returns the collection of HoleGeometry objects |
| `ModelRecomputeEvents` | [ModelRecomputeEvents*](../SolidEdgeFramework/ModelRecomputeEvents.md) | read-only | Returns the ModelRecomputeEvents object for the referenced Model object. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `IsUpToDate` | `Boolean` | read-only | Finds the uptodate of the referenced Model. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `IsModelActive` | `Boolean` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `RollToFeature(Feature As Object, DisplayPart As Boolean)` | `void` | Rolls the referenced Model object back to a specified feature. |
| `Recompute([Feature As Variant])` | `void` | Recalculates the relationships among Features in the referenced Model object. |
| `SaveBody(FileName As String, [NewDocumentType As Variant], [ParasolidVersion As Variant])` | `void` | Saves the body of this model to the specified document in the specified format |
| `Update()` | `void` | Updates the referenced Model. |
| `SetStyle(Style As FaceStyle*)` | `void` | Sets the feature style. |
| `GetStyle()` | [FaceStyle*](../SolidEdgeFramework/FaceStyle.md) | Returns the feature style. |
| `MakeActive()` | `void` |  |
| `BindKeyToTopology([in,out] ReferenceKey As SAFEARRAY(Byte)*, [out] Object As Object*)` | `void` | Binds a specified reference key to a specified TopologyReference object. |
