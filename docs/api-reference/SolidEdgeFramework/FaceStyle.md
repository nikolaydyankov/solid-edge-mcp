<!-- SolidEdgeFramework (framewrk.tlb) -->
[SolidEdgeFramework](README.md) / FaceStyle

## FaceStyle

*dispinterface* · `{7F5EF5C0-A66F-11CE-815F-08003601E504}`

An object in the FaceStyles collection.

### Properties

| Name | Type | Access | Description |
|---|---|---|---|
| `StyleName` | `String` | read/write | Sets and returns the name of the style that is applied to the referenced object. |
| `Parent` | `String` | read/write | Returns the parent object for the referenced object. |
| `Type` | `Long` | read/write | Specifies the type of the object being referenced. |
| `Flags` | `Long` | read/write |  |
| `WireframeColorRed` | `Single` | read/write | Sets and returns the red component of the wireframe color for the referenced FaceStyle object. |
| `WireframeColorGreen` | `Single` | read/write | Sets and returns the green component of the wireframe color for the referenced FaceStyle object. |
| `WireframeColorBlue` | `Single` | read/write | Sets and returns the blue component of the wireframe color for the referenced FaceStyle object. |
| `StipplePattern` | `Long` | read/write |  |
| `StippleScale` | `Short` | read/write |  |
| `LineWidth` | `Single` | read/write | Sets and returns the line width (in paper space units) for the referenced object. |
| `WidthSpace` | `Short` | read/write |  |
| `DiffuseRed` | `Single` | read/write | Sets and returns the red component of the diffuse color for the referenced FaceStyle object. |
| `DiffuseGreen` | `Single` | read/write | Sets and returns the green component of the diffuse color for the referenced FaceStyle object. |
| `DiffuseBlue` | `Single` | read/write | Sets and returns the blue component of the diffuse color for the referenced FaceStyle object. |
| `SpecularRed` | `Single` | read/write | Sets and returns the red component of the specular color for the referenced FaceStyle object. |
| `SpecularGreen` | `Single` | read/write | Sets and returns the green component of the specular color for the referenced FaceStyle object. |
| `SpecularBlue` | `Single` | read/write | Sets and returns the blue component of the specular color for the referenced FaceStyle object. |
| `AmbientRed` | `Single` | read/write | Sets and returns the red component of the ambient color. |
| `AmbientGreen` | `Single` | read/write | Sets and returns the green component of the ambient color. |
| `AmbientBlue` | `Single` | read/write | Sets and returns the blue component of the ambient color. |
| `EmissionRed` | `Single` | read/write | Sets and returns the red component of the emission color for the referenced FaceStyle object. |
| `EmissionGreen` | `Single` | read/write | Sets and returns the green component of the emission color for the referenced FaceStyle object. |
| `EmissionBlue` | `Single` | read/write | Sets and returns the blue component of the emission color for the referenced FaceStyle object. |
| `Shininess` | `Single` | read/write | Sets and returns the shininess for the referenced FaceStyle object. |
| `Opacity` | `Single` | read/write | Sets and returns the opacity for the referenced FaceStyle object. 1 is completely opaque, and 0 is completely transparent |
| `Reflectivity` | `Single` | read/write | Sets and returns the reflectivity of the referenced FaceStyle object. Only used in advanced render modes like raytracing. |
| `Refraction` | `Single` | read/write | Sets and returns the index of refraction for the referenced FaceStyle object. Only used in advanced render modes like raytracing. |
| `CastsShadows` | `Long` | read/write | Sets and returns a flag used in the referenced FaceStyle object. If the flag is true, the referenced object will cast shadows on other objects. |
| `AcceptsShadows` | `Long` | read/write | Sets and returns a flag used in the referenced FaceStyle object. If the flag is true, other objects will cast shadows on the referenced object. |
| `TextureFileName` | `String` | read/write | Sets and returns the file name of the texture map used in the referenced FaceStyle object. |
| `TextureTransparent` | `Long` | read/write | Sets and returns a flag used on the texture map in the referenced FaceStyle object. If the flag is true, the texture will be transparent wherever its pixels are the transparent color, otherwise the texture will be completely opaque. |
| `TextureTransparentColorRed` | `Single` | read/write | Sets and returns the red component of the color that will be transparent in the texture map. |
| `TextureTransparentColorGreen` | `Single` | read/write | Sets and returns the green component of the color that will be transparent in the texture map. |
| `TextureTransparentColorBlue` | `Single` | read/write | Sets and returns the blue component of the color that will be transparent in the texture map. |
| `TextureUnits` | `Int` | read/write | Sets and returns the units used for texture scaling. When it is set to 1, the scaling factors will be in world coordinates, which are the default. When it is set to 2, the scaling is in surface coordinates. |
| `TextureScaleX` | `Single` | read/write | Sets and returns the x scaling factor of the texture map used in the referenced FaceStyle object. |
| `TextureScaleY` | `Single` | read/write | Sets and returns the y scaling factor of the texture map used in the referenced FaceStyle object. |
| `TextureOffsetX` | `Single` | read/write | Sets and returns the x offset of the texture map used in the referenced FaceStyle object. |
| `TextureOffsetY` | `Single` | read/write | Sets and returns the y offset of the texture map used in the referenced FaceStyle object. |
| `TextureMirrorX` | `Long` | read/write | Sets and returns a flag used on the texture map in the referenced FaceStyle object. If the flag is true, the texture will be mirrored along the x axis. |
| `TextureMirrorY` | `Long` | read/write | Sets and returns a flag used on the texture map in the referenced FaceStyle object. If the flag is true, the texture will be mirrored along the y axis. |
| `TextureRotation` | `Single` | read/write | Sets and returns the rotation of the texture map used in the referenced FaceStyle object, in degrees. |
| `TextureWeight` | `Single` | read/write | Sets and returns the weight of the texture map used in the referenced FaceStyle object. If weight is 1, the object's color comes entirely from the texture, and when weight is 0, the object's color comes entirely from the diffuse color. |
| `BumpmapFileName` | `String` | read/write | Sets and returns the file name of the bump map used in the referenced FaceStyle object. |
| `BumpmapUnits` | `Int` | read/write | Sets and Returns the units used for bump map scaling. When it is set to 1, the scaling factors will be in world coordinates, which are the default. When it is set to 2, the scaling is in surface coordinates. |
| `BumpmapScaleX` | `Single` | read/write | Sets and returns the x scaling factor of the bump map used in the referenced FaceStyle object. |
| `BumpmapScaleY` | `Single` | read/write | Sets and returns the y scaling factor of the bump map used in the referenced FaceStyle object. |
| `BumpmapOffsetX` | `Single` | read/write | Sets and returns the x offset of the bump map used in the referenced FaceStyle object. |
| `BumpmapOffsetY` | `Single` | read/write | Sets and returns the y offset of the bump map used in the referenced FaceStyle object. |
| `BumpmapMirrorX` | `Long` | read/write | Sets and returns a flag used on the bump map in the referenced FaceStyle object. If the flag is true, the bump map will be mirrored along the x axis. |
| `BumpmapMirrorY` | `Long` | read/write | Sets and returns a flag used on the bump map in the referenced FaceStyle object. If the flag is true, the bump map will be mirrored along the y axis. |
| `BumpmapRotation` | `Single` | read/write | Sets and returns the rotation of the bump map used in the referenced FaceStyle object, in degrees. |
| `BumpmapHeight` | `Single` | read/write | Sets and returns the apparent height of the bumps in the bump map used in the referenced FaceStyle object. If height is 0, the bumps have no apparent height. A typical value for height is 1. |
| `BumpmapInvert` | `Long` | read/write | Sets and returns a flag used on the bump map in the referenced FaceStyle object. If the flag is true, the bump map's bumps will invert, so that the high points will look like holes instead of bumps. |
| `SkyboxType` | [SeSkyboxType](enums.md#seskyboxtype) | read/write | Sets and returns the type of skybox used in the referenced FaceStyle object. |
| `SkyboxAzimuth` | `Single` | read/write | Sets and returns the azimuth of the skybox used in the referenced FaceStyle object. |
| `SkyboxAltitude` | `Single` | read/write | Sets and returns the altitude of the skybox used in the referenced FaceStyle object. |
| `SkyboxRoll` | `Single` | read/write | Sets and returns the roll of the skybox used in the referenced FaceStyle object. |
| `SkyboxConeAngle` | `Single` | read/write | Sets and returns the cone angle of the skybox used in the referenced FaceStyle object. |
| `StyleID` | `Long` | read-only | Returns the ID number of the referenced style object. |
| `AutomaticShaderType` | `Long` | read-only | Return the automatic shader type |
| `ShaderType` | `Long` | read/write | Shader type |
| `AttributeSets` | `Object` | read-only | Returns the AttributeSets collection object for the referenced object. |
| `IsAttributeSetPresent(Name As String)` | `Boolean` | read-only | Returns True if a specified Attribute Set exists on the referenced object. |
| `RenderModeType` | [SeRenderModeType](enums.md#serendermodetype) | read/write |  |
| `PointSize` | `Single` | read/write |  |
| `PointSizeSpace` | [SeRenderSpaceType](enums.md#serenderspacetype) | read/write |  |
| `TextureFileNameEx` | `String` | read-only | Returns the resolved file name of the texture map used in the referenced FaceStyle object. |
| `Material` | `String` | read/write | Material definition associated with the referenced FaceStyle object |

### Methods

| Signature | Returns | Description |
|---|---|---|
| `BeginPropertyBuffer()` | `void` |  |
| `FlushPropertyBuffer()` | `void` | Flushes the property buffer for the referenced FaceStyle or ViewStyle object. |
| `HasWireframeProperties([out] pbResult As Int*)` | `void` |  |
| `HasSurfaceProperties([out] pbResult As Int*)` | `void` |  |
| `ClearWireframeProperties()` | `void` | Clears the wireframe properties for the referenced FaceStyle object. |
| `ClearSurfaceProperties()` | `void` | Clears the surface properties for the referenced FaceStyle object. |
| `GetWireframeColor([out] pfRed As Single*, [out] pfGreen As Single*, [out] pfBlue As Single*)` | `void` | Returns the wireframe color for the referenced FaceStyle object. |
| `SetWireframeColor(fRed As Single, fGreen As Single, fBlue As Single)` | `void` | Sets the wireframe color for the referenced FaceStyle object. |
| `GetDiffuse([out] pfRed As Single*, [out] pfGreen As Single*, [out] pfBlue As Single*)` | `void` | Returns the red, green, and blue components of the diffuse color for the referenced FaceStyle object. |
| `SetDiffuse(fRed As Single, fGreen As Single, fBlue As Single)` | `void` | Sets the diffuse light for the referenced FaceStyle object. |
| `GetSpecular([out] pfRed As Single*, [out] pfGreen As Single*, [out] pfBlue As Single*)` | `void` | Returns the red, green, and blue components of the specular color for the referenced FaceStyle object. |
| `SetSpecular(fRed As Single, fGreen As Single, fBlue As Single)` | `void` | Sets the red, green, and blue components of the specular color for the referenced FaceStyle object. |
| `GetAmbient([out] pfRed As Single*, [out] pfGreen As Single*, [out] pfBlue As Single*)` | `void` | Returns the red, green, and blue components of the ambient light for the referenced FaceStyle object. |
| `SetAmbient(fRed As Single, fGreen As Single, fBlue As Single)` | `void` | Sets the red, green, and blue components of the ambient light for the referenced FaceStyle object. |
| `GetEmission([out] pfRed As Single*, [out] pfGreen As Single*, [out] pfBlue As Single*)` | `void` | Returns the red, green, and blue components of the emission light for the referenced FaceStyle object. |
| `SetEmission(fRed As Single, fGreen As Single, fBlue As Single)` | `void` | Sets the red, green, and blue components of the emission light for the referenced FaceStyle object. |
| `Delete()` | `void` | Deletes the referenced object. |
| `Detach()` | `void` | Detach FaceStyle object from other objects. |
| `GetTextureTransparentColor([out] pfRed As Single*, [out] pfGreen As Single*, [out] pfBlue As Single*)` | `void` | Returns the RGB color that will be transparent in the texture map. |
| `SetTextureTransparentColor(fRed As Single, fGreen As Single, fBlue As Single)` | `void` | Sets the RGB color that will be transparent in the texture map. |
| `GetTextureScale([out] pfXScale As Single*, [out] pfYScale As Single*)` | `void` | Returns the x and y scaling factors of the texture map used in the referenced FaceStyle object. |
| `SetTextureScale(fXScale As Single, fYScale As Single)` | `void` | Sets the x and y scaling factors of the texture map used in the referenced FaceStyle object. |
| `GetTextureOffset([out] pfXOffset As Single*, [out] pfYOffset As Single*)` | `void` | Returns the x and y offsets of the texture map used in the referenced FaceStyle object. |
| `SetTextureOffset(fXOffset As Single, fYOffset As Single)` | `void` | Sets the x and y offsets of the texture map used in the referenced FaceStyle object. |
| `GetBumpmapScale([out] pfXScale As Single*, [out] pfYScale As Single*)` | `void` | Returns the x and y scaling factors of the bump map used in the referenced FaceStyle object. |
| `SetBumpmapScale(fXScale As Single, fYScale As Single)` | `void` | Sets the x and y scaling factors of the bump map used in the referenced FaceStyle object. |
| `GetBumpmapOffset([out] pfXOffset As Single*, [out] pfYOffset As Single*)` | `void` | Returns the x and y offsets of the bump map used in the referenced FaceStyle object. |
| `SetBumpmapOffset(fXOffset As Single, fYOffset As Single)` | `void` | Sets the x and y offsets of the bump map used in the referenced FaceStyle object. |
| `SetSkyboxSkyFile(sFilename As String)` | `void` | Sets the name of the sky file used to define the skybox in the referenced FaceStyle object. |
| `SetSkyboxSideFilename(nSide As Int, sFilename As String)` | `void` | Sets the file name of the image used on one side of the skybox in the referenced FaceStyle object. |
| `GetSkyboxSideFilename(nSide As Int)` | `String` | Returns the file name of the image used on one side of the skybox in the referenced FaceStyle object. |
| `SkyboxClear(nSide As Int)` | `void` | Clears the image from one side of the skybox in the referenced FaceStyle object. |
| `SkyboxClearAll()` | `void` | Clears the images from all sides of the skybox in the referenced FaceStyle object. |
| `GetSkyboxOrientation([out] pfxDirection As Single*, [out] pfyDirection As Single*, [out] pfzDirection As Single*, [out] pfxUp As Single*, [out] pfyUp As Single*, [out] pfzUp As Single*, [out] pfFieldOfView As Single*)` | `void` | Returns the orientation of the skybox used in the referenced ViewStyle object. |
| `SetSkyboxOrientation(fxDirection As Single, fyDirection As Single, fzDirection As Single, fxUp As Single, fyUp As Single, fzUp As Single, fFieldOfView As Single)` | `void` | Sets the orientation of the skybox used in the referenced ViewStyle object. |
| `GetVersion(eVersion As Int)` | `Long` | Returns the specified version number |
| `SetVersion(eVersion As Int, nVersion As Long)` | `void` | Sets the specified version number (if writable) |
| `GetShaderData([out] pnId As Int*, [out] peType As Long*, [out] pnHints As Long*)` | `void` | Returns the shader data |
| `SetShaderData(eType As Long, nHints As Long)` | `void` | Sets the shader data |
| `ResetSkyboxOrientation()` | `void` |  |
| `DeleteSkybox()` | `void` |  |
| `HasPointProperties([out] pbResult As Int*)` | `void` |  |
| `ClearPointProperties()` | `void` | Clears the point properties for the referenced FaceStyle object. |
| `GetPointOptions([out] peShape As SeRenderShapeType*, [out] peFillMode As SeRenderFillMode*, [out] peShadeMode As SeRenderShadeMode*)` | `void` |  |
| `SetPointOptions(eShape As SeRenderShapeType, eFillMode As SeRenderFillMode, eShadeMode As SeRenderShadeMode)` | `void` |  |
| `GetPointColor([out] pfRed As Single*, [out] pfGreen As Single*, [out] pfBlue As Single*)` | `void` |  |
| `SetPointColor(fRed As Single, fGreen As Single, fBlue As Single)` | `void` |  |
| `GetMaterial([out] psMaterial As String*, eMode As SeRenderMaterialGetMode)` | `void` | Material definition associated with the referenced FaceStyle object |
| `SetMaterial(sMaterial As String, eMode As SeRenderMaterialSetMode)` | `void` | Material definition associated with the referenced FaceStyle object |
