---
name: model-review
description: Diagnose Blender models that look like stacked balls, faceted surfaces or melted shapes, then guide topology, material and multiview corrections.
---
# Form before polish

Work on a copy. Inspect the user's mesh or actual renders, not the file name. Never enable embedded scripts, remote dependencies or paid inference. If given one view identify the unseen sides. If only asked for a prompt, describe corrections without modifying the file.

1. Lock scale, pose, camera, lighting and output size. Obtain front, side, rear, three-quarter and gameplay-distance views when possible. Use a flat silhouette, neutral clay, wire overlay, grazing light and final materials. Compare unmodified cage and evaluated mesh. Optional `tools/mesh_probe.py` reports geometry, not aesthetic quality.
2. Diagnose separately: a jagged outer contour is insufficient geometry; a clean contour with triangular light breaks suggests normals, split edges or non-planar faces; an overly round profile suggests poor plane design or excessive subdivision. Touching spheres with pinched intersections require redesigned transitions, not more smooth shading. Check in motion: a joint failing only when bent points toward weights or loop placement.
3. Establish primary masses with directional cross sections, taper and bony landmarks. Compare shoulder, waist, hip and ankle widths in two views. Preserve intentional hard corners and negative space. Example: replace three spherical forearm beads with a continuous varying oval section, broad near the elbow, flatter and narrower toward the wrist, with one controlled plane break. Keep a separate cuff separate. Do not merge eyes, equipment or mechanical joints by default.
4. For continuous skin, rebuild transition strips and deformation loops; use remeshing only on a spare sculpt, then retopologize if needed. Check poles away from bend lines. For hard surface, choose a bevel width relative to the panel and test specular readability. Check scale before bevels. Check face orientation, accidental internal faces, seams and doubles. Use smooth normals for highlights, subdivision for shape, supporting edges for intended sharpness. Stop when additional geometry no longer improves the target view. Preserve rig, UVs, shape keys and export budget.
5. Check UV stretch with a checker, texel density on neighboring parts, normal map orientation and non-color data, roughness under moving light and repeated tiling at game scale. Reimport the exported asset, compare silhouettes, joints and material slots. Flag unknown tests explicitly.

Deliver the highest-impact mismatch, a localized edit, what must not change and a reproducible view that would disprove the fix. Component count alone is not a quality score.
