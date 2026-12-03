<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / DISEFileUIEvents

## DISEFileUIEvents

*dispinterface* · `{ECC667A2-A4AA-11D1-AECC-08003616CE02}`

Fires file user interface events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `OnFileOpenUI([out] Filename As String*, [out] AppendToTitle As String*)` | `void` | Occurs before the creation of the user interface for the file opened by Solid Edge. |
| `OnFileSaveAsUI([out] Filename As String*, [out] AppendToTitle As String*)` | `void` | Occurs before the user interface is created by the file saved by Solid Edge as another file. |
| `OnFileNewUI([out] Filename As String*, [out] AppendToTitle As String*)` | `void` | Occurs before the user interface is created for a new Solid Edge file. |
| `OnFileSaveAsImageUI([out] Filename As String*, [out] AppendToTitle As String*, [in,out] Width As Long*, [in,out] Height As Long*, [in,out] ImageQuality As SeImageQualityType*)` | `void` | Occurs before the user interface is created for the file saved as image by Solid Edge. |
| `OnPlacePartUI([out] Filename As String*, [out] AppendToTitle As String*)` | `void` | Occurs before the user interface is created for a part placed by Solid Edge Assembly. |
| `OnCreateInPlacePartUI([out] Filename As String*, [out] AppendToTitle As String*, [out] Template As String*)` | `void` | Occurs before the user interface is displayed for a part created in place by Solid Edge Assembly. |
