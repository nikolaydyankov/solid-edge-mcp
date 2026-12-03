<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / SolidEdgeWorkflowQueryInfo

## SolidEdgeWorkflowQueryInfo

*struct* · `{5CE95C29-76BC-445C-B258-A0FC24C37972}`

| Field | Type | Description |
|---|---|---|
| bstrWorkflowTitle | `String` | Returns Workflow Title |
| bstrWorkflowDescription | `String` | Returns Workflow Description |
| bstrWorkflowReviewer | `String` | Returns Workflow Reviewer Name |
| bIncludeDrawings | `Boolean` | Returns -1 if Include Drawings option was set or zero otherwise |
| bUpdateDrawings | `Boolean` | Returns -1 if Update Drawings option was set or zero otherwise |
| bGenerateBOMReport | `Boolean` | Returns -1 if Generate BOM Report option was set or zero otherwise |
| bEmailNotification | `Boolean` | Returns -1 if Email Notification option was set or zero otherwise |
| bstrSMTPServer | `String` | Returns SMTP Server |
| DocStatus | [DocumentStatus](enums.md#documentstatus) | Returns Document Status e.g. igStatusReleased |
| vtRecipientEmailIds | `Variant` | Returns Recipients Complete Email Address |
