<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / AttributeQuery

## AttributeQuery

*dispinterface* · `{FF48E641-4249-11D2-9949-080036947803}`

Contains the QueryByName method, which enables you to locate attribute sets and individual attributes.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `QueryByName([AttributeSetName As Variant], [AttributeName As Variant])` | [QueryObjects*](QueryObjects.md) | Queries a set of attributes for all attributes with a specified name. |
