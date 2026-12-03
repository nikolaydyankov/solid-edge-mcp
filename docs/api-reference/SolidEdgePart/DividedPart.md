<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / DividedPart

## DividedPart

*dispinterface* · `{EAFED80D-A76E-11D3-A3F3-0004AC969A5D}`

Represents an occurrence of a DividedPart in a Part document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `CutDirection` | [DividedPartCutDirectionConstants](enums.md#dividedpartcutdirectionconstants) | read/write | Sets and returns the direction, with respect to the CuttingSurface, toward the portion of the part model that will be divided to form a new DividedPart. |
| `CuttingSurface` | `Object` | read/write | Sets and returns a Face or RefPlane object whose intersection with the part model defines the dividing boundary for the referenced DividePart object. |
| `Order` | `Long` | read-only | Returns the order of the curve for the referenced object. |
| `Status` | [DividedPartStatusConstants](enums.md#dividedpartstatusconstants) | read-only | Returns the status of the specified object. |
| `DocumentName` | `String` | read/write | Sets and returns the name of the full-path specification of the PartDocument name that contains the referenced DividedPart or FamilyMember object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Populate()` | `void` | Creates a Part document for the referenced DividedPart or FamilyMember object. |
| `PopulateBIDM(FilePath As String, DocumentNumber As String, RevID As String, Title As String)` | `String` | Creates a Part document for the referenced DividedPart or FamilyMember object. |
