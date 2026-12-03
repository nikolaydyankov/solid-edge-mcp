<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / ModesOwner

## ModesOwner

*dispinterface* · `{6BE06969-2524-47C8-8E75-55C65B827653}`

Study Owner Interface

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [Mode*](Mode.md) | Get a specific mode object. |
| `SetActiveMode(pActiveModeUnk As Object)` | `void` | Set a specific mode as active. |
| `GetActiveMode([out] ppActiveModeUnk As Object*)` | `void` | Get currently active mode. |
| `GetModesOwnerType([out] nModesOwnerType As Int*)` | `void` | Get type of the modeowner. |
