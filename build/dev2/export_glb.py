"""Export the version 2.0 device, with its parts, as one GLB for the interactive 3D page (user, 20 Dec 2026).

Run: blender -b source-material/3d/Resondi_.blend --python build/dev2/export_glb.py
Writes build/interactive/resondi-v2.glb. The .blend file is not saved.

The geometry is the one render_layers.py builds (that file's code runs up to its render settings), so the page and the
exploded view in the papers show the same parts. Each part group becomes one empty named "g_<group>" holding its
meshes; the page moves the empties. Internal parts are simple shapes and their layout is illustrative (not recorded).
"""
import os

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "render_layers.py"), encoding="utf-8").read()
head, sep, _ = src.partition("\nfor o in obj:\n    if o.type == \"LIGHT\":")
assert sep, "render_layers.py changed: the end of the geometry part was not found"
exec(compile(head, "render_layers.py (geometry)", "exec"))

# the board carries parts the page treats separately
SPLIT = [("esp", ("x_esp", "x_pin")), ("boost", ("x_boost",)), ("sd", ("x_sd",)), ("rocker", ("x_rocker",)),
         ("res", ("x_res",)), ("wire", ("Wire",)), ("connector", ("Connector",))]


def group_of(name, g):
    for k, pre in SPLIT:
        if name.startswith(pre):
            return k
    return g


deps = bpy.context.evaluated_depsgraph_get()
empties, n_tri, loose = {}, 0, []
for o in drawable:
    if not owner[o.name]:
        loose.append(o.name)
        continue
    g = group_of(o.name, owner[o.name])
    if g not in empties:
        e = bpy.data.objects.new("g_" + g, None)
        s.collection.objects.link(e)
        empties[g] = e
    me = bpy.data.meshes.new_from_object(o.evaluated_get(deps), preserve_all_data_layers=False, depsgraph=deps)
    me.transform(o.matrix_world)
    me.calc_loop_triangles()
    cap = 30000 if o.type == "FONT" or o.name.startswith("Logo_") else 4000   # lettering breaks up when reduced
    if len(me.loop_triangles) > cap:             # keep the page light: tubes and bevels carry more than they show
        tmp = bpy.data.objects.new("tmp", me)
        s.collection.objects.link(tmp)
        d = tmp.modifiers.new("d", "DECIMATE")
        d.ratio = cap / len(me.loop_triangles)
        me = bpy.data.meshes.new_from_object(tmp.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    me.calc_loop_triangles()
    n_tri += len(me.loop_triangles)
    n = bpy.data.objects.new("m_" + o.name, me)
    n.parent = empties[g]
    s.collection.objects.link(n)

bpy.ops.object.select_all(action="DESELECT")
for e in empties.values():
    e.select_set(True)
    for c in e.children:
        c.select_set(True)
out = os.path.join(HERE, "..", "interactive", "resondi-v2.glb")
bpy.ops.export_scene.gltf(filepath=out, export_format="GLB", use_selection=True, export_apply=False,
                          export_animations=False, export_cameras=False, export_lights=False, export_yup=True,
                          export_texcoords=False)
print("GLB", os.path.getsize(out), "bytes,", n_tri, "triangles, groups:", sorted(empties), "loose:", loose)
