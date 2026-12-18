---
name: game-art-direction
description: Turn reference frames into precise original game art prompts for GameX or other engines, diagnose visible mismatches and preserve requested mechanics.
---
# Direct a game from evidence

Use the supplied frame or authorized capture, never an imagined image. If the builder cannot see the source, embed the observations in the prompt. If neither you nor the user can describe it, ask for the missing frame. Never silently send an image to another service. Preserve the user's language, requested character count and game scope. Do not introduce an open world just because one was mentioned as an example. Use original characters, environments and assets; do not reconstruct a protected game.

**Separate the layers.** Lock input, locomotion, collisions, world scale, interaction ranges and HUD behavior unless the request changes them. From a normal gameplay view, estimate camera type from line convergence, subject height / frame height, foot anchor, horizon, view angle, field of view uncertainty and foreground occlusion. A wide scene alone is not proof of a focal length. Record sky / distance / play area value bands, edge sharpness, shadow direction, roughness cues, fog onset in recognizable landmarks, repeat size in character widths, density and safe reading space. For sprites distinguish pixel grid from resized screen pixels.

**Character sheet.** Specify height in heads, head-to-torso width, taper, limb breaks, joint landmarks, silhouette at actual play size and material separation. Design new profiles by changing mass distribution, posture and equipment while preserving the shared line weight, scale and shading rules. Never make a stack of balls the final anatomy. For motion use only observed frame timing, contacts, recovery and camera lag. Separate animation defects from mesh defects by checking the neutral pose.

**Produce a self-contained builder brief.** Start with the requested experience. Put measured targets next to the object they control. Distinguish observed values from proposed approximations. Describe the visible fallback for unsupported rendering features. Do not invent GameX APIs. For a prompt-only request give one pasteable prompt. For a build, validate a representative view first, then extend the result to the user's full scope. Do not stop at a demo.

**Controlled repair.** Capture the same pose, viewport and input at the same point. First fix projection and scale; then silhouette, value grouping, material scale, light, motion and HUD. Change just one disputed feature per trial. If the builder ignores a change, compare a deliberately obvious variant in a disposable preview. Inspect whether a property actually changed and survived reload. A failed instruction alone cannot distinguish an engine limit from a prompt problem. Label the cause unknown without evidence.

**Example only, measured from a hypothetical 1280 × 720 frame.**

> Build the requested open-world exploration game with two original couriers. Preserve movement speed and collision size. At rest the feet sit at 81% of screen height and each courier spans about 180 px vertically. Place the horizon at 38%. Keep the lower path readable: broad matte ochre shapes, no high-frequency gravel underfoot. Distant ridges are cooler and lower contrast than the middle ridge. Use one narrow warm highlight on the left-facing edges, not a halo. Give one courier a tapered coat and low rectangular satchel, the other a narrow upright silhouette and broad triangular hood. Keep both readable as solid dark cutouts at gameplay scale. Compare the same camera view after edits; if a courier occupies half the frame, correct camera distance before touching the mesh.
