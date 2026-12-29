# A custom 3D asset, from Blender to a page

Blender is the tool for an asset no library has. If a library has it, use the library: `free-assets.md` lists the ones that are free to ship, and adapting a model that already exists is a day less work than making one.

Everything below is the route for one object that will sit on a page. The manual pages behind it are the current Blender manual: the glTF exporter, the decimate modifier, and render baking.

## What to model, and what not to

**Model the silhouette and what the camera sees.** If the shot is three quarters from the front, the back of the object is a rumour.

Do not model:

- Interior geometry, or any face that is never in frame.
- Screws, seams, labels and detail that lands under two pixels on screen.
- Text. Set it in HTML, or bake it into the texture. Never model it.
- Anything a texture can suggest: stitching, grain, panel lines, dirt.

**Blender's licence is not your problem, and that is the good news.** Blender is GPL, and the licence page says it plainly: free to use, free to change, free to sell your work. The GPL covers the software. The model you make in it is yours.

## Budget before you model

| Role on the page | Triangles | Texture | File |
| --- | --- | --- | --- |
| Decoration, phone first | under 5,000 | 512 or 1024 | under 300KB |
| Hero object | 5,000 to 15,000 | 1024 | under 800KB |
| Product viewer, desktop first | 15,000 to 50,000 | 2048 | 1 to 2MB |
| Turntable, one object, long look | up to 80,000 | 2048 | 2 to 4MB |

Above these numbers the page stops being a page. A raw sculpt with 4k textures exports at 40 to 100MB, and that does not load on a phone: it drops frames, it heats the device, and on a slow connection it never arrives.

## Material: bake it, do not ship the node tree

A procedural material is a Blender graph. glTF cannot carry it. Export it raw and you get a grey object.

1. Model with one simple material, so the shapes stay readable.
2. UV unwrap. Smart project is fine for hard surface; a seam-heavy unwrap is not worth an afternoon on a hero prop.
3. Bake to images with Cycles: base colour, roughness, normal, and ambient occlusion.
4. Pack metallic and roughness into one image the way glTF expects: roughness in green, metallic in blue. The exporter recognises a Separate RGB node feeding Roughness from green and Metallic from blue, and then copies the image through untouched.
5. Bake the normal map in tangent space with +Y up. That is the only normal map type glTF supports.
6. If the surface has a coat, keep it in the Principled BSDF clearcoat input, which exports as the clearcoat extension. Do not fake it with a glossy map.

The result is three or four images instead of a node tree, and the same object on every device.

## Cut the mesh down

- **Decimate modifier, collapse mode.** Set a ratio, apply, then look at the silhouette from the camera angle, not from the front viewport. Detail dies first at the edge of the outline.
- **Delete what the camera cannot see** before decimating, so the budget goes where it is visible.
- **Weld and remove doubles first.** A messy mesh decimates into a mess.
- **One object, one material.** Every extra material is another draw call, and every extra object is another transform.

## Export

File, then Import/Export, then glTF 2.0. The settings that matter:

- **GLB**, one file, not glTF with loose files beside it.
- **Apply modifiers**, so the decimate and any bevel are real in the export.
- **+Y up**, the default, because that is what the web expects.
- **Selected objects only**, so the scene's lights and camera do not travel with the asset.
- **Images as PNG or JPEG.** glTF requires those two, and the exporter converts anything else, which costs export time.
- **Instances** export through the mesh GPU instancing extension when you enable it. Useful for repeats, not for one hero object.

## Compress after export

- **Geometry:** Draco, Apache licensed, or meshoptimizer, MIT. Expect five to ten times smaller on a mesh, and a decoder in the runtime.
- **Textures:** convert the baked images to WebP or KTX2. A 1024 PNG of a normal map is often larger than the mesh.
- **Then look at it again.** Compression shows on normal maps first: banding, faceted shading, a plastic sheen on curves.

## Lighting happens in the scene, not in the model

The most common mistake after a good export is baking the light into the model. If the light is in the texture, the object cannot be relit to match the page, and it will always look like a visitor from another design.

- Light the object in the page's scene: one key light, a fill, and an environment map for reflections.
- Add a contact shadow in the scene, either a shadow map or a soft blurred plane under the object. An object with no shadow under it reads as pasted on.
- Match the light direction to the page's other light cues, including the shadows on the cards and buttons.

## Getting it onto the page

1. Load it after the page is usable. The heading, the text and the button come first.
2. Show a poster in the object's exact box while it loads, so nothing jumps when the canvas arrives.
3. Cap the pixel ratio at 2.
4. Pause the render loop when the section is off screen and when the tab is hidden.
5. Set one environment for reflections, and keep it the same across the site so objects agree with each other.

## When it is still too heavy

In this order:

1. **Simplify.** Halve the triangles and the texture. Most hero objects survive it.
2. **Drop the texture set.** A flat material with a good light and a rim reads better than a muddy 2k bake at 300KB.
3. **Render it instead.** One still, or a short image sequence for a turntable, delivered as WebP frames. Twelve frames at 60KB is smaller than most models and looks better than a bad one.
4. **Desktop only.** Serve the scene above a width and a memory threshold, and the still below it. Say so in the code, so the next person knows it was a decision.
5. **Drop it.** If none of the above fits the budget, either the section works without the object, or it does not deserve the object.

A raw Blender export breaks a phone page. The number that matters is the one on the phone, not the one on your laptop.
