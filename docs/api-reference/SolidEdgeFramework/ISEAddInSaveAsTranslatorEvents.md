<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISEAddInSaveAsTranslatorEvents

## ISEAddInSaveAsTranslatorEvents

*interface* · `{F14957A8-23CE-48E6-AD17-2052D07FDD74}`

An interface that allows an add-in that has save as capability for Solid Edge files to respond to user interface events.

### Methods

| Signature | Returns | Description |
|---|---|---|
| `OnOptions(theDocument As Object, FileExtension As String)` | `void` | An event that is fired when the user selects the options button on the save as user interface when the filter is an add-in filter. |
| `OnOptionsUpdateUI(theDocument As Object, FileExtension As String, [in,out] Flags As Long*)` | `void` | An event that is fired to determine if the add-in supports an options UI for the selected filter of the save as user interface. |
| `OnSaveAs(theDocument As Object, SaveAsFileName As String, [out] hResult As Long*)` | `void` | An event that is fired when the user performas a save as operation using a filter supplied by the add-in. |
