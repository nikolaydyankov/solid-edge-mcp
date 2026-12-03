<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / BrokenOutSectionProfile

## BrokenOutSectionProfile

*dispinterface* · `{481E02B1-F278-4EB9-BFC6-7200A1E5A1AD}`

Broken Out Section Profile

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Layer` | `String` | read/write | Sets and returns the named layer on which the referenced object resides. |
| `Profile` | [DraftProfile*](DraftProfile.md) | read-only | Returns the profile associated with the parent object. |
| `TargetView` | [DrawingView*](DrawingView.md) | read/write | Returns or sets the target view associated with the broken out section profile. |
| `Depth` | `Double` | read/write | Returns or sets the depth of the section from the front of the view. |
| `DepthPlaneOffset` | `Double` | read/write | Returns or sets the offset of the depth plane of the section relative to the model origin along the drawing view vector. |

