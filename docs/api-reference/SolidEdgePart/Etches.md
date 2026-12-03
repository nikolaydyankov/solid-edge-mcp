<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Etches

## Etches

*dispinterface* · `{393A2F6E-2200-447A-B66F-957405E85033}`

A collection of Etch objects.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `Application` | [Application*](../SolidEdgeFramework/Application.md) | read-only | Returns the active application object. |
| `Parent` | `Object` | read-only | Returns the parent object for the referenced object. |
| `Count` | `Long` | read-only | Returns the number of objects in the referenced collection. |
| `_NewEnum` *(hidden)* | `IUnknown` | read-only |  |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `Item(index As Variant)` | [Etch*](Etch.md) | The items in a collection. |
| `Add(Profile As Profile*, [fLineWidth As Variant], [fRed As Variant], [fGreen As Variant], [fBlue As Variant], [lStipplePattern As Variant])` | [Etch*](Etch.md) | Add etch feature using a profile object. |
| `AddByProfileEdges(ProfileCurveBodyEdges As SAFEARRAY(Object)*, [fLineWidth As Variant], [fRed As Variant], [fGreen As Variant], [fBlue As Variant], [lStipplePattern As Variant])` | [Etch*](Etch.md) | Add etch feature by using edges of a profile (all edges should be from same profile). |
| `AddWithSelectedEtchFaces(ProfileOrCurves As Object, FaceArray As SAFEARRAY(Object), vtNumOfFaces As Variant, [fLineWidth As Variant], [fRed As Variant], [fGreen As Variant], [fBlue As Variant], [lStipplePattern As Variant])` | [Etch*](Etch.md) | Add etch feature by using a profile object and a set of faces. |
