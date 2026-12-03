<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / WebNetworks

## WebNetworks

*dispinterface* · `{EBAF8F40-C644-11D2-978E-080036EDE102}`

Represents a collection of WebNetwork objects.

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
| `Item(index As Variant)` | [WebNetwork*](WebNetwork.md) | The items in a collection. |
| `Add(NumProfiles As Long, Profile As SAFEARRAY(Object)*, Thickness As Double, WebDirection As WebNetworkFeatureConstants, [ExtentType As Variant], [ProfileExtensionType As Variant], [FiniteDepth As Variant])` | [WebNetwork*](WebNetwork.md) | Adds an occurrence of the referenced object. |
| `AddByDraft(NumProfiles As Long, Profile As SAFEARRAY(Object)*, Thickness As Double, WebDirection As WebNetworkFeatureConstants, DraftSide As DraftSideConstants, DraftAngle As Double, [ExtentType As Variant], [ProfileExtensionType As Variant], [FiniteDepth As Variant])` | [WebNetwork*](WebNetwork.md) | Adds a WebNetwork object using draft data. |
