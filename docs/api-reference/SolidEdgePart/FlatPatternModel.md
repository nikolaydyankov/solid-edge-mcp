<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FlatPatternModel

## FlatPatternModel

*dispinterface* · `{671F500A-8E11-40F2-A50F-AEB52D0A5E14}`

Flatpattern model collection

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
| `FlatPatterns` | [FlatPatterns*](FlatPatterns.md) | read-only | Returns the FlatPattern collection for the referenced Model. |
| `CutSizeViolation` | `Boolean` | read-only |  |
| `Tabs` | [Tabs*](Tabs.md) | read-only |  |
| `Etches` | [Etches*](Etches.md) | read-only | Returns the Etches collection object for the referenced Model. |
| `Blanks` | [Blanks*](Blanks.md) | read-only | Returns the Blanks collection |
| `FaceMoves` | [FaceMoves*](FaceMoves.md) | read-only | A collection of face move objects. |
| `FaceRotates` | [FaceRotates*](FaceRotates.md) | read-only | A collection of face rotate objects. |
| `ReliefPatchFeatures` | [ReliefPatchFeatures*](ReliefPatchFeatures.md) | read-only | Collection of Relief Patch Features |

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
| `GetCutSize([out] CutSizeX As Double*, [out] CutSizeY As Double*)` | `void` |  |
| `GetDesignEtchBodies([out] NumEtchBodies As Long*, [in,out] EtchBodies As SAFEARRAY(Object)*)` | `void` | Returns Etch bodies of Ordered and Sync Etches while in the Flatten enviornment. |
| `GetClosedLoops([out] NumberOfLayer1Loops As Long*, [in,out] Layer1Loops As SAFEARRAY(Object)*, [out] NumberOfLayer2Loops As Long*, [in,out] Layer2Loops As SAFEARRAY(Object)*)` | `void` | A collection of closed loop objects for each layer face of the Flat Model. |
| `UpdateCutSize()` | `void` | Adds CutSize Variables to legacy Flat Pattern Models that do not contain them. |
