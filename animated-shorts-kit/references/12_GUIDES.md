# Cẩm nang dựng và sửa cảnh

## Bố cục và chuyển động

Đặt điểm nhìn bằng độ tương phản, vị trí và hướng của chủ thể. Tách tiền cảnh, chủ thể và hậu cảnh. Lập thời điểm bắt đầu, tăng tốc, đạt đỉnh và kết thúc cho mỗi chuyển động. Chọn nguồn sáng theo không gian và kiểm tra hình ảnh ở góc máy sẽ xuất.

## Khi hình ảnh khác bản tham chiếu

Kiểm tra bố cục trước, sau đó kiểm ánh sáng, vật liệu và chuyển động. Dựng lại cùng một khung hình sau mỗi thay đổi có chủ đích để xác định nguyên nhân. Với cảnh thiếu mô hình hoặc kỹ thuật, chọn hình khối đơn giản để chứng minh bố cục trước rồi thay tài sản khi đã có.

Tài liệu gốc nằm ở mục G10 và G11 của `finn-x-blender-mcp.md`.

## Nguyên văn G10

# Craft and techniques

Background knowledge for building shots well: how to write the reference-frame prompt, camera and lighting craft, motion timing, and the Blender techniques the extended library needs. `§ G01` covers the core build and render steps; this file adds to it and does not replace it.

## Contents

- Writing the reference-frame prompt
- Camera and lens
- Lighting
- Motion and timing
- Blender version traps
- Colour management
- Clean renders in less time
- Transparent backgrounds (overlays)
- Seamless loops
- Physics
- Many objects
- Images and video inside a shot
- Photographs with depth
- Maps and terrain
- Data shots
- Vertical video

## Writing the reference-frame prompt

The reference frame is a target for the build, so two things matter: the image model must follow the prompt, and Blender must be able to build what comes back.

**Order.** Work from wide to narrow: the setting and backdrop, then the subject, then the details, then the constraints. State what the image is for at the start ("a single frame from a cinematic 3D animation, 16:9") because that sets the level of polish.

**Be concrete.** Name materials, textures, light direction and colour: "brushed aluminium with fine scratches, soft light from the upper left" works; "premium" and "cinematic" on their own do not. For low-light and atmospheric scenes, describe scale, atmosphere and colour instead of mood words.

**Text.** Put every word that must appear in quotes, and say where it sits and what kind of type it is. Ask for no other text. Dense or small text needs the higher quality setting. Read every word in the result; image models misspell.

**Reference images.** When passing more than one, number them and give each a job: "Image 1: layout to follow. Image 2: colour and lighting only." Say how they combine.

**Constraints.** Say what must not appear: real logos, brand names, watermarks, extra labels.

**Changes.** To revise, feed the last result back in and ask for one change at a time, in the form "change only X; keep everything else the same". Restate anything critical if it starts to drift.

**Keep it buildable.** A frame that shows realistic crowds, flowing hair, splashing liquid or a detailed creature promises something the build may not deliver in the render budget. If the approved frame contains something like that, say so before building and agree how it will be handled (a supplied model, a simpler treatment, or leaving it out).

**Images made to be used inside the shot** (labels, covers, photos, screens) are different from the reference frame: ask for them flat-on, evenly lit, with no perspective and no cast shadows, and filling the frame, so they work as textures. For a cut-out, set the transparent background option on the tool; asking in words alone can produce a drawn checkerboard instead of real transparency.

## Camera and lens

Focal length changes how a subject feels, not only how big it is.

| Lens | Look | Use it for |
|---|---|---|
| 18 to 28 mm (wide) | Deep space, strong perspective, near things loom | Landscapes, cities, large sets, a sense of scale |
| 35 to 50 mm (normal) | Close to how the eye sees | Rooms, desks, people in a space |
| 85 to 135 mm (long) | Flattened perspective, soft backgrounds, true proportions | Products, objects, faces, charts, anything whose shape must not distort |
| 200 mm and up, from far away | Almost no perspective | Miniature and isometric looks, while keeping shallow focus |

- Wide lenses close to a subject bulge it. Products and charts want a long lens.
- Camera height carries meaning: low looks up and makes a subject imposing; high looks down and makes it small or observed; eye level is neutral.
- Compose with the text in mind. Leave clear, quiet space where labels and titles will go, and put the subject off-centre when a title shares the frame.
- One move per shot, with a reason: push in to say "this matters", orbit to show form, travel sideways for a journey or a sequence, rise to reveal scale. Combining a push with a slight drift is fine; three moves at once is restless.
- Ease every camera move in and out. A move that starts and stops at full speed looks mechanical.
- Foreground objects passing close to the lens are the cheapest way to get depth.

## Lighting

- Start with a key light that has a clear direction, add a rim or backlight to separate the subject from the background, then just enough fill that shadows hold detail. Add practical lights (lamps, screens, bulbs) that appear in frame and justify the light.
- Size of the source sets the mood: large and soft for products, faces and calm; small and hard for drama, texture and long shadows.
- Raking light (low, from the side) is what reveals texture on paper, stone, fabric and terrain. Front light flattens it.
- Glossy and metal objects show what surrounds them. Light them by placing large soft shapes where the surface will reflect them, not by pointing lamps at them.
- Warm against cool gives depth with no extra geometry: a warm key with cool shadows, or the reverse.
- Dark is not the same as unlit. In a dark shot, the subject's edges and its key features still read clearly.

## Motion and timing

At 30 frames a second:

| Move | Frames | Notes |
|---|---|---|
| Pop-in or pop-out of a small element | 8 to 12 | Exits a little quicker than entrances |
| Overshoot | Past the target by 5 to 10 percent | Then settle in 4 to 6 frames |
| Stagger between items in a group | 3 to 6 | Cap the whole group at about a second |
| Flicker-on | 3 or 4 on/off steps over 6 to 10 frames | Then hold |
| A line drawing on | 15 to 30 | Longer for long routes |
| Hold for readable text | About 1 second for a short label, longer for a sentence | Text should be readable twice over |

- Nothing starts or stops instantly unless it is meant to snap. Ease in and out.
- A small counter-move before a big one (anticipation) and a little carry-on after it (follow-through) make motion feel physical.
- People can follow about four moving things at once. Past that, motion becomes texture. Decide what the eye should follow at each moment and keep the rest still or slow.
- Give every shot a moment of stillness at the end. The edit needs somewhere to cut.

## Blender version traps

Code written from memory often targets an older Blender. As of late 2026 the current release is 5.3, with 5.2 as the long-term support version, and several things changed on the way there. Check `bpy.app.version` and look calls up when unsure.

- **Animation curves.** From 5.0, an action no longer has `fcurves` directly; curves live in a channelbag for the action's slot. Setting keyframes with `keyframe_insert` works everywhere. To reach the curves (to change interpolation, for example):

```python
def fcurves_of(obj):
    ad = obj.animation_data
    if not ad or not ad.action:
        return []
    if hasattr(ad.action, "fcurves"):                 # Blender 4.x
        return list(ad.action.fcurves)
    from bpy_extras import anim_utils                 # Blender 5.x
    bag = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)
    return list(bag.fcurves) if bag else []
```

- **Compositor.** From 5.0 the compositor tree is no longer `scene.node_tree`; it is a node group assigned to `scene.compositing_node_group`, and the output node changed with it. Look up the current setup before adding bloom or a grade.
- **Material sockets.** The Principled shader's inputs were renamed in 4.0 (for example "Emission" became "Emission Color", "Transmission" became "Transmission Weight"). Read the socket names from the node instead of assuming them.
- **Colour.** AgX replaced Filmic as the default view transform in 4.0.

When a call fails with an attribute error, it is usually one of these. Look it up; do not guess a second spelling.

## Colour management

- AgX is the right view transform for photoreal scenes: it handles very bright light gracefully and gives a filmed look. Pick one of its contrast looks if the frame feels flat.
- AgX also shifts colours, and desaturates very bright ones. When an exact colour matters (a brand colour, a logo, interface elements that must match a reference), use the Standard view transform, or check the rendered colour against the target value and adjust.
- Images that carry data instead of colour (bump, roughness, height maps) must be set to non-colour, or they will be read wrongly.

## Clean renders in less time

- Use adaptive sampling with a noise threshold and let the denoiser finish the job. A threshold around 0.01 is clean; 0.03 to 0.05 with denoising is a sensible place to start when the budget is tight.
- Give the denoiser the albedo and normal passes; it keeps far more detail than with colour alone.
- If denoised frames shimmer or crawl from frame to frame, the samples are too low for animation. Raise them a step.
- Cap light bounces at what the scene needs. Dark, moody scenes rarely need many diffuse bounces; glass needs enough transmission and transparent bounces to see through every layer.
- Clamp indirect light to remove stray bright pixels.
- Turn on persistent data for animations where the scene does not change much between frames, so Blender does not rebuild everything each frame.
- Volumes are the most expensive thing in most of these shots. Keep haze thin and confined to where the camera sees it.

## Transparent backgrounds (overlays)

For anything meant to sit over other footage:

- Turn on transparent film in the render settings, and save frames as PNG with the colour mode set to RGBA.
- A normal H.264 MP4 cannot hold transparency. Deliver the PNG sequence, and if a single file is wanted, encode one that can, for example ProRes 4444:

```
ffmpeg -framerate 30 -i frames/frame_%04d.png -c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le overlay.mov
```

- Leave out everything that belongs to a scene: backdrop, floor, haze, vignette, grain.
- Glow added in the compositor often stops dead at the edge of the object's transparency. Build soft glow as real geometry or check that it carries into the transparent area.
- Always test one frame over a bright image and over a dark one. Dark fringes show on bright footage, light fringes on dark.

## Seamless loops

A loop works when frame N+1 would be identical to frame 1.

- Every animated value completes a whole number of cycles in exactly N frames: whole turns for rotations, sine waves whose period divides N.
- Use linear interpolation for anything cycling. Eased keyframes slow down at the join and give the loop away.
- To loop a moving texture, move its coordinates around a circle so they return to the start, instead of sliding them in a straight line.
- Render frames 1 to N only. Rendering frame N+1 as well doubles the join frame and causes a stutter.
- Check by rendering frame 1 and frame N+1 as stills and comparing them; they should match.

## Physics

Simulations (falling, colliding, cloth, particles) are the least predictable part of a build.

- Apply scale to every object before simulating; unapplied scale is the usual cause of objects that jitter or fly apart.
- Things that should stay still until hit need to start deactivated.
- Bake the simulation to its cache, then save the file. Bake before rendering: an unbaked simulation can come out differently each time, and a separate background render will not match what was approved, or will not move at all.
- If the timing is wrong for the clip, change the setup (count, spacing, mass, start time), clear the bake, and bake again. Do not try to retime a bake by hand.
- Raise simulation steps if fast objects pass through each other.
- When a simulation will not behave after two attempts, fake it with keyframes. A staggered, eased, hand-keyed fall often looks better than a bad simulation and always renders the same.

## Many objects

Crowds, cities, crystals, notes in a stack, nodes in a network.

- Make one object and instance it; do not make thousands of separate copies. Instances share their mesh, so memory and render time stay low.
- Vary instances by rotation, scale and a random value fed into the material, so they do not look cloned.
- Use a low-detail version for anything small in frame.
- Light many small things (windows, screens, nodes) with emissive materials or textures, not with one lamp each. Thousands of lamps make noise and long renders.
- When a count matters ("exactly 100, exactly 10 lit"), count in code and print the result before rendering.

## Images and video inside a shot

- Put the user's image on a plane or screen as an emissive texture when it should glow (a screen, a light box), or as an ordinary surface when it should take the scene's light (a print, a poster).
- Never stretch artwork to fit. Fit by cropping, and keep the aspect ratio.
- For video on a screen, use a movie texture with auto-refresh on, and set its frame range and offset so it starts where the shot starts. Check the first rendered frames to confirm it is playing.
- Blender plays a clip one clip-frame per scene-frame. A 24 or 25 fps clip in a 30 fps scene runs fast. Convert the clip to 30 fps first if speed matters.
- Balance a screen's brightness against the room: bright enough to be the key light, not so bright the picture clips to white.

**Numbers that count up.** Text contents cannot be keyframed, and a script that updates text every frame will not run in a separate background render unless it is saved in the file and allowed to auto-run, which is off by default for safety. The dependable way: make one text object per displayed value (ten to fifteen steps is enough to read as counting), and keyframe which one is visible. The last one shows the exact final figure.

## Photographs with depth

- Cut the photo into layers by distance, each on its own plane with transparency.
- Fill in what the front layers were hiding. An image edit with "remove the subject and fill in the background; change nothing else" does this well. Without it, edges smear the moment the camera moves.
- Place layers at different distances and scale each so that, from the starting camera position, the stack looks exactly like the original photo.
- Keep the move small: a slow push and a slight sideways drift. The effect breaks long before it stops looking good.
- People stay flat. Depth-mapping a face distorts it.

## Maps and terrain

- Real geography comes from a real source: a map image or elevation data the user supplies. Never draw a real coastline, border or mountain from memory, and do not trust a generated map to be accurate.
- A route is a curve lying on the map surface, drawn on by animating how much of it is revealed. Keep its width constant in screen terms; a route that fattens as the camera nears looks wrong.
- Move the camera along a path with eased speed, and keep the route's leading end a little ahead of frame centre.
- Place labels after the camera move is set, then check for overlaps with the route and with each other at several frames.
- Terrain needs detail at more than one scale (large forms, medium ridges, fine surface) and materials that change with height and slope.
- Distance haze is what makes terrain read as large. Without it, mountains look like a tabletop model.

## Data shots

- Geometry is calculated from the numbers, in code, with the baseline at zero. After building, print each value next to its measured height or length and confirm the ratios.
- Use a long lens and a camera close to square-on, so perspective does not exaggerate one value.
- One accent colour for the single thing the shot is about.
- Reveal in the order the viewer should read. Slow down or pause at the moment that matters.
- Label directly on or beside the data. Avoid legends the eye has to travel to.
- Every number shown is the user's number, unrounded unless they rounded it.

## Vertical video

For 9:16, set the resolution to 2160x3840 and recompose the shot for a tall frame; do not crop a horizontal one. Stack elements vertically, keep text in the middle band of the frame (platform interfaces cover the top and bottom), and bring the subject closer, since the frame is narrow.

## Nguyên văn G11

# Rescue guide

What to do when a shot is not in the library, when a test frame does not look good, and when it still does not after fixing. Thousands of people will ask for shots nobody planned for; this file is the plan for those.

## Contents

- A shot that is not in the library
- Reading a test frame: fix in this order
- Symptoms and fixes: the picture
- Symptoms and fixes: the motion
- Symptoms and fixes: the render
- Problems with what the user supplied
- When two rounds of fixes have not worked
- Telling the user the truth

## A shot that is not in the library

Every shot in the library is one of a small number of structures. Find the structure, borrow the nearest recipe for layout and pitfalls, and write the brief as usual.

| Structure | What defines it | Borrow from |
|---|---|---|
| Hero object with callouts | One object, dark setting, labels on leader lines | Station Nine, Shark X-Ray, Exploded View, Product Turntable |
| Surface seen from above | Things laid on a table, map or light box | Case File, Light Table, Map Route Trace, War Room Table |
| Character with graphics | A figure plus panels, text or a card | Detective HUD, Astronaut Game Over, Puppet Master |
| Large set, small subjects | Scale, many repeated things, travelling camera | Maze Searchers, City at Night, Terrain Flyover, Crowd Statistic |
| Card or screen | A flat designed thing presented as an object | UI widgets, Astronaut Card, Phone Screen Mockup, Retro TV |
| Data made physical | Numbers as bars, lines, stacks, people | Bar Chart Rise, Line Graph Draw, Money Stacks |
| Type as the subject | Words or a logo are the shot | Kinetic Quote, Logo Reveal, Shattered Glass |
| Abstract or atmospheric | No subject; mood, texture, motion | Neural Network, Abstract Loop Background |

Then answer seven questions before writing the brief. If the user's prompt does not answer one, choose and say what was chosen.

1. What is the single idea the viewer should get in the first second?
2. What is the subject, and is there a model for it?
3. What is the hero moment: the one frame that would work as a still?
4. Where is it: what is behind and around the subject so it is not floating on black?
5. Where does the light come from, and what colour is the shot?
6. What is the one camera move, and why?
7. What text appears, word for word, and when?

A shot that needs something the method avoids (a realistic human performance, a large fluid or fire simulation, a long take with many events) should be reshaped before building: suggest the nearest version that will look good, and say why.

## Reading a test frame: fix in this order

When a still looks wrong, the cause is usually earlier in this list than it seems. Fix one thing, render again, and compare. Changing five things at once hides which one mattered.

1. **Composition.** Is the subject the right size and in the right place? Is there a clear place for the eye to land? Does the text have room?
2. **Light.** Is there one clear direction? Is the subject separated from the background? Can its form be read?
3. **Materials.** Do surfaces have texture and variation? Does anything look like plain plastic?
4. **Atmosphere.** Is there air in the scene: haze, dust, depth falloff, a background that is not black?
5. **Finish.** Bloom, grade, grain, vignette. These polish a good frame; they cannot rescue a bad one.

## Symptoms and fixes: the picture

| It looks like | Likely cause | Fix |
|---|---|---|
| A video game or a 3D demo | Razor-sharp edges, even lighting, clean surfaces, black background | Round edges slightly; one strong key with shadow; add wear, dust and smudges; add a lit backdrop and haze |
| Flat, no depth | Front lighting, everything in focus, no foreground | Move the key to the side or behind; add a rim; shallow focus; put something close to the lens |
| Plastic | One flat colour and one roughness value per object | Break up colour and roughness with texture; add bump; add edge wear |
| Too dark to read | Key too weak, or no fill at all | Raise exposure first, then add a small soft fill; keep the subject's edges lit |
| Grey and washed out | Too much haze, or bloom over the whole frame | Thin the haze; restrict bloom to bright elements; add contrast in the grade |
| A miniature when it should be huge | No distance haze, lens too long, focus too shallow | Add haze with distance; use a wider lens; deepen focus; add small details for scale |
| Huge when it should be a miniature | The reverse | Long lens from far away, narrow band of focus |
| Floating objects | No contact shadow or reflection | Make sure objects touch the ground; add a soft shadow or a reflective floor |
| Cheap glow | A uniform halo around objects | Thin bright edge plus haze falloff; limit bloom |
| Busy, nowhere to look | Too many elements at equal brightness | Dim everything except the subject; remove elements; simplify the background |
| Unreadable text | Too small, too thin, low contrast, blurred by focus, or glowing | Enlarge; use a heavier weight; put a darker area behind it; keep it in the focus band; reduce bloom on text |
| Text misspelled or garbled | It came from a generated image used as a texture | Rebuild the text as real text objects |
| Wrong colours for a brand | The filmic colour transform shifted them | Use the Standard view transform for that shot, or correct the material until the render matches |
| Black patches inside glass | Rays ran out of bounces | Raise transmission and transparent bounces |
| Something behind glass is dark | Glass is blocking the light | Let shadow rays pass through the glass (see the playbook) |
| Not like the reference frame | The build drifted | Put the two side by side and list differences in order: layout, light, colour, detail. Fix in that order |

## Symptoms and fixes: the motion

| It looks like | Likely cause | Fix |
|---|---|---|
| Robotic movement | Linear keyframes; everything starts and stops together | Ease in and out; stagger; add a small overshoot or settle |
| Too fast to follow | Too many events for the length | Cut events or lengthen the shot; give each beat its own half second |
| Nothing happens | Only the camera moves, and slowly | Add one clear change in the scene: a light coming on, a part moving, a line drawing |
| Strobing or stutter | Fast motion with no motion blur; or a doubled frame at a loop join | Turn on motion blur; slow the move; fix the loop range |
| Camera feels seasick | Several moves at once, or a move with no ease | One move; ease it; shorten the distance |
| Elements pop in harshly | No transition | A short fade, scale or draw-on of 8 to 12 frames |
| Shimmering between frames | Too few samples for the denoiser to be stable | Raise samples one step |
| Fine detail crawls or flickers | Very thin lines or tight patterns | Thicken lines slightly; soften the pattern; add a little motion blur |
| Label slides off or gets covered mid-move | Only checked at one frame | Run the in-frame check at start, middle and end; adjust the label or the move |

## Symptoms and fixes: the render

| Problem | Likely cause | Fix |
|---|---|---|
| Estimate is over three hours | Volumes, too many samples, too many bounces, too many lights | Thin or shrink volumes; lower samples and rely on the denoiser; cut bounces; replace many lamps with emissive textures. Lower resolution last, and only with the user's agreement |
| Out of memory or a crash | Huge textures, very dense models, or too many separate objects | Reduce texture sizes; decimate distant models; instance repeated objects; render on CPU if the graphics card is the limit |
| The background render looks different from the test frame | Unsaved changes, an unbaked simulation, a script that only ran in the open session, or textures with broken paths | Save before launching; bake simulations; avoid per-frame scripts; pack or relink textures |
| Pink surfaces | Missing texture files | Relink, or replace with a fitting plain material |
| Black frames | No camera set, everything hidden from render, or lights hidden | Check the scene camera and what is enabled for rendering |
| The background is black in an overlay | Saved in a format without transparency | Transparent film on; PNG with RGBA |
| A simulation explodes or stalls | Unapplied scale, overlapping starting positions, or spacing | Apply scale; separate objects; adjust spacing; re-bake |
| Video on a screen is frozen | Auto-refresh off, or the frame offset is wrong | Turn on auto-refresh; set the start frame and offset; check early frames |
| A Blender call fails with an attribute error | The code targets an older version | See "Blender version traps" in `§ G10` and look the call up |
| The render stopped partway | Computer slept, or Blender was closed | Keep the computer awake; restart from the first missing frame, since finished frames are kept |

## Problems with what the user supplied

- **A model with no textures.** Look for a texture folder or archive beside it. If there is none, say so, and either apply fitting materials or agree a treatment that does not need them (a statue, a silhouette, clay).
- **A model that is extremely dense.** Make a reduced copy for the shot. Keep the original untouched.
- **A model at the wrong scale or facing the wrong way.** Fix it once at import and apply the change, before lighting or animating.
- **One solid mesh when parts are needed.** It cannot be exploded or opened. Say so and ask for a version with parts, or change the shot.
- **A low-resolution image that must fill a 4K frame.** Keep it smaller in frame, behind glass, in soft focus, or presented as a physical print with a border. Do not blow it up and hope.
- **A reference that contains a real logo, real person or real document.** Take the style and layout; replace the specifics with original ones.
- **A request to show a real event, place or statistic without a source.** Ask for the source. Do not fill gaps with invention.
- **No model for a hero character or animal.** Do not model it. Ask for one, or reshape the shot around something that can be built well.

## When two rounds of fixes have not worked

Stop adding. Simplify until it is good, in this order:

1. **Remove elements.** A strong shot of three things beats a weak shot of ten.
2. **Shrink the camera move.** A small move hides weak areas and shows less of the set.
3. **Go darker and shallower.** Let the background fall into shadow and soft focus, and keep light on the one thing that works.
4. **Change the treatment of the weak part.** A silhouette, a faceted statue, frosted glass or an out-of-focus shape instead of a detailed thing that is not convincing.
5. **Shorten the shot.** Three good seconds are more useful in an edit than six uneven ones.
6. **Swap the structure.** If the idea is not working as this kind of shot, propose the nearest structure from the table above that will.

Each step is a change to what was approved, so tell the user what is being simplified and why before doing it.

## Telling the user the truth

When a shot is limited by something outside the build, say which thing, plainly, and offer the choice:

- **The asset.** "The character model is the weak point. With a better model this shot works as planned; without one, I suggest a silhouette."
- **The hardware.** "At full quality this would take about nine hours on this computer. I can get it under three by thinning the haze and lowering samples, and it will look slightly softer."
- **The scope.** "This is three shots' worth of events in four seconds. I suggest splitting it, or keeping only the reveal."
- **The reference.** "The approved frame shows flowing water. I can do a still surface with ripples well; real flowing water would take much longer and may not match."

Never deliver a full render of a frame that was not good as a still. A weak test frame becomes a weak clip, only slower.
