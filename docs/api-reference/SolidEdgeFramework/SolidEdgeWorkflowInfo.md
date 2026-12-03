<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / SolidEdgeWorkflowInfo

## SolidEdgeWorkflowInfo

*struct* · `{0F4B295E-1514-4690-AD8F-655C536AEDD5}`

| Field | Type | Description |
|---|---|---|
| bstrWorkflowTitle | `String` | Specify Workflow Title |
| bstrWorkflowDescription | `String` | Specify Workflow Description |
| eWorkflowType | [WorkflowType](enums.md#workflowtype) | Specify Workflow Type e.g. OneStepRelease or QuickRelease |
| eAction | [WorkflowAction](enums.md#workflowaction) | Specify Workflow Action |
| bstrWorkflowReviewer | `String` | Specify Workflow Reviewer Name (must be Windows Username |
| bIncludeDrawings | `Boolean` | Specify -1 to Include Drawings or zero otherwise |
| bUpdateDrawings | `Boolean` | Specify -1 to Update Drawings or zero otherwise |
| bGenerateBOMReport | `Boolean` | Specify -1 to Generate BOM Report or zero otherwise |
| bEmailNotification | `Boolean` | Specify -1 to send Email notification or zero otherwise |
| bstrSMTPServer | `String` | Specify SMTP Server |
| vtRecipientEmailIds | `Variant` | Specify Recipients Complete Email Address |
| bstrLogFile | `String` | Returns Log File Path |
