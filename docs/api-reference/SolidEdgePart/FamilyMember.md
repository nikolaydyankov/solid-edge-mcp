<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / FamilyMember

## FamilyMember

*dispinterface* · `{5814CE60-BFA1-11D1-B535-0060973D474C}`

Represents an occurrence of a Family of Parts member in a Part or Sheet Metal document.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Name` | `String` | read/write | Returns the name of the referenced object. |
| `SuppressedFeatureCount` | `Long` | read-only | Returns the number of suppressed features in a family of parts. |
| `SuppressedFeature(index As Variant)` | `Object` | read-only | Returns the suppressed feature having a specified index of a part in a family. |
| `VariableCount` | `Long` | read-only | Returns the number of variables in a FamilyMember object. |
| `Value(index As Variant)` | `Double` | read/write | Returns the name of the application, the value of a dimension, the value of a custom property, or the value of a variable. |
| `Variable(index As Variant)` | `Object` | read-only | Returns a Variable object having a specified index for the referenced FamilyMember object. |
| `Status` | [FamilyMemberStatusConstants](enums.md#familymemberstatusconstants) | read-only | Returns the status of the specified object. |
| `DocumentName` | `String` | read/write | Sets and returns the name of the full-path specification of the PartDocument name that contains the referenced DividedPart or FamilyMember object. |
| `Type` | [ObjectType](../SolidEdgeFramework/enums.md#objecttype) | read-only | Specifies the type of the object being referenced. |
| `Description` | `String` | read/write |  |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `DisplayName` | `String` | read-only |  |
| `SystemName` | `String` | read-only |  |
| `EdgebarName` | `String` | read-only |  |
| `LiveRule(LiveRule As LiveRulesConstants)` | `Boolean` | read/write | Turns a live rule on or off. |
| `MovePrecedence` | [MovePrecedenceConstants](enums.md#moveprecedenceconstants) | read/write | Controls the move precedence. |
| `SuppressedRelationshipCount` | `Long` | read-only | Returns the number of suppressed relationships in a family of parts. |
| `SuppressedRelationship(index As Variant)` | `Object` | read-only | Returns the suppressed relationship having a specified index in a family. |
| `IncludedNonFeatureElementCount` | `Long` | read-only |  |
| `IncludedNonFeatureElement(index As Variant)` | `Object` | read-only |  |
| `ExcludedBodyCount` | `Long` | read-only |  |
| `ExcludedBody(index As Variant)` | `Object` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Apply()` | `void` | Applies the current configuration settings and redisplays the object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `AddSuppressedFeature(Feature As Variant)` | `void` | Adds a feature to the list of suppressed features. |
| `RemoveSuppressedFeature(Feature As Variant)` | `void` | Removes a feature from the list of suppressed features. |
| `Populate()` | `void` | Creates a Part document for the referenced DividedPart or FamilyMember object. |
| `PopulateBIDM(FilePath As String, DocumentNumber As String, Revision As String, Title As String)` | `String` | Creates a Part document for the referenced DividedPart or FamilyMember object. |
| `GetDimensions([out] NumDimensions As Long*, [in,out] Dimensions As SAFEARRAY(Object)*)` | `void` | Returns the Dimensions collection object for the referenced object. |
| `RestoreDefaultLiveRules()` | `void` | Restores the live rules settings to their default values. |
| `AddSuppressedRelationship(Relationship As Variant)` | `void` | Adds a relationship to the list of suppressed relationships. |
| `RemoveSuppressedRelationship(Relationship As Variant)` | `void` | Removes a relationship from the list of suppressed relationship. |
| `Reorder(TargetMember As FamilyMember*, InsertBefore As Boolean)` | `void` | Reorder this member either before or after the target member. |
| `SetMaterial(bstrMatName As String)` | `void` |  |
| `GetMaterial([out] bstrMatName As String*)` | `void` |  |
| `IncludeNonFeatureElement(Element As Object)` | `void` |  |
| `ExcludeNonFeatureElement(Element As Object)` | `void` |  |
| `IncludeBody(Body As Object)` | `void` |  |
| `ExcludeBody(Body As Object)` | `void` |  |
