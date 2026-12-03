# Solid Edge COM object model — orientation

This is a map of the parts of the API you need most. Every name links to the generated reference in
[`../api-reference/`](../api-reference/README.md), which is built from the Solid Edge 2026 type
libraries on this machine. Remarks and examples are in the SDK help mirror ([`../sdk-2022/`](../sdk-2022/)).

## Type libraries (namespaces)

| Library | File | What lives there |
|---|---|---|
| [SolidEdgeFramework](../api-reference/SolidEdgeFramework/README.md) | `framewrk.tlb` | `Application`, `Documents`, `Windows`, `SelectSet`, `Variables`, `PropertySets`/`Properties`, events, add-in interfaces, commands |
| [SolidEdgeFrameworkSupport](../api-reference/SolidEdgeFrameworkSupport/README.md) | `fwksupp.tlb` | 2D geometry and annotations shared by sketches and drafts: `Lines2d`, `Circles2d`, `Arcs2d`, `Relations2d`, `Dimensions`, `Balloons`, `TextBoxes`, styles |
| [SolidEdgePart](../api-reference/SolidEdgePart/README.md) | `Part.tlb` | `PartDocument`, `SheetMetalDocument`, `WeldmentDocument`, `Model`, all features, `ProfileSets`/`Profiles`, `RefPlanes`, `Constructions` (surfaces) |
| [SolidEdgeAssembly](../api-reference/SolidEdgeAssembly/README.md) | `assembly.tlb` | `AssemblyDocument`, `Occurrences`, `Relations3d`, `Configurations`, assembly features, tubes/wires/frames |
| [SolidEdgeDraft](../api-reference/SolidEdgeDraft/README.md) | `draft.tlb` | `DraftDocument`, `Sheets`, `DrawingViews`, `ModelLinks`, `PartsLists`, tables |
| [SolidEdgeGeometry](../api-reference/SolidEdgeGeometry/README.md) | `geometry.tlb` | B-rep topology & math: `Body`, `Shells`, `Faces`, `Edges`, `Vertices`, curve/surface evaluators |
| [SolidEdgeConstants](../api-reference/SolidEdgeConstants/README.md) | `constant.tlb` | 745 enums (`DocumentTypeConstants`, `FeaturePropertyConstants`, `SolidEdgeCommandConstants`, …) |
| [RevisionManager](../api-reference/RevisionManager/README.md) / [DesignManager](../api-reference/DesignManager/README.md) | `RevMgr.tlb`, `DesMgr.tlb` | Out-of-process link management (where-used, rename/replace references) without opening Solid Edge |
| `SolidEdge.FileProperties` | (`SolidEdgeFileProperties` in the SDK) | Read/write file properties without starting Solid Edge |

Most interfaces exist twice in the type libraries: a `dispinterface Foo` (late-bound/IDispatch) and a vtable
twin `_IFooAuto`. The reference documents the dispinterface; both have the same members.

## Top-level hierarchy

```
Application                              ProgID "SolidEdge.Application"
├── Documents                            .Add(ProgID, [Template]) / .Open(path) / .Item(i) (1-based)
│   ├── PartDocument                     "SolidEdge.PartDocument"        (.par)
│   ├── SheetMetalDocument               "SolidEdge.SheetMetalDocument"  (.psm)
│   ├── AssemblyDocument                 "SolidEdge.AssemblyDocument"    (.asm)
│   ├── DraftDocument                    "SolidEdge.DraftDocument"       (.dft)
│   └── WeldmentDocument                 "SolidEdge.WeldmentDocument"    (.pwd)
├── ActiveDocument / ActiveDocumentType  (DocumentTypeConstants)
├── ActiveSelectSet, Windows, ActiveWindow.View
├── Environments, AddIns, Customization
└── settings: Visible, DisplayAlerts, DelayCompute, ScreenUpdating, Interactive
```

`DocumentTypeConstants`: 1 Part, 2 Draft, 3 Assembly, 4 SheetMetal, 5 Unknown, 6 Weldment,
7 WeldmentAssembly, 8 SyncPart, 9 SyncSheetMetal, 10 SyncAssembly, 11–13 viewer documents.

Other ProgIDs registered on this machine: `SolidEdge.FamilyOfAssembliesDocument`, `SolidEdge.ViewerDocument`,
`SolidEdge.DMPartDocument`/`DMAssemblyDocument`/`DMSheetMetalDocument`, `SolidEdge.FileProperties`,
`SolidEdge.InstallData`, `SolidEdge.SEScreenCapture`.

## Common to all documents

| Member | Notes |
|---|---|
| `Name`, `FullName`, `Path`, `Type`, `ReadOnly`, `Dirty` | identity and state |
| `Save()`, `SaveAs(NewName, …)`, `SaveCopyAs(…)`, `Close([SaveChanges])` | `SaveAs` to `.stp`/`.igs`/`.x_t`/`.pdf`/`.dxf`… exports by extension |
| `Properties` → `PropertySets` → `Properties` → `Property` | sets: `SummaryInformation`, `DocumentSummaryInformation`, `ProjectInformation`, `ExtendedSummaryInformation`, `MechanicalModeling`, `Custom`. Call `PropertySets.Save()` after edits |
| `Variables` | variable table: `.Query(pattern)`, `.Add(name, formula, [units])`, `.Edit(name, formula)`; each `variable` has `Value`, `Formula`, `Name`, `DisplayName` |
| `UnitsOfMeasure` | `FormatUnit(UnitTypeConstants, dbValue)` / `ParseUnit(UnitTypeConstants, "25 mm")` |
| `SelectSet`, `Windows`, `HighlightSets`, `AttributeQuery` | selection, views, highlighting; custom metadata via `AttributeSets` on individual objects |
| `Undo()`, `Redo()`, `Recompute()` | (part/sheet metal) |

## Part / Sheet Metal (`SolidEdgePart`)

```
PartDocument
├── RefPlanes            Item(1..3) = default Top(XY)/Right(YZ)/Front(XZ) planes; AddParallelByDistance, AddAngularByAngle…
├── RefAxes, CoordinateSystems
├── ProfileSets.Add() → ProfileSet.Profiles.Add(refPlane) → Profile     (2D sketch for a feature)
│   └── Profile: Lines2d, Arcs2d, Circles2d, BSplineCurves2d, Points2d, Relations2d, Dimensions;
│                End(ProfileValidationType) validates & closes (0 = OK)
├── Sketches (named sketches; ordered-mode)  · Sketches3D
├── Models → Model (the body; one per design body)
│   ├── base feature: Models.AddFiniteExtrudedProtrusion / AddFiniteRevolvedProtrusion / AddBaseTab / AddBodyFeature …
│   ├── feature collections: ExtrudedProtrusions, ExtrudedCutouts, RevolvedProtrusions/Cutouts, Holes, Rounds,
│   │   Chamfers, Drafts, Thinwalls, Patterns, MirrorCopies, LoftedProtrusions, SweptProtrusions, Threads,
│   │   sheet-metal: Tabs, Flanges, ContourFlanges, Bends, Hems, Dimples, Louvers… (100+ collections)
│   ├── Features (all, in order)  · Body → SolidEdgeGeometry.Body
│   └── ComputePhysicalProperties(density, accuracy, …) / GetPhysicalProperties(…)
├── Constructions (surfaces, curves, copies)   · FlatPatternModels (sheet metal)
├── HoleDataCollection, DimensionStyles, Layers, NamedViews
└── FamilyMembers, PartConfigurations
```

Ordered vs synchronous: features created through `*.Add*` APIs land in the ordered environment unless you use
the `*Sync` variants (e.g. `AddFiniteRevolvedProtrusionSync`). `MoveToSynchronous` converts. Many sync edits use
`Model.SyncLinearMove / SyncRotate` or face-based features (`FaceMoves`, `FaceRotates`, `FaceOffsets`).

## Assembly (`SolidEdgeAssembly`)

```
AssemblyDocument
├── Occurrences            AddByFilename(path), AddWithTransform(path, x,y,z, ax,ay,az), AddWithMatrix(path, matrix[16])
│   └── Occurrence         Name, OccurrenceFileName, OccurrenceDocument, Quantity, IncludeInBom, Visible,
│                          GetTransform/PutTransform, GetMatrix/PutMatrix, Move, Rotate, Replace, SubOccurrences, *SuppressionVariable
├── Relations3d            AddGround, AddPlanar, AddAxial, AddAngular, AddPoint, AddTangent, AddGear, AddRigidSet…
├── AsmRefPlanes, CoordinateSystems, Configurations, Layouts, AssemblyFeatures, AssemblyPatterns
├── PhysicalProperties, CheckInterference*, MeasureDistance, MinimumDistance
└── StructuralFrames, Pipes, WireRuns/Harnesses, AssemblyBodies
```

Relations reference geometry through `Occurrence.CreateTopologyReference(face)` or reference planes of the
occurrence (`Occurrence.OccurrenceDocument.RefPlanes`); see `Relations3d` examples in the SDK mirror.

## Draft (`SolidEdgeDraft`)

```
DraftDocument
├── Sheets → Sheet (ActiveSheet)   SheetSetup, Background, DrawingViews, Lines2d…, Dimensions, Balloons, TextBoxes
├── ModelLinks.Add(modelPath) → ModelLink
├── Sheet.DrawingViews: AddPartView(modelLink, ViewOrientationConstants, scale, x, y, PartDrawingViewTypeConstants)
│                       AddAssemblyView, AddSheetMetalView, AddByFold (projected), AddDetailView, AddDraftView…
│   └── DrawingView: Update(), ScaleFactor, RetrieveDimensions(), ModelToView/ViewToSheet, DVLines2d/DVArcs2d…
├── PartsLists, HoleTables, Tables, Blocks
└── SaveAs(".pdf" / ".dxf" / ".dwg")
```

Draft coordinates are sheet coordinates in meters (origin at the sheet's lower-left corner).

## Geometry / topology (`SolidEdgeGeometry`)

`Model.Body` → `Body`: `Faces(FeatureTopologyQueryTypeConstants)`, `Edges(...)`, `Vertices`, `Shells`, `Volume`,
`IsSolid`, `GetRange(min[3], max[3])`, `GetExactRange`, `GetFacetData` (tessellation), `GetReferenceKey`/`BindKey`
(persistent IDs). `Face`: `Area`, `GetNormal`, `GetPointAtParam`, `GetParamAtPoint`, `Geometry` (Plane, Cylinder,
Cone, Sphere, Torus, BSplineSurface). `Edge`: `GetEndPoints`, `GetLengthAtParam`, `GetParamExtents`, `StartVertex`, `EndVertex`,
`Geometry` (Line, Circle, Ellipse, BSplineCurve). Features also expose `Faces`, `Edges` (per-feature topology).

## Units

All API values are in **database units**: meters, radians, kilograms, seconds (SI). A 25 mm extrusion is `0.025`.
Use `doc.UnitsOfMeasure.ParseUnit/FormatUnit` to convert from/to the document's display units.

## Where to find things fast

* "How do I create X?" → look for `Add*` methods on the collection, e.g. [`ExtrudedProtrusions`](../api-reference/SolidEdgePart/ExtrudedProtrusions.md),
  then the same page in [`../sdk-2022/reference/SolidEdgePart/`](../sdk-2022/reference/SolidEdgePart/) for remarks and a sample.
* Enum values → [`SolidEdgeConstants/enums.md`](../api-reference/SolidEdgeConstants/enums.md) (search by member name like `igSymmetric`).
* Programmatic search → `../api-reference/json/*.json` (one file per type library, machine readable).
