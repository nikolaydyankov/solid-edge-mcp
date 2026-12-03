<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / ModelMember

## ModelMember

*dispinterface* · `{F4E15A14-163D-11D4-AB46-00C04F72E275}`

A part or assembly model member in the DrawingView.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `ImmediateParent` | [ModelMember*](ModelMember.md) | read-only | Returns the immediate parent for the referenced object. |
| `FileName` | `String` | read-only | Returns the file name for the referenced object. |
| `DisplayType` | [ModelMemberDisplayTypeConstants](enums.md#modelmemberdisplaytypeconstants) | read/write | Specifies the display type for the ModelMember. |
| `Type` *(hidden)* | [ModelMemberTypeConstants](enums.md#modelmembertypeconstants) | read-only | Specifies the type for the ModelMember. |
| `ComponentType` | [ModelMemberComponentTypeConstants](enums.md#modelmembercomponenttypeconstants) | read-only | Returns the component type for the ModelMember. |
| `ShowHiddenEdges` | `Boolean` | read/write | Specifies whether hidden edges are to be displayed. |
| `ShowTangentEdges` | `Boolean` | read/write | Specifies whether tangent edges are to be displayed. |
| `ShowSectionHatch` | `Boolean` | read/write | Specifies whether section hatches are to be displayed. |
| `VisibleEdgeStyleName` | `String` | read/write | Sets and returns the name of the visible edge style that is applied to the referenced object. |
| `HiddenEdgeStyleName` | `String` | read/write | Sets and returns the name of the hidden edge style that is applied to the referenced object. |
| `TangentEdgeStyleName` | `String` | read/write | Sets and returns the name of the tangent edge style that is applied to the referenced object. |
| `ModelMembers` | [ModelMembers*](ModelMembers.md) | read-only | Returns the ModelMember collection of the ModelMember. |
| `GraphicMembers` | [GraphicMembers*](GraphicMembers.md) | read-only | Returns the GraphicMember collection of the ModelMember. |
| `DVLines2d` | [DVLines2d*](DVLines2d.md) | read-only | Returns the DVLine2d collection of the ModelMember. |
| `DVArcs2d` | [DVArcs2d*](DVArcs2d.md) | read-only | Returns the DVArc2d collection of the ModelMember. |
| `DVBSplineCurves2d` | [DVBSplineCurves2d*](DVBSplineCurves2d.md) | read-only | Returns the DVBSplineCurve2d collection of the ModelMember. |
| `DVCircles2d` | [DVCircles2d*](DVCircles2d.md) | read-only | Returns the DVCircle2d collection of the ModelMember. |
| `DVEllipses2d` | [DVEllipses2d*](DVEllipses2d.md) | read-only | Returns the DVEllipse2d collection of the ModelMember. |
| `DVLineStrings2d` | [DVLineStrings2d*](DVLineStrings2d.md) | read-only | Returns the DVLineString2d collection of the ModelMember. |
| `DVEllipticalArcs2d` | [DVEllipticalArcs2d*](DVEllipticalArcs2d.md) | read-only | Returns the DVEllipticalArc2d collection of the ModelMember. |
| `DVPoints2d` | [DVPoints2d*](DVPoints2d.md) | read-only | Returns the DVPoint2d collection of the ModelMember. |
| `IsSimplified` | `Boolean` | read-only | Returns True if the ModelMember represents a simplified part. |
| `IsFlat` | `Boolean` | read-only | Returns True if the ModelMember represents a flat sheet metal part. |
| `RoadMap` *(hidden)* | `String` | read-only | RoadMap method for ModelMember object. |
| `DisplayAsReference` | `Boolean` | read/write | Displays the specified parts as reference parts. |
| `ComponentName` | `String` | read-only |  |
| `ShowEdgesHiddenByOtherParts` | `Boolean` | read/write |  |
| `ShowEdgesHiddenTangentEdgesSelfHidden` | `Boolean` | read/write | Specifies whether tangent edges that are hidden should be displayed. This setting can be set to TRUE only if ShowHiddenEdges is set to TRUE. |
| `ShowEdgesHiddenTangentEdgesHiddenByOtherParts` | `Boolean` | read/write | Specifies whether tangent edges that are hidden should be displayed. This setting can be set to TRUE only if ShowEdgesHiddenByOtherParts is set to TRUE. |
| `ModelNode` | [ModelNode*](ModelNode.md) | read-only | Returns the corresponding ModelNode object. |
| `ShowFill` | `Boolean` | read/write | Specifies whether or not the fill will be shown on sectioned parts. |
| `FillStyleName` | `String` | read/write | Specifies the style used for the fill on sectioned parts. |
| `DeriveFillStyleFromPart` | `Boolean` | read/write | Specifies whether or not the fill style should be derived from the underlying part. |
| `DVBoundaries2d` | [SectionBoundaries2d*](SectionBoundaries2d.md) | read-only | Returns the drawing view hatch boundaries collection. |
| `HatchSpacing` | `Double` | read/write | Sets and returns the hatch spacing that is applied to the selected parts. This value is always in millimeters. |
| `HatchAngle` | `Double` | read/write | Sets and returns the hatch angle that is applied to the selected parts. This value is always in radians. |
| `IsPrimaryAlternatePosition` | `Boolean` | read-only | Specifies whether or not this ModelMember represents the primary position of an alternate position assembly. |
| `IsAlternatePosition` | `Boolean` | read-only | Specifies whether or not this ModelMember represents an alternate position of an alternate position assembly.. |
| `AlternatePositionMemberName` | `String` | read-only | Returns the name of the alternate position assembly member that this ModelMember represents. |
| `CutHardware` | `Boolean` | read/write |  |
| `DisplaySection` | `Boolean` | read/write |  |
| `DisplayPart` | `Boolean` | read/write |  |
| `DeriveDisplayAsReferenceFromAsm` | `Boolean` | read/write | Gets or Sets the Derive Display as Reference from Assembly option. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetRange2d([out] XMin As Double*, [out] YMin As Double*, [out] XMax As Double*, [out] YMax As Double*)` | `void` | Returns the 2d range. |
| `GetRange3d([out] XMin As Double*, [out] YMin As Double*, [out] ZMin As Double*, [out] XMax As Double*, [out] YMax As Double*, [out] ZMax As Double*)` | `void` | Returns the 3d range. |
