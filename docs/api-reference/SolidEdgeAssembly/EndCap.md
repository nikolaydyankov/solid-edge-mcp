<!-- SolidEdgeAssembly (assembly.tlb) -->
[SolidEdgeAssembly](README.md) / EndCap

## EndCap

*dispinterface* · `{CF304DA2-A129-437E-8BBC-E76B146181BD}`

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Material` | `String` | read/write | Get and Set the Material of End Cap |
| `Thickness` | `Double` | read/write | Get and Set the Thickness of End Cap |
| `EndCapType` | [EndCapTypeConstants](enums.md#endcaptypeconstants) | read/write | Get and Set the type of End Cap |
| `IsEndCapCreatedBasedOnCrossSection` | `Boolean` | read/write | Get and Set if the end cap is created based on cross section |
| `Chamfer` | `Double` | read/write | Fetch and Apply the Chamfer value applied to End Cap |
| `Fillet` | `Double` | read/write | Fetch and Apply the Fillet value applied to End Cap |
| `Inset` | `Double` | read/write | Fetch and Apply the Inset value applied to End Cap |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `ApplyOffset(dOffset As Double, bCreatedBasedOnCrossSection As Boolean, bReverseOffset As Boolean, eEndCapType As EndCapTypeConstants)` | `void` | Apply Offset to End Cap |
| `GetOffsetDetails([out] dOffset As Double*, [out] bIsCreatedBasedOnCrossSection As Boolean*, [out] bIsReverseOffset As Boolean*, [out] eEndCapType As EndCapTypeConstants*)` | `void` | Get offset details of End Cap |
| `GetSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `AddSuppressionVariable()` | [SuppressVariable*](../SolidEdgePart/SuppressVariable.md) |  |
| `DeleteSuppressionVariable()` | `void` |  |
| `HasSuppressionVariable()` | `Boolean` |  |
