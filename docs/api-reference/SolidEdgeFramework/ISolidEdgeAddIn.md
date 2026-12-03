<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISolidEdgeAddIn

## ISolidEdgeAddIn

*interface* · `{D3F30AE5-2582-11D2-BAF9-080036230602}`

Provides an interface for add-ins to implement for Solid Edge to connect to them.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `OnConnection(Application As Object, ConnectMode As SeConnectMode, AddInInstance As AddIn*)` | `void` | Occurs when Solid Edge connects to an add-in. |
| `OnConnectToEnvironment(EnvCatID As String, pEnvironmentDispatch As Object, bFirstTime As Boolean)` | `void` | Occurs when a Solid Edge environment and an add-in connect. |
| `OnDisconnection(DisconnectMode As SeDisconnectMode)` | `void` | Occurs when Solid Edge and an add-in are disconnected. |
