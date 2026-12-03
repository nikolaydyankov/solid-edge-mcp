<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / UserDefinedSets

## UserDefinedSets

*dispinterface* · `{F8DB3DCB-EC6D-4A23-877E-D8DC0145B294}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [UserDefinedSet*](UserDefinedSet.md) |  |
| `AddUserDefinedSetsBySet(NumOfFeatures As Long, FeatureArray As SAFEARRAY(Object)*)` | [UserDefinedSet*](UserDefinedSet.md) |  |
