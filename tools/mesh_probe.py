"""Blender 4.3: blender -b --disable-autoexec copy.blend --python-exit-code 1 -P tools/mesh_probe.py
Use trusted isolated copies only. No saves, external dependencies, names or paths.
"""

import json
import bpy


def measure(m):
    roots = list(range(len(m.vertices)))

    def root(i):
        while i != roots[i]:
            roots[i] = roots[roots[i]]
            i = roots[i]
        return i

    for e in m.edges:
        a, b = e.vertices
        roots[root(a)] = root(b)
    uses = [0] * len(m.edges)
    for loop in m.loops:
        uses[loop.edge_index] += 1
    return dict(
        vertices=len(roots),
        components=len({root(i) for i in range(len(roots))}),
        faces=len(m.polygons),
        triangles=sum(len(f.vertices) - 2 for f in m.polygons),
        boundary=uses.count(1),
        loose_edges=uses.count(0),
        overused_edges=sum(n > 2 for n in uses),
        zero_area=sum(f.area == 0 for f in m.polygons),
        smooth_faces=sum(f.use_smooth for f in m.polygons),
        uv_layers=len(m.uv_layers),
        material_slots=len(m.materials),
    )


def report():
    graph = bpy.context.evaluated_depsgraph_get()
    rows = []
    for idx, obj in enumerate(bpy.context.view_layer.objects):
        if obj.type != "MESH":
            continue
        target = obj.evaluated_get(graph)
        mesh = target.to_mesh()
        try:
            rows.append(
                dict(
                    index=idx,
                    dimensions=list(target.dimensions),
                    modifiers=[x.type for x in obj.modifiers],
                    base=measure(obj.data),
                    evaluated=measure(mesh),
                )
            )
        finally:
            target.to_mesh_clear()
    return rows


if __name__ == "__main__":
    print("FORGE_MESH " + json.dumps(report()))
