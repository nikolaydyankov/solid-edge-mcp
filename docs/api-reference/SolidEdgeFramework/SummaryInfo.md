<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / SummaryInfo

## SummaryInfo

*dispinterface* · `{95840DC0-6957-11CE-87E4-08003601BD52}`

Contains information about a document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `AccessDate` | `Variant` | read-only | Returns the date the document was last opened or read. |
| `Application` | [Application*](Application.md) | read-only | Returns the active application object. |
| `Author` | `String` | read/write | Sets and returns the name of the person who initially created the document. |
| `Category` | `String` | read/write | Sets and returns the category or classification of the referenced SummaryInfo object. |
| `Comments` | `String` | read/write | Sets and returns a short descriptive summary of the associated document's contents. |
| `Company` | `String` | read/write | Sets and returns the name of the company for the referenced SummaryInfo object. |
| `CreateApp` | `String` | read/write | Returns the name of the application used to initially create the associated document. |
| `CreateDate` | `Variant` | read-only | Returns the date and time the associated document was initially created. |
| `CreationLocale` | `Long` | read-only | Returns the ID that is associated with the user's locale when the associated document was created. |
| `DocumentNumber` | `String` | read/write | Sets and returns the document number for the referenced SummaryInfo object. |
| `Keywords` | `String` | read/write | Sets and returns the document number for the referenced SummaryInfo object. |
| `LastSavedBy` | `String` | read/write | Returns the name of the person who last saved the associated document. |
| `Manager` | `String` | read/write | Sets and returns the name of the manager of the author for the referenced SummaryInfo object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `ProjectName` | `String` | read/write | Sets and returns the project name for the associated document. |
| `RevisionNumber` | `String` | read/write | Sets and returns the revision number of the associated document. |
| `SaveApp` | `String` | read/write | Sets and returns the name of the application that was used ot write the associated document when it was last saved. |
| `SaveDate` | `Variant` | read-only | Returns the date and time the associated document was last saved. |
| `Subject` | `String` | read/write | For RoutingSlip objects, sets and returns the subject of the routing slip mail message.  For SummaryInfo objects, sets and returns a general description of the associated document. |
| `Template` | `String` | read/write | Sets and returns the name of the template used to create the associated document. |
| `Title` | `String` | read/write | Sets and returns the title of the associated document. |
| `TotalEdits` | `String` | read/write | Sets and returns the number of times the associated document has been edited. |

