from pathlib import Path
from tempfile import TemporaryDirectory
from visual_probe import probe, Image
from install_skills import install

with TemporaryDirectory() as tmp:
    d = Path(tmp)
    a = d / "a.png"
    b = d / "b.png"
    i = Image.new("RGB", (300, 300), "navy")
    i.save(a)
    i.paste("white", (100, 100, 200, 200))
    i.save(b)
    r = probe(a, b)
    print(r["regional_rgb_mae"])
    assert sum(x > 0 for x in r["regional_rgb_mae"]) == 1
    assert max(probe(a, a)["regional_rgb_mae"]) == 0
    Image.new("RGB", (400, 300)).save(b)
    try:
        probe(a, b)
        raise AssertionError
    except ValueError:
        pass
    t = d / "skills"
    install(t, True)
    assert not t.exists()
    install(t)
    install(t)
    assert len(list(t.glob("*/SKILL.md"))) == 6
    x = t / "intent-forge/SKILL.md"
    x.write_text("mine")
    try:
        install(t)
        raise AssertionError
    except FileExistsError:
        assert x.read_text() == "mine"
    x.unlink()
    x.symlink_to(a)
    try:
        install(t)
        raise AssertionError
    except ValueError:
        pass
if __import__("importlib.util", fromlist=["find_spec"]).find_spec("bpy") is None:
    print("Image and install checks passed. Blender checks skipped: bpy unavailable.")
    raise SystemExit(0)
if __name__ != "__main__":
    raise RuntimeError("Run standalone only")
if "bpy" in __import__("sys").modules:
    raise RuntimeError("Use isolated Python, never an open scene")
from mesh_probe import report, bpy

obj = bpy.context.object
obj.modifiers.new("Sub", "SUBSURF")
r = report()[0]
print(r)
assert r["base"]["vertices"] == 8 and r["evaluated"]["vertices"] == 26
bpy.ops.mesh.primitive_uv_sphere_add(location=(3, 0, 0))
obj.select_set(True)
bpy.ops.object.join()
assert report()[0]["base"]["components"] == 2
print("PASS")
