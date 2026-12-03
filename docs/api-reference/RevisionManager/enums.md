# RevisionManager — enums

## ApplicationGlobalConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Global Constants

| Name | Value | Description |
|---|---|---|
| seApplicationGlobalCheckInOnClose | 0 |  |
| seApplicationGlobalLogFilesLocation | 1 |  |
| seApplicationGlobalInsightCacheLocation | 2 |  |
| seApplicationGlobalInsightFolderMappingFileLocation | 3 |  |
| seApplicationGlobalSearchScope | 4 |  |
| seApplicationGlobalOfflineMode | 5 |  |
| seApplicationGlobalLookAheadVersion | 6 |  |
| seApplicationGlobalUploadOnClose | 7 |  |
| seApplicationGlobalRevisionDelimiter | 8 |  |
| seApplicationGlobalApplyStatusToLinks | 9 |  |
| seApplicationGlobalUpdateDraft | 10 |  |
| seApplicationGlobalMakeRevisionsObsolete | 11 |  |
| seApplicationGlobalAvailableRootFolder | 12 |  |
| seApplicationGlobalObsoleteRootFolder | 13 |  |
| seApplicationGlobalInWorkRootFolder | 14 |  |
| seApplicationGlobalReleasedRootFolder | 15 |  |
| seApplicationGlobalInReviewRootFolder | 16 |  |
| seApplicationGlobalBaselinedRootFolder | 17 |  |
| seApplicationGlobalAdminFileLocation | 18 |  |
| seApplicationGlobalTeamcenterFormula | 19 |  |
| seApplicationGlobalStartingRevisionValue | 20 |  |
| seApplicationGlobalMaximumCharactersInRevision | 21 |  |
| seApplicationGlobalExcludedCharactersFromRevision | 22 |  |
| seApplicationGlobalShowProcessedActions | 23 |  |

## CheckInOptions

*enum* · `{00000000-0000-0000-0000-000000000000}`

CheckInOptions

| Name | Value | Description |
|---|---|---|
| DoNotCheckInOption | 0 |  |
| UploadAndCheckInOption | 1 |  |

## CookieDataToGet

*enum* · `{00000000-0000-0000-0000-000000000000}`

Get Data from Cookie File

| Name | Value | Description |
|---|---|---|
| GET_REVISION_RULE | 0 |  |

## DocFOPStatus

*enum* · `{00000000-0000-0000-0000-000000000000}`

DocFOPStatus

| Name | Value | Description |
|---|---|---|
| FopStatusUnknown | 0 |  |
| NotInvolvedInFOP | 1 |  |
| FOPMasterDocument | 2 |  |
| FOPMemberDocument | 4 |  |
| FOPMasterAndChild | 6 |  |

## DocumentAccess

*enum* · `{00000000-0000-0000-0000-000000000000}`

DocumentAccess

| Name | Value | Description |
|---|---|---|
| igReadWrite | 0 |  |
| igReadOnly | 1 |  |
| igReadExclusive | 2 |  |

## DocumentStatus

*enum* · `{00000000-0000-0000-0000-000000000000}`

Document Status

| Name | Value | Description |
|---|---|---|
| igStatusAvailable | 0 |  |
| igStatusInWork | 1 |  |
| igStatusInReview | 2 |  |
| igStatusReleased | 3 |  |
| igStatusBaselined | 4 |  |
| igStatusObsolete | 5 |  |

## InsightSPUserRights

*enum* · `{00000000-0000-0000-0000-000000000000}`

InsightSPUserRights

| Name | Value | Description |
|---|---|---|
| seAddAndCustomizePages | 262144 |  |
| seAddDelPrivateWebParts | 268435456 |  |
| seAddListItems | 2 |  |
| seApplyStyleSheets | 1048576 |  |
| seApplyThemeAndBorder | 524288 |  |
| seBrowseDirectories | 67108864 |  |
| seBrowseUserInfo | 134217728 |  |
| seCancelCheckout | 256 |  |
| seCreatePersonalGroups | 16777216 |  |
| seCreateSSCSite | 4194304 |  |
| seDeleteListItems | 8 |  |
| seEditListItems | 4 |  |
| seManageListPermissions | 1024 |  |
| seManageLists | 2048 |  |
| seManagePersonalViews | 512 |  |
| seManageRoles | 33554432 |  |
| seManageSubwebs | 8388608 |  |
| seManageWeb | 1073741824 |  |
| seOpenWeb | 65536 |  |
| seUpdatePersonalWebParts | 536870912 |  |
| seViewListItems | 1 |  |
| seViewPages | 131072 |  |
| seViewUsageData | 2097152 |  |

## InterPartLinkOption

*enum* · `{00000000-0000-0000-0000-000000000000}`

Inter Part Link Options

| Name | Value | Description |
|---|---|---|
| eInterPartLinkUnknown | 0 |  |
| eCopyAllLinkedDocs | 1 |  |
| eUpdateLinksToNewDoc | 2 |  |
| eOutOfContextWithNewDoc | 3 |  |

## LinkTypeConstants

*enum* · `{00000000-0000-0000-0000-000000000000}`

Link Type Option

| Name | Value | Description |
|---|---|---|
| seLinkTypeAll | 0 |  |
| seLinkTypeNormal | 1 |  |
| seLinkTypeInterpart | 2 |  |

## OverWriteFilesOption

*enum* · `{00000000-0000-0000-0000-000000000000}`

OverWriteFilesOption

| Name | Value | Description |
|---|---|---|
| NoToAll | 0 |  |
| YesToAll | 1 |  |

## PCFFilePermissions

*enum* · `{00000000-0000-0000-0000-000000000000}`

PCF File Permissions

| Name | Value | Description |
|---|---|---|
| NoPermissions | 0 |  |
| SavePermissions | 6291456 |  |
| PrintPermissions | 655360 |  |
| ForwardPermissions | 57344 |  |
| MarkupPermissions | 768 |  |
| MeasurePermissions | 80 |  |
| PMIPermissions | 2 |  |
| CrossSectionPermissions | 8 |  |
| AllPermissions | 7005018 |  |

## RevisionManagerAction

*enum* · `{00000000-0000-0000-0000-000000000000}`

Design Manager Actions

| Name | Value | Description |
|---|---|---|
| UnknownAction | 0 |  |
| CopyAction | 1 |  |
| CopyAllAction | 2 |  |
| ReviseAction | 3 |  |
| ReviseAllAction | 4 |  |
| RenameAction | 5 |  |
| RenameAllAction | 6 |  |
| ReplaceAction | 7 |  |
| ReplaceAllAction | 8 |  |
| MoveAction | 9 |  |
| MoveAllAction | 10 |  |
| ReleaseAction | 11 |  |
| UpdateAction | 12 |  |
| ObsoleteAction | 13 |  |

## RevisionRuleType

*enum* · `{00000000-0000-0000-0000-000000000000}`

RevisionRule Type

| Name | Value | Description |
|---|---|---|
| LastSavedType | 0 |  |
| LatestReleasedRevision | 1 |  |
| LatestRevision | 2 |  |
| ExternalBOM | 3 |  |

## SPServerType

*enum* · `{00000000-0000-0000-0000-000000000000}`

SPServerType

| Name | Value | Description |
|---|---|---|
| SERVER_TYPE_NOT_SHAREPOINT | 0 |  |
| SHAREPOINT_V1_SERVER | 1 |  |
| SHAREPOINT_V2_SERVER | 2 |  |
| SHAREPOINT_V3_SERVER | 3 |  |

## SearchType

*enum* · `{00000000-0000-0000-0000-000000000000}`

Search Type

| Name | Value | Description |
|---|---|---|
| ShallowSearch | 0 |  |
| DeepSearch | 1 |  |

## UploadType

*enum* · `{00000000-0000-0000-0000-000000000000}`

UploadType

| Name | Value | Description |
|---|---|---|
| DeepUploadType | 0 |  |
| ShallowUploadType | 1 |  |

