<!-- SolidEdgePart (Part.tlb) -->
[SolidEdgePart](README.md) / Plot

## Plot

*dispinterface* · `{3872521F-89AB-483A-A883-07921E0BE24F}`

Study Owner Interface

### Methods

| Signature | Returns | Description |
|---|---|---|
| `GetPlotType([out] nPlotType As Int*)` | `void` | Get plot object type. |
| `GetMinMaxValues([out] nMaxValue As Double*, [out] nMinValue As Double*)` | `void` | Get minimun and maximum stress/displacement values. |
| `GetXYZLocationsOfMaxValue([out] nValAtX As Double*, [out] nValAtY As Double*, [out] nValAtZ As Double*)` | `void` | Get maximum values at X, Y and Z locations. |
| `GetXYZLocationsOfMinValue([out] nValAtX As Double*, [out] nValAtY As Double*, [out] nValAtZ As Double*)` | `void` | Get minimum values at X, Y and Z locations. |
| `GetMaxNodeOnBody(nBodyID As Int, [out] nNodeID As Int*, [out] dNodelocAtX As Double*, [out] dNodelocAtY As Double*, [out] dNodelocAtZ As Double*)` | `void` | Gets the node with maximum value on the given body. |
| `GetMinNodeOnBody(nBodyID As Int, [out] nNodeID As Int*, [out] dNodelocAtX As Double*, [out] dNodelocAtY As Double*, [out] dNodelocAtZ As Double*)` | `void` | Gets the node with minimum value on the given body. |
| `GetMaxNodeOnSurface(nBodyID As Int, [out] nNodeID As Int*, [out] dNodelocAtX As Double*, [out] dNodelocAtY As Double*, [out] dNodelocAtZ As Double*)` | `void` | Gets the node with maximum value on the given surface. |
| `GetMinNodeOnSurface(nBodyID As Int, [out] nNodeID As Int*, [out] dNodelocAtX As Double*, [out] dNodelocAtY As Double*, [out] dNodelocAtZ As Double*)` | `void` | Gets the node with minimum value on the given surface. |
| `GetNearestNode(dInputNodeLocX As Double, dInputNodeLocY As Double, dInputNodeLocZ As Double, [out] nNodeID As Int*, [out] dNodelocAtX As Double*, [out] dNodelocAtY As Double*, [out] dNodelocAtZ As Double*)` | `void` | Returns the data on the node nearest to xyz. In the case of a tie, the first node found should be used. |
| `GetNodesOnFace(pGeomFaceProxy As Object, [out] pNodeID As SAFEARRAY(Double)*, [out] pNodeLocX As SAFEARRAY(Double)*, [out] pNodeLocY As SAFEARRAY(Double)*, [out] pNodeLocZ As SAFEARRAY(Double)*, [out] pNodeValMax As SAFEARRAY(Double)*, [out] pNodeValMin As SAFEARRAY(Double)*)` | `void` | Returns all the Nodes on a given face as an array or list |
| `SavePlotAsImage(bstrImageFilePath As String, pDocument As Object)` | `void` | Save plot display as an image to given location. |
| `SavePlotAsMovie(bstrMovieFilePath As String, pDocument As Object)` | `void` | Save plot animation as a movie to given location. |
| `GetNodesOnEdge(pGeomEdgeProxy As Object, [out] pNodeID As SAFEARRAY(Double)*, [out] pNodeLocX As SAFEARRAY(Double)*, [out] pNodeLocY As SAFEARRAY(Double)*, [out] pNodeLocZ As SAFEARRAY(Double)*, [out] pNodeValMax As SAFEARRAY(Double)*, [out] pNodeValMin As SAFEARRAY(Double)*)` | `void` | Returns all the Nodes on a given edge as an array or list |
| `GetMaxNodeOnEdge(pGeomEdgeProxy As Object, [out] dMaxValue As Double*, [out] nNodeID As Int*, [out] dNodelocAtX As Double*, [out] dNodelocAtY As Double*, [out] dNodelocAtZ As Double*)` | `void` | Gets the node with maximum value on the given edge. |
| `GetMinNodeOnEdge(pGeomEdgeProxy As Object, [out] dMinValue As Double*, [out] nNodeID As Int*, [out] dNodelocAtX As Double*, [out] dNodelocAtY As Double*, [out] dNodelocAtZ As Double*)` | `void` | Gets the node with minimum value on the given edge. |
