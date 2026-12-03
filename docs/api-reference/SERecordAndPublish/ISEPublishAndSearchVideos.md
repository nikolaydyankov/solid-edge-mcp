<!-- SERecordAndPublish (SERecordAndPublish\SERecordAndPublish.tlb) -->
[SERecordAndPublish](README.md) / ISEPublishAndSearchVideos

## ISEPublishAndSearchVideos

*interface* · `{4B9F58E0-0A73-41F5-AF7B-30BA7AD04FCC}`

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetAuthURL(bKeepSignedIn As Boolean, [in,out] strAuthURL As Variant*)` | `Long` |  |
| `SetAccessCode(strAccessCode As String)` | `Long` |  |
| `Login(strUserName As String, strPassword As String, bKeepLoggedIn As Boolean)` | `Long` |  |
| `Logout()` | `Long` |  |
| `IsLoggedIn([in,out] bLoggedIn As Boolean*, [in,out] strUserName As Variant*, [in,out] strUserFullName As Variant*)` | `Long` |  |
| `Upload(strFileName As String, [in,out] strTags As SAFEARRAY(Variant)*, strDesc As String, strKeyword As String, strPrivate As String, strTitle As String, strFeaturedVidTag As String)` | `Long` |  |
| `Search(strTag As String)` | `Long` |  |
| `GetProgress([in,out] nProgress As Variant*, [in,out] bComplete As Boolean*, [in,out] strUrl As Variant*, [in,out] bFailed As Boolean*)` | `Long` |  |
| `CancelUpload()` | `Long` |  |
| `SearchVideos(strKey As String, [in,out] pVidData As SAFEARRAY(Variant)*, [in,out] bHasMore As Boolean*, strFeaturedVidTag As String, bQuality As Boolean, bRating As Boolean, bViewCount As Boolean, bUploadedToday As Boolean, bUpldWeek As Boolean, bUpldMonth As Boolean, bUpldFromSE As Boolean)` | `Long` |  |
| `GetPrev([in,out] pVidData As SAFEARRAY(Variant)*)` | `Long` |  |
| `GetNext([in,out] pVidData As SAFEARRAY(Variant)*, [in,out] bHasMore As Boolean*)` | `Long` |  |
| `GetComments(strVidID As String, bRefresh As Boolean, [in,out] pVidData As SAFEARRAY(Variant)*)` | `Long` |  |
| `RemoveCachedComment(strVidID As String)` | `Long` |  |
| `PostComment(strVideoID As String, strComment As String)` | `Long` |  |
| `AddLike(strVideoID As String)` | `Long` |  |
| `AddDislike(strVideoID As String)` | `Long` |  |
| `FlagAsInappropriate(strVideoID As String)` | `Long` |  |
| `IsLoginErrorDuetoNonLinkedYouTubeAccount(nErr As Long)` | `Boolean` |  |
| `SetKeepMeSignedIn(bKeepSignedIn As Boolean)` | `void` |  |
| `GetKeepMeSignedIn()` | `Boolean` |  |
| `GetAdditionalVideoData(strVidID As String, [in,out] pVideoData As SAFEARRAY(Variant)*)` | `Long` |  |
| `GetYouTubeClientID([in,out] strClientID As Variant*)` | `void` |  |
| `RedirectTobrowser(strReturnString As String)` | `void` |  |
