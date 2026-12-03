<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / Connectors

## Connectors

*dispinterface* · `{48DCB1F1-1896-4BA7-8380-9A59BA2A8CDB}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(Index As Variant)` | [Connector*](Connector.md) | The items in a collection. |
| `AddConnectorByType(Object1 As Object, x1 As Double, y1 As Double, z1 As Double, Object1_Keypoint_Index As Long, Object2 As Object, x2 As Double, y2 As Double, z2 As Double, Object2_Keypoint_Index As Long, ConnectorType As ConnectorTypeConstants)` | [Connector*](Connector.md) |  |
| `AddFreeSpaceConnectorByType(x1 As Double, y1 As Double, z1 As Double, x2 As Double, y2 As Double, z2 As Double, ConnectorType As ConnectorTypeConstants)` | [Connector*](Connector.md) |  |
