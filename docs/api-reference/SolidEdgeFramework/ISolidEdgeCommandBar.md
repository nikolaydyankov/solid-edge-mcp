<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / ISolidEdgeCommandBar

## ISolidEdgeCommandBar

*interface* · `{7FB49CDF-9905-49A5-91BB-955C3D5B4B82}`

### Methods

| Signature | Returns | Description |
|---|---|---|
| `AddGroup(nTitleID As Int, nDialogId As Int, nBitmapID As Int, ResourceFilename As String, bExpandable As Boolean, bExpanded As Boolean, bEnabled As Boolean, bRedraw As Boolean)` | `Long` |  |
| `AddCommandBarHeader(bDoIt As Boolean, bOptions As Boolean, DoitText As String, OptionsText As String)` | `void` |  |
| `SetCommandBarHeaderText(DoitText As String, OptionsText As String)` | `void` |  |
| `RemoveGroup(nTitleID As Int, [hWndGroupDialog As Variant])` | `void` |  |
| `ShowGroup(nTitleID As Int, [hWndGroupDialog As Variant])` | `void` |  |
| `HideGroup(nTitleID As Int, [hWndGroupDialog As Variant])` | `void` |  |
| `EnableGroup(nTitleID As Int, bEnabled As Boolean, bDisableAllOthers As Boolean)` | `void` |  |
| `IsGroupEnabled(nTitleID As Int)` | `Boolean` |  |
| `ExpandGroup(nTitleID As Int, bExpanded As Boolean, bCollapseAllOthers As Boolean)` | `void` |  |
| `IsGroupExpanded(nTitleID As Int)` | `Boolean` |  |
| `EnsureVisible(nTitleID As Int, [hWndGroupDialog As Variant])` | `void` |  |
| `ShowGroups()` | `void` |  |
| `HideGroups()` | `void` |  |
| `RemoveGroups()` | `void` |  |
| `AddBitmapToButton(hWndGroupDialog As Long, nButtonID As Int, nBitmapID As Int, [ResourceFilename As Variant])` | `void` |  |
| `AddEditField(hWndGroupDialog As Long, Id As Int)` | `void` |  |
| `SetCurrentFocus(hWndGroupDialog As Long)` | `void` |  |
| `GetCurrentFocus(hWndGroupDialog As Long, [out] Id As Int*)` | `void` |  |
| `NextFocus(hWndGroupDialog As Long)` | `void` |  |
| `SetAccelerators(hWndGroupDialog As Long, Accelerators As SAFEARRAY(Char)*)` | `void` |  |
