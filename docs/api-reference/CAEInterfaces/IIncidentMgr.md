<!-- CAEInterfaces (CAEInterfaces.tlb) -->
[CAEInterfaces](README.md) / IIncidentMgr

## IIncidentMgr

*dispinterface* · `{B3CAFB77-BAE2-4881-9B03-56D9DAB54EB3}`

IIncidentMgr Interface

### Methods

| Signature | Returns | Description |
|---|---|---|
| `LogIncidents(LogFile As String, LogSourceFile As Long, LogLineNumber As Long, LogDate As Long)` | `void` | method LogIncidents |
| `AddInident(strMessage As String, FileName As String, lineNumber As Long)` | `void` | method AddInident |
| `AddError(ErrorCode As Long, strMessage As String, FileName As String, line As Long)` | `void` | method AddError |
| `GetLog()` | `SAFEARRAY(String)` | method GetLog |
| `StopLog()` | `void` | method GetLog |
