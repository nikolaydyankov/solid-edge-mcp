<!-- SERecordAndPublish (SERecordAndPublish\SERecordAndPublish.tlb) -->
[SERecordAndPublish](README.md) / ISERecord

## ISERecord

*interface* · `{D27F473A-CEC6-4788-8EF8-04EF5CFEBD44}`

### Methods

| Signature | Returns | Description |
|---|---|---|
| `SetRecordingParameters(resolution As Long, codec As String)` | `Long` |  |
| `StartRecording(videoFileName As String)` | `Long` |  |
| `StartRecordingWindow(videoFileName As String, captureWindowName As String, nOutWidth As Long, nOutHeight As Long, strVideoCodecName As String, strAudioInput As String)` | `Long` |  |
| `StartRecordingRegion(videoFileName As String, left As Long, top As Long, right As Long, nOutWidth As Long, nOutHeight As Long, nHeight As Long, strVideoCodecName As String, strAudioInput As String)` | `Long` |  |
| `StopRecording()` | `Long` |  |
| `Pause()` | `Long` |  |
| `Resume()` | `Long` |  |
| `GetFileSize(strTag As String, [in,out] size As SAFEARRAY(Variant)*)` | `Long` |  |
| `GetRecordArea([in,out] size As SAFEARRAY(Variant)*)` | `Long` |  |
| `GetAudioDevices([in,out] AudioIns As SAFEARRAY(Variant)*, [in,out] CurrentAudioDevice As Variant*)` | `Long` |  |
| `GetVideoCodecs([in,out] VideoCodecs As SAFEARRAY(Variant)*, [in,out] CurrentVideoCodec As Variant*)` | `Long` |  |
| `CleanUp()` | `Long` |  |
| `ClearBorderIfDrawn()` | `void` |  |
| `DrawBorder(left As Long, top As Long, right As Long, bottom As Long)` | `void` |  |
| `EnableLogging(strLogFileDir As String)` | `void` |  |
| `InitSECOMComponent(configFolder As String)` | `void` |  |
