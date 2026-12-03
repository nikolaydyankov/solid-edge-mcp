<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / RoutingSlip

## RoutingSlip

*dispinterface* · `{C50DF910-29AB-11CE-BF0E-08003601C1BE}`

Distributes a document to recipients either at one time or sequentially.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Subject` | `String` | read/write | For RoutingSlip objects, sets and returns the subject of the routing slip mail message.  For SummaryInfo objects, sets and returns a general description of the associated document. |
| `ReturnWhenDone` | `Boolean` | read/write | Determines whether or not the associated document is returned to the originator after completing its route. |
| `Message` | `String` | read/write | Sets and returns the message text for the referenced RoutingSlip object. |
| `Recipients` | `Variant` | write-only | Sets the recipients on the referenced Routing Slip object. |
| `Delivery` | [RouteType](enums.md#routetype) | read/write | Sets and returns the delivery method used when routing. |
| `Status` | [RouteStatus](enums.md#routestatus) | read-only | Returns the status of the specified object. |
| `HasRouted` | `Boolean` | read-only | Specifies the current routing status of the referenced RoutingSlip object. |
| `Application` | `Object` | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `TrackStatus` | `Boolean` | read/write | Specifies whether or not tracking is to be activated for the referenced RoutingSlip object. |
| `AskForApproval` | `Boolean` | read/write | Indicates if an approval should be requested for each recipient. |
| `Approve` | `Boolean` | read/write | Indicates the current recipient's approval. |
| `Approved` | `Boolean` | read-only | Indicates whether or not the current recipient has approved or rejected the associated document. |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetRouteInfo()` | `Boolean` | Provides the user interface to gather the information for routing the associated document. |
| `AddRecipient(bsRecip As String)` | `void` | Places a person on the distribution of a routed document. |
| `Route([ConfirmRoute As Variant])` | `void` | Distributes the document according to the routing slip information. |
| `Reset()` | `void` | Clears RoutingSlip and Accelerator objects.  For CommandBar objects, returns the built-in command bar to a default configuration. |
