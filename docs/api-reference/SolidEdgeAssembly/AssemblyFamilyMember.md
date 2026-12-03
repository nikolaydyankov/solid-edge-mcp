<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / AssemblyFamilyMember

## AssemblyFamilyMember

*dispinterface* · `{FF8B1EA6-F7F4-48D7-9FC8-39EE0293D8FD}`

Represents an occurrence of a member assembly in a family of assemblies.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `MemberProperties(PropertyID As AssemblyFamilyMemberPropertyConstants)` | `String` | read-only | Returns a specified property for the referenced object. |
| `MemberName` | `String` | read-only | Returns the member name of the referenced object. |
| `Properties` | `Object` | read-only |  |
| `EnablePopulate` | `Boolean` | read/write | Gets/Sets populate option on member |
| `MemberStatus` | [AssemblyFamilyMemberStatusConstants](enums.md#assemblyfamilymemberstatusconstants) | read-only | Returns the save status of the referenced object. |
| `SkipUpdateDuringSave` | `Boolean` | read/write | Gets/Sets Save option on member |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `RemoveExcludedAttachment(AttachmentToRemove As Object)` | `void` | Removes the attachment from the referenced object. |
| `RemoveExcludedRelationship(ConstraintToRemove As Object)` | `void` | Removes the relationship from the referenced object. |
| `AddOccurrence(Occurrence As Object, MemberName As String)` | `void` | Allows the referenced AssemblyFamilyMember object to use the MemberName of the Occurrence in its own definition. |
| `SetVariableValue(Variable As Object, ValueToSet As Double)` | `void` | Sets a variable to the specified value. |
| `SetMemberProperties(PropertyID As AssemblyFamilyMemberPropertyConstants, PropertyString As String)` | `void` | Sets member properties for the referenced object. |
| `IncludeObject(ObjectToInclude As Object)` | `void` |  |
| `ExcludeObject(ObjectToExclude As Object)` | `void` |  |
| `GetSuppressedComponentsOfMember(ComponentType As AssemblyComponentTypeConstants, [out] SuppressedComponentCount As Long*, [out] SuppressedComponents As SAFEARRAY(Object)*)` | `void` | Get all the suppressed components of the member |
