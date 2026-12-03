<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / GenerativeLoadCase

## GenerativeLoadCase

*dispinterface* · `{F2131340-80EF-473E-AC6D-38DD3B02927D}`

Generative Design load case object.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `Suppress` | `Boolean` | read/write | Returns or sets whether or not the loads and constraints in the load case are suppressed from participating in the study. |
| `ContainsAtLeastOneLoad` | `Boolean` | read-only | Returns whether or not the load case contains at least one load. |
| `ContainsAtLeastOneConstraint` | `Boolean` | read-only | Returns whether or not the load case contains at least one constraint. |
| `SolveOrder` | `Long` | read/write | Returns or sets the load case's solve order. Load cases are solved in lowest to highest order. |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Delete()` | `void` | Deletes the referenced object. |
| `Duplicate()` | [GenerativeLoadCase*](GenerativeLoadCase.md) | Creates a duplicate copy of the load case. |
| `AddLoad(Load As Object)` | `void` | Adds a load to the load case. |
| `RemoveLoad(Load As Object)` | `void` | Removes a load from the load case. |
| `ContainsLoad(Load As Object)` | `Boolean` | Returns whether or not the load case contains the given load. |
| `AddConstraint(Constraint As Object)` | `void` | Adds a constraint to the load case. |
| `RemoveConstraint(Constraint As Object)` | `void` | Removes a constraint from the load case. |
| `ContainsConstraint(Constraint As Object)` | `Boolean` | Returns whether or not the load case contains the given constraint. |
| `GetLoads([out] Loads As SAFEARRAY(Object)*)` | `void` | Returns the loads that are included in the load case. |
| `GetConstraints([out] Constraints As SAFEARRAY(Object)*)` | `void` | Returns the constraints that are included in the load case. |
