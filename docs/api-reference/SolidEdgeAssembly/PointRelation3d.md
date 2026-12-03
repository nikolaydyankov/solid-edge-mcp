<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / PointRelation3d

## PointRelation3d

*dispinterface* · `{E9F86440-187D-11D0-A236-0800364AE802}`

An assembly 3-D point relation helper object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Index` | `Long` | read-only | Returns the numeric index for the active object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | A member of the ObjectType constant set. |
| `Status` | [Relation3dStatusConstants](enums.md#relation3dstatusconstants) | read-only | Returns the status (a member of the Relation3dStatusConstants constant set) of the referenced Part. |
| `DetailedStatus` | [Relation3dDetailedStatusConstants](enums.md#relation3ddetailedstatusconstants) | read-only | Returns the detailed status of the Relation3d object. |
| `Part1` *(hidden)* | [Part*](Part.md) | read-only | Returns the first Part object with an axial or planar constraint for the referenced relationship. |
| `Part2` *(hidden)* | [Part*](Part.md) | read-only | Returns the second Part object with an axial or planar constraint for the referenced relationship. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `Occurrence1` | [Occurrence*](Occurrence.md) | read-only | Returns the first Occurrence object for the referenced relationship object. |
| `Occurrence2` | [Occurrence*](Occurrence.md) | read-only | Returns the second Occurrence object for the referenced relationship object. |
| `Suppress` | `Boolean` | read/write | Temporarily suppresses the referenced object. |
| `RangedOffset` | `Boolean` | read/write |  |
| `RangeLow` | `Double` | read/write |  |
| `RangeHigh` | `Double` | read/write |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Select(Replace As Boolean)` | `void` | Selects the referenced object in the active window. |
| `GetGeometry1([out] GeometryType As Long*, [out] PointX As Double*, [out] PointY As Double*, [out] PointZ As Double*, [out] VectorX As Double*, [out] VectorY As Double*, [out] VectorZ As Double*)` | `void` | Returns the geometry of the referenced object. |
| `GetGeometry2([out] GeometryType As Long*, [out] PointX As Double*, [out] PointY As Double*, [out] PointZ As Double*, [out] VectorX As Double*, [out] VectorY As Double*, [out] VectorZ As Double*)` | `void` | Returns the geometry of the referenced object. |
| `GetElement1([out] IsTopologyReference As Boolean*)` | `Object` | Returns the first element in this relationship. |
| `GetElement2([out] IsTopologyReference As Boolean*)` | `Object` | Returns the second element in this relationship. |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
