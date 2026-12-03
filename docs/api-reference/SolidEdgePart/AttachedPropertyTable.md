<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / AttachedPropertyTable

## AttachedPropertyTable

*dispinterface* · `{A6BB4443-F647-11D2-BDB9-08003641AB02}`

Represents an occurrence of a PropertyTableDefinition object with values assigned for a specific topological element.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `AttachedProperties` | [AttachedProperties*](AttachedProperties.md) | read-only | Returns the AttachedProperties object for the referenced AttachedPropertyTable object. |
| `NumAttachedObjects` | `Long` | read-only | Returns the number of objects that are attached to the referenced AttachedPropertyTable object. |
| `Definition` | [PropertyTableDefinition*](PropertyTableDefinition.md) | read/write | Sets and returns the PropertyTableDefinition obect for the referenced AttachedPropertyTable object. |
| `AttachedStatus` | [AttachedStatusConstants](enums.md#attachedstatusconstants) | read-only | Returns the status of PropertyTable attachment |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddMembers(NumObjects As Long, [in,out] NewAttachments As SAFEARRAY(Object)*, [in,out] SelectFilter As SAFEARRAY(PropertyFilterTypeConstants)*)` | `void` | Attaches the referenced AttachedPropertyTable to a specified set of objects. |
| `AttachedTo([in,out] Attachments As SAFEARRAY(Object)*)` | `void` | Returns the objects to which the AttachedPropertyTable object is attached. |
| `SelectFilter([in,out] Filters As SAFEARRAY(PropertyFilterTypeConstants)*)` | `void` | Returns the array of filters applied to the array of objects to which the referenced AttachedPropertyTable object is attached. |
| `RemoveMembers(NumObjects As Long, [in,out] AttachmentsToRemove As SAFEARRAY(Object)*, [in,out] SelectFilter As SAFEARRAY(PropertyFilterTypeConstants)*)` | `void` | Removes the referenced AttachedPropertyTable object from the objects in the RemovedAttachments array. |
| `Delete()` | `void` |  |
