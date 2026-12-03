<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyFamilyMembers

## AssemblyFamilyMembers

*dispinterface* · `{72BA62EE-89F1-4326-9676-4EFCF2CF1F66}`

Represents a collection of AssemblyFamilyMember objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |
| `GlobalEditMode` | `Boolean` | read/write | Sets or returns the edit mode. |
| `Variable(Index As Int)` | `Object` | read-only | Returns a Variable object having a specified index for the referenced FamilyMember object. |
| `VariableCount` | `Long` | read-only | Returns the number of variables in a FamilyMember object. |
| `ActiveMember` | `String` | read-only | Returns the name of the active member. |
| `AlternateAssemblyType` | [AlternateAssemblyTypeConstants](enums.md#alternateassemblytypeconstants) | read-only | Returns the type of Alternate Assembly - family of assemblies or alternate position assembly. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [AssemblyFamilyMember*](AssemblyFamilyMember.md) | The items in a collection. |
| `NewMember(MemberName As String)` | [AssemblyFamilyMember*](AssemblyFamilyMember.md) | Adds a new member. |
| `DeleteMember(MemberName As String)` | `void` | Deletes the specified member. |
| `ActivateMember(MemberName As String)` | `void` | Activates the specified member. |
| `SaveMember(MemberName As String, FileNameWithPath As String)` | `void` | Saves the specified member. |
| `AddVariable(Variable As Object)` | `void` | Adds a variable. |
| `RemoveVariable(Variable As Object)` | `void` | Removes a variable. |
| `SaveAllMembers(ChangeGeometricVersion As Boolean)` | `void` |  |
| `RenameMember(CurrentMemberName As String, NewMemberName As String)` | `void` | Renames the member. |
| `SaveMemberBiDM(MemberName As String, FileNameWithPath As String, DocumentNumber As String, Revision As String, Title As String)` | `String` | Saves the specified member. |
| `SetMembersToPopulate(NumMembers As Long, pMembersToPopulate As SAFEARRAY(IUnknown))` | `void` | Sets Populate property on the specified members/Create the storage. |
| `SavePopulatedMembers()` | `void` | Saves the members on which populate property is set. |
