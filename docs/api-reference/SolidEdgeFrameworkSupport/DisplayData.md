<!-- SolidEdgeFrameworkSupport (fwksupp.tlb) -->
[SolidEdgeFrameworkSupport](README.md) / DisplayData

## DisplayData

*dispinterface* · `{47CAC844-8004-4807-81A9-F76DDEEEE1F1}`

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetLineCount()` | `Long` |  |
| `GetLineAtIndex(Index As Long, [out] StartX As Double*, [out] StartY As Double*, [out] StartZ As Double*, [out] EndX As Double*, [out] EndY As Double*, [out] EndZ As Double*)` | `void` |  |
| `GetArcCount()` | `Long` |  |
| `GetArcAtIndex(Index As Long, [out] StartX As Double*, [out] StartY As Double*, [out] StartZ As Double*, [out] MidX As Double*, [out] MidY As Double*, [out] MidZ As Double*, [out] EndX As Double*, [out] EndY As Double*, [out] EndZ As Double*)` | `void` |  |
| `GetTerminatorCount()` | `Long` |  |
| `GetTerminatorAtIndex(Index As Long, [out] TermType As DimTermTypeConstants*, [out] IsFilled As Boolean*, [out] OriginX As Double*, [out] OriginY As Double*, [out] OriginZ As Double*, [out] Point1X As Double*, [out] Point1Y As Double*, [out] Point1Z As Double*, [out] Point2X As Double*, [out] Point2Y As Double*, [out] Point2Z As Double*, [out] Radius As Double*)` | `void` |  |
| `GetTextCount()` | `Long` |  |
| `GetTextAtIndex(Index As Long, [out] TextString As String*, [out] OriginX As Double*, [out] OriginY As Double*, [out] OriginZ As Double*, [out] X_DirX As Double*, [out] X_DirY As Double*, [out] X_DirZ As Double*, [out] Z_DirX As Double*, [out] Z_DirY As Double*, [out] Z_DirZ As Double*)` | `void` |  |
| `GetTextAndFontAtIndex(Index As Long, [out] TextString As String*, [out] FontName As String*, [out] OriginX As Double*, [out] OriginY As Double*, [out] OriginZ As Double*, [out] X_DirX As Double*, [out] X_DirY As Double*, [out] X_DirZ As Double*, [out] Z_DirX As Double*, [out] Z_DirY As Double*, [out] Z_DirZ As Double*)` | `void` |  |
| `GetEllipseCount()` | `Long` |  |
| `GetEllipseAtIndex(Index As Long, [out] CenterX As Double*, [out] CenterY As Double*, [out] CenterZ As Double*, [out] MajorX As Double*, [out] MajorY As Double*, [out] MajorZ As Double*, [out] MinorX As Double*, [out] MinorY As Double*, [out] MinorZ As Double*)` | `void` |  |
| `GetLinestringCount()` | `Long` |  |
| `GetLinestringSizeAtIndex(Index As Long)` | `Long` |  |
| `GetLinestringAtIndex(Index As Long, [out] nLinestrSize As Long*, [in,out] Vertices As SAFEARRAY(Double)*)` | `void` |  |
| `GetTextAtIndexEx(Index As Long, [out] TextString As String*, [out] OriginX As Double*, [out] OriginY As Double*, [out] OriginZ As Double*, [out] X_DirX As Double*, [out] X_DirY As Double*, [out] X_DirZ As Double*, [out] Z_DirX As Double*, [out] Z_DirY As Double*, [out] Z_DirZ As Double*)` | `void` |  |
| `GetTextAndFontAtIndexEx(Index As Long, [out] TextString As String*, [out] FontName As String*, [out] OriginX As Double*, [out] OriginY As Double*, [out] OriginZ As Double*, [out] X_DirX As Double*, [out] X_DirY As Double*, [out] X_DirZ As Double*, [out] Z_DirX As Double*, [out] Z_DirY As Double*, [out] Z_DirZ As Double*)` | `void` |  |
| `GetTextCountEx()` | `Long` |  |
