---
name: game-art-direction
description: Turn reference frames into precise original game art prompts for Gameix or other engines, diagnose visible mismatches and preserve requested mechanics.
---
# Direct a game from evidence

Use the supplied frame or authorized capture, never an imagined image. If the builder cannot see the source, embed the observations in the prompt. If neither you nor the user can describe it, ask for the missing frame. Never silently send an image to another service. Preserve the user's language, requested character count and game scope. Do not introduce an open world just because one was mentioned as an example. Use original characters, environments and assets; do not reconstruct a protected game.

**Separate the layers.** Lock input, locomotion, collisions, world scale, interaction ranges and HUD behavior unless the request changes them. From a normal gameplay view, estimate camera type from line convergence, subject height / frame height, foot anchor, horizon, view angle, field of view uncertainty and foreground occlusion. A wide scene alone is not proof of a focal length. Record sky / distance / play area value bands, edge sharpness, shadow direction, roughness cues, fog onset in recognizable landmarks, repeat size in character widths, density and safe reading space. For sprites distinguish pixel grid from resized screen pixels.

## Gameix and other builders: asset-to-runtime fidelity

Use the existing project pipeline. Do not assume a proprietary renderer, a 3D modeling package, access to another creator’s prompt or a specific API. Do not run a builder, send a prompt or use paid generation when asked only for planning.

**Separate the evidence.** For each reference write down the state, source, visible property, intended use and exclusions. A cover sets identity, a sheet shows available poses, a selected frame shows a crop, and a live frame shows the result. “Generated”, “bound”, “visible” and “visually accepted” are different. A menu screenshot cannot validate combat. A still cannot validate timing. Measure the active playfield rather than the editor or browser chrome.

**Resolve conflicts before composing.** If a flat mockup shows a targeting sector while a playable reference has a receding floor, do not use both for projection. Say which controls camera and which controls feedback. Keep unique designs and translate style into measurable relationships rather than a similarity score. Parallel tiles, converging edges and parallax describe appearance; painted perspective and sprites can imply volume. Do not infer a 3D backend from one view.

**Trace one actor.** Compare the approved character, a full-body animation frame, its actual crop at game size, and the actor on the floor at matching pose. Check visible width/height excluding transparent padding, head/body ratio, pose, handedness, face, value groups and line weight. Compare identical poses before diagnosing distortion. Where project access permits, check the texture key, frame index, animation state, atlas metadata, fallback and draw order. Verify each sheet independently: columns times rows counts cells, not necessarily valid poses. Ignore blank cells. Never publish private identifiers.

**Repair the first divergence, then retest.**

* The sheet already changed anatomy: re-author the affected poses using the approved proportions, not a nonuniform stretch or camera zoom. If the source looks correct, test the asset binding, parent scale, aspect ratio, trim and frame bounds before regenerating.
* A moving foot drifts: compare ground contact, transparent margins, frame duration and travel per cycle. Anchor the planted sole, not the bounding box center. Keep collision and gameplay timing stable.
* Crisp pixel clusters shimmer: test nearest sampling, a consistent logical grid and integer presentation scale where feasible. For painted characters, compare filtered reduction at actual size instead. A seam only during motion warrants an atlas padding and edge extrusion check. Test light and dark backgrounds for alpha fringes.
* Props float or overlap incorrectly: compare floor contact shadows and occlusion on both sides. For a planar simulation with a receding floor, project ground positions, hazard geometry and contact shadows consistently; retain upright actors. Use a shared depth key based on ground contact where appropriate. Keep simulation coordinates independent from visuals.
* A face vanishes under light: compare the unlit crop, tint and final composited frame. Preserve the distinctive value break around eyes and weapon before adding glow.

**Illustrative example, not measured platform defaults.** A lantern miner is broad on the selection card and narrow in motion. At equal crown-to-sole height, the approved front view is 38 px wide, the walking front view 22 px in the sheet and 22 px in play. Fix the walking silhouette first. If the sheet is 38 px but only the live view is 22 px, test the draw transform instead. If the views differ in orientation, obtain a comparable pair before deciding.

**Character sheet.** Specify height in heads, head-to-torso width, taper, limb breaks, joint landmarks, silhouette at actual play size and material separation. Design new profiles by changing mass distribution, posture and equipment while preserving the shared line weight, scale and shading rules. Never make a stack of balls the final anatomy. For motion use only observed frame timing, contacts, recovery and camera lag. Separate animation defects from mesh defects by checking the neutral pose.

**Produce a self-contained builder brief.** Start with the requested experience. Put measured targets next to the object they control. Distinguish observed values from proposed approximations. Describe the visible fallback for unsupported rendering features. Do not invent Gameix APIs. For a prompt-only request give one pasteable prompt. For a build, validate a representative view first, then extend the result to the user's full scope. Do not stop at a demo.

**Controlled repair.** Capture the same pose, viewport and input at the same point. First fix projection and scale; then silhouette, value grouping, material scale, light, motion and HUD. Change just one disputed feature per trial. If the builder ignores a change, compare a deliberately obvious variant in a disposable preview. Inspect whether a property actually changed and survived reload. A failed instruction alone cannot distinguish an engine limit from a prompt problem. Label the cause unknown without evidence.

**Example only, measured from a hypothetical 1280 × 720 frame.**

> Build the requested open-world exploration game with two original couriers. Preserve movement speed and collision size. At rest the feet sit at 81% of screen height and each courier spans about 180 px vertically. Place the horizon at 38%. Keep the lower path readable: broad matte ochre shapes, no high-frequency gravel underfoot. Distant ridges are cooler and lower contrast than the middle ridge. Use one narrow warm highlight on the left-facing edges, not a halo. Give one courier a tapered coat and low rectangular satchel, the other a narrow upright silhouette and broad triangular hood. Keep both readable as solid dark cutouts at gameplay scale. Compare the same camera view after edits; if a courier occupies half the frame, correct camera distance before touching the mesh.
