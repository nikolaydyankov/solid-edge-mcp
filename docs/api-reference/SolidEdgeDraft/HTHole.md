<!-- SolidEdgeDraft (draft.tlb) -->
[SolidEdgeDraft](README.md) / HTHole

## HTHole

*dispinterface* · `{4CCC6307-EE3B-11D4-A556-0004AC9695CB}`

Represents an occurrence of a hole characteristic in a hole table entry.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `XLocation` | `Double` | read-only | Returns the X location of the hole. |
| `YLocation` | `Double` | read-only | Returns the Y location of the hole. |
| `RadialLocation` | `Double` | read-only | Returns the radial location of the hole for the referenced HTHole object. |
| `AngularLocation` | `Double` | read-only | Returns the angular location of the hole for the referenced HTHole object. |
| `Size` | `Double` | read-only | Returns the size. |
| `Depth` | `Double` | read-only | Sets and returns the distance that the referenced object extends or removes material from a solid. |
| `CounterboreSize` | `Double` | read-only | Returns the counterbore size. |
| `CounterboreDepth` | `Double` | read-only | Sets and returns the counterbore depth. |
| `CountersinkSize` | `Double` | read-only | Returns the countersink size. |
| `CountersinkAngle` | `Double` | read-only | Sets and returns the countersink angle. |
| `Label` | `String` | read-only | Returns the label. |
| `Type` | [HTHoleTypeConstants](enums.md#htholetypeconstants) | read-only | Specifies the type of the object being referenced. |
| `ThreadSize` | `String` | read-only | Returns the thread size of the hole for the referenced HTHole object. |
| `Notes1` | `String` | read/write | Sets and returns the contents of the Notes1 string. |
| `Notes2` | `String` | read/write | Sets and returns the contents of the Notes2 string. |
| `Notes3` | `String` | read/write | Sets and returns the contents of the Notes3 string. |
| `Suffix` | `String` | read/write | Sets and returns the suffix text. |
| `Prefix` | `String` | read/write | Sets and returns the prefix text. |

