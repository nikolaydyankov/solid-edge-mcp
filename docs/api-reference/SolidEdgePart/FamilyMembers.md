<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FamilyMembers

## FamilyMembers

*dispinterface* · `{5814CE61-BFA1-11D1-B535-0060973D474C}`

Represents a collection of FamilyMember objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `FamilyVariableCount` | `Long` | read-only | Returns the number of variables defined in the referenced FamilyMember object. |
| `FamilyVariable(index As Variant)` | `Object` | read-only | Returns a Dimension or Variable object with a specified array for the referenced FamilyMember object. |
| `FamilyofPartsOption(option As SEFamilyOfPartsOptionConstants)` | `Boolean` | read/write | Family of parts option |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [FamilyMember*](FamilyMember.md) | The items in a collection. |
| `Add(NewMemberName As String)` | [FamilyMember*](FamilyMember.md) | Adds an occurrence of the referenced object. |
| `Copy(MemberName As String, NewMemberName As String)` | [FamilyMember*](FamilyMember.md) | Places a copy of the referenced object on the clipboard. |
| `AddFamilyVariable(Variable As Variant)` | `void` | Adds a variable to a family of parts. |
| `RemoveFamilyVariable(Variable As Variant)` | `void` | Removes a variable from the referenced FamilyMember object. |
| `Sort(bAscending As Boolean)` | `void` | Sorts the family members in either ascending or descending order. |
