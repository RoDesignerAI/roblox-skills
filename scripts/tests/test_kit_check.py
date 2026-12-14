# Headless tests for roblox-blender-export/scripts/kit_check.py (not part of the design pack: export_design_pack.py
# packs only the scripts it lists).
#   /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 \
#       --python scripts/tests/test_kit_check.py
# Exit code 0 when every case passes. Builds synthetic meshes in an empty scene; the CLI cases write a temp .blend.
import json
import math
import os
import subprocess
import sys
import tempfile
import traceback

import bmesh
import bpy
from mathutils import Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.normpath(os.path.join(HERE, "..", "..", "plugins", "roblox-skills", "skills", "roblox-blender-export",
                                    "scripts"))
sys.path.insert(0, KIT)
import kit_check  # noqa: E402

CASES = []


def case(fn):
    CASES.append(fn)
    return fn


def clear():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for m in list(bpy.data.meshes):
        bpy.data.meshes.remove(m)
    for m in list(bpy.data.materials):
        bpy.data.materials.remove(m)


def box(bm, c, s=(1, 1, 1)):
    r = bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=s, verts=r["verts"])
    bmesh.ops.translate(bm, vec=c, verts=r["verts"])
    return r["verts"]


def obj(name, *parts, build=None):
    """parts: (centre, size) boxes in object space."""
    bm = bmesh.new()
    for c, s in parts:
        box(bm, c, s)
    if build:
        build(bm)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


GROUND = ((0, 0, 0.5), (1, 1, 1))  # a 1-stud cube standing on z 0


# ---------- 1. floating parts ----------

@case
def floating_cube_above_ground_cube_fails():
    o = obj("Float", GROUND, ((0, 0, 2.5), (1, 1, 1)))
    r = kit_check.report(o)
    f = r["floating"]
    assert not f["ok"] and not r["ok"], r
    assert f["floating"] == 1 and f["floating_islands"] == 1, f
    top = f["floating_top"][0]
    assert top["object"] == "Float" and isinstance(top["island"], int), top
    assert abs(top["bbox"][0][2] - 2.0) < 1e-3 and abs(top["bbox"][1][2] - 3.0) < 1e-3, top


@case
def chain_of_touching_parts_one_on_ground_passes():
    # ground cube, a cube resting on it, a third resting on that one but sticking out sideways
    o = obj("Chain", GROUND, ((0, 0, 1.5), (1, 1, 1)), ((0.8, 0, 2.5), (1, 1, 1)))
    r = kit_check.report(o)
    assert r["islands"] == 3 and r["floating"]["ok"] and r["ok"], r


@case
def near_gap_touches_far_gap_floats():
    near = obj("Near", GROUND, ((0, 0, 1.505), (1, 1, 1)))  # 0.005 studs above the ground cube
    assert kit_check.report(near)["floating"]["ok"]
    far = obj("Far", GROUND, ((0, 0, 1.55), (1, 1, 1)))  # 0.05 studs above
    assert not kit_check.report(far)["floating"]["ok"]


@case
def interpenetrating_and_contained_parts_touch():
    # a cube sunk halfway into the ground cube's side, and a small cube fully inside the ground cube
    o = obj("Sunk", GROUND, ((0.6, 0, 0.7), (0.6, 0.6, 0.6)), ((0, 0, 0.5), (0.2, 0.2, 0.2)))
    r = kit_check.report(o)
    assert r["islands"] == 3 and r["floating"]["ok"], r["floating"]


@case
def held_tool_with_loose_island_fails_and_clean_tool_passes():
    handle = ((0, 0, 0), (0.2, 0.2, 3))
    head = ((0, 0, 1.6), (1.6, 0.3, 0.3))
    tool = obj("Tool", handle, head)
    r = kit_check.report(tool, grounded=False)
    assert r["floating"]["ok"] and r["ok"], r  # no ground check for a held tool
    loose = obj("ToolLoose", handle, head, ((2, 0, 1.6), (0.3, 0.3, 0.3)))
    r = kit_check.report(loose, grounded=False)
    f = r["floating"]
    assert not f["ok"] and not r["ok"] and f["floating_islands"] == 1, f
    assert abs(f["floating_top"][0]["bbox"][0][0] - 1.85) < 1e-3, f


@case
def kit_level_floating_across_objects_and_opt_out():
    base = obj("Base", GROUND)
    lid = obj("Lid", ((0, 0, 1.05), (1, 1, 0.1)))  # rests on the base: touches across objects
    sign = obj("Sign", ((0, 0, 3), (1, 0.1, 0.5)))  # hangs in the air on its own
    f = kit_check.floating([base, lid, sign])
    assert not f["ok"] and f["floating"] == 1 and f["floating_top"][0]["object"] == "Sign", f
    sign["kit_float_ok"] = True
    f = kit_check.floating([base, lid, sign])
    assert f["ok"] and f["float_ok_objects"] == ["Sign"], f
    # one object of several: report leaves ground and floating to floating(objs)
    r = kit_check.report(lid, alone=False)
    assert r["floating"] is None and r["ok"], r


# ---------- 2. open edges and holes (warning only) ----------

def plane(bm):
    # a 2-stud card standing on the ground, facing -Y
    r = bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=1.0)
    bmesh.ops.rotate(bm, verts=r["verts"], matrix=Matrix.Rotation(math.radians(90), 3, "X"))
    bmesh.ops.translate(bm, vec=(0, 0, 1), verts=r["verts"])


@case
def plane_warns_open_edges_but_stays_ok():
    o = obj("Card", build=plane)
    r = kit_check.report(o)
    assert r["open_edges"] == 4 and r["holes"] == 0, r
    assert "open_edges" in r["warnings"] and r["ok"], r
    assert r["open_top"] == [{"island": 0, "boundary_edges": 4, "covered": 0, "nonmanifold_edges": 0,
                              "bbox": [[-1.0, 0.0, 0.0], [1.0, 0.0, 2.0]]}], r["open_top"]


@case
def closed_box_has_no_open_edges():
    r = kit_check.report(obj("Closed", GROUND))
    assert r["open_edges"] == 0 and r["nonmanifold_edges"] == 0 and r["holes"] == 0 and r["warnings"] == [], r


@case
def box_with_one_face_removed_is_a_hole():
    def cut(bm):
        bm.faces.ensure_lookup_table()
        top = max(bm.faces, key=lambda f: f.calc_center_median().z)
        bmesh.ops.delete(bm, geom=[top], context="FACES_ONLY")
    o = obj("Hole", GROUND, build=cut)
    r = kit_check.report(o)
    assert r["open_edges"] == 4 and r["open_edges_covered"] == 0 and r["holes"] == 1 and "holes" in r["warnings"], r
    assert r["holes_top"][0]["loops"] == 1 and r["ok"], r
    assert r["inside_out"] == 0  # open shells are still skipped by the inside-out check


@case
def openings_covered_by_the_ground_or_a_neighbour_are_no_holes():
    # the cut of section 1: a face under the ground, a face pressed against another piece
    def cut(which):
        def f(bm):
            bm.faces.ensure_lookup_table()
            key = (lambda g: g.calc_center_median().z) if which == "top" else (lambda g: -g.calc_center_median().z)
            first = max([g for g in bm.faces if abs(g.calc_area() - 1) < 1e-6], key=key)  # a face of the 1-stud cube
            bmesh.ops.delete(bm, geom=[first], context="FACES_ONLY")
        return f
    r = kit_check.report(obj("OnGround", GROUND, build=cut("bottom")))
    assert r["open_edges"] == 4 and r["open_edges_covered"] == 4 and r["holes"] == 0 and r["warnings"] == [], r
    r = kit_check.report(obj("UnderLid", GROUND, ((0, 0, 1.25), (1.2, 1.2, 0.5)), build=cut("top")))
    assert r["open_edges_covered"] == 4 and r["holes"] == 0 and r["warnings"] == [], r


@case
def opening_inside_an_open_block_is_no_hole():
    # a post sunk into a base block; the post's bottom (inside the block) and the block's bottom (on the ground) cut
    def cut(bm):
        bm.faces.ensure_lookup_table()
        bottoms = [g for g in bm.faces if g.normal.z < -0.99 and g.calc_center_median().z < 0.6]
        bmesh.ops.delete(bm, geom=bottoms, context="FACES_ONLY")
    o = obj("Post", ((0, 0, 0.5), (2, 2, 1)), ((0, 0, 1.5), (0.4, 0.4, 2)), build=cut)
    r = kit_check.report(o)
    assert r["open_edges"] == 8 and r["open_edges_covered"] == 8 and r["holes"] == 0 and r["open_top"] == [], r


@case
def three_faces_on_one_edge_are_non_manifold():
    def fin(bm):
        bm.verts.ensure_lookup_table()
        e = next(e for e in bm.edges if all(abs(v.co.z - 1) < 1e-6 for v in e.verts))
        a, b = e.verts
        c = bm.verts.new((a.co.x, a.co.y, 2))
        d = bm.verts.new((b.co.x, b.co.y, 2))
        bm.faces.new((a, b, d, c))
    r = kit_check.report(obj("Fin", GROUND, build=fin))
    assert r["nonmanifold_edges"] == 1 and "nonmanifold_edges" in r["warnings"] and r["ok"], r
    assert r["open_top"][0]["nonmanifold_edges"] == 1, r["open_top"]


# ---------- 3. zero-area faces and zero-length edges ----------

def sliver(bm):
    # a needle standing on the ground cube's top: edges 0.2-0.4 studs long, apex 1e-6 studs high, area 2e-7 studs^2
    a = bm.verts.new((-0.2, 0, 1))
    b = bm.verts.new((0.2, 0, 1))
    c = bm.verts.new((0, 0, 1 + 1e-6))
    bm.faces.new((a, b, c))


def collapsed_quad(bm):
    # a quad on the ground with two coincident corners: one zero-length edge
    a = bm.verts.new((2, 0, 0))
    b = bm.verts.new((3, 0, 0))
    c = bm.verts.new((3, 1, 0))
    d = bm.verts.new((3, 1, 0))
    bm.faces.new((a, b, c, d))


@case
def zero_area_face_fails_and_fix_clears_it():
    o = obj("Sliver", GROUND, build=sliver)
    r = kit_check.report(o)
    assert r["zero_area_faces"] == 1 and not r["ok"], r
    assert r["degenerate_top"][0]["face"] >= 0, r
    n_faces, n_edges = kit_check.degenerate(o, fix=True)
    assert n_faces == 1, (n_faces, n_edges)
    r = kit_check.report(o)
    assert r["zero_area_faces"] == 0 and r["zero_length_edges"] == 0 and r["ok"], r


@case
def zero_length_edge_fails_and_fix_clears_it():
    o = obj("Collapsed", GROUND, build=collapsed_quad)
    r = kit_check.report(o)
    assert r["zero_length_edges"] == 1 and not r["ok"], r
    kit_check.degenerate(o, fix=True)
    r = kit_check.report(o)
    assert r["zero_length_edges"] == 0 and r["zero_area_faces"] == 0, r


@case
def tiny_triangle_with_long_enough_edges_is_collapsed():
    # 0.003 x 0.0005 studs: every edge over 1e-4 (dissolve_degenerate leaves it), area 7.5e-7 studs^2
    def tiny(bm):
        a = bm.verts.new((0, 0, 1))
        b = bm.verts.new((0.003, 0, 1))
        c = bm.verts.new((0.0015, 0, 1.0005))
        bm.faces.new((a, b, c))
    o = obj("Tiny", GROUND, build=tiny)
    assert kit_check.degenerate(o) == (1, 0)
    kit_check.degenerate(o, fix=True)
    assert kit_check.degenerate(o) == (0, 0)


@case
def clean_mesh_has_no_degenerates():
    r = kit_check.report(obj("Clean", GROUND))
    assert r["zero_area_faces"] == 0 and r["zero_length_edges"] == 0 and r["ok"], r


# ---------- 4. transforms not applied ----------

@case
def unapplied_scale_fails():
    o = obj("Scaled", GROUND)
    o.scale = (2, 2, 2)
    bpy.context.view_layer.update()
    r = kit_check.report(o)
    assert not r["transform_ok"] and not r["ok"] and r["scale"] == [2.0, 2.0, 2.0], r


@case
def unapplied_rotation_fails():
    o = obj("Turned", GROUND)
    o.rotation_euler = (0, 0, math.radians(30))
    bpy.context.view_layer.update()
    r = kit_check.report(o)
    assert not r["transform_ok"] and not r["ok"] and abs(r["rotation_deg"][2] - 30) < 1e-3, r


@case
def location_only_passes():
    o = obj("Moved", GROUND)
    o.location = (3, -2, 0)
    bpy.context.view_layer.update()
    r = kit_check.report(o)
    assert r["transform_ok"] and r["ok"], r


@case
def parent_rotation_counts():
    p = obj("Parent", GROUND)
    p.rotation_euler = (0, 0, math.radians(90))
    c = obj("Child", GROUND)
    c.parent = p
    bpy.context.view_layer.update()
    assert not kit_check.report(c)["transform_ok"]


# ---------- 5. UV missing ----------

def image_material(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    tex = m.node_tree.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.new(name + "_img", 4, 4)
    bsdf = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    m.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    return m


@case
def textured_material_without_uv_fails():
    o = obj("NoUV", GROUND)
    while o.data.uv_layers:
        o.data.uv_layers.remove(o.data.uv_layers[0])
    o.data.materials.append(image_material("Palette"))
    r = kit_check.report(o)
    assert not r["uv_ok"] and not r["ok"] and r["uv_layers"] == 0 and r["image_materials"] == ["Palette"], r


@case
def textured_material_with_uv_passes():
    o = obj("WithUV", GROUND)
    if not o.data.uv_layers:
        o.data.uv_layers.new(name="UVMap")
    o.data.materials.append(image_material("Palette"))
    r = kit_check.report(o)
    assert r["uv_ok"] and r["ok"], r


@case
def plain_material_without_uv_passes():
    o = obj("Plain", GROUND)
    while o.data.uv_layers:
        o.data.uv_layers.remove(o.data.uv_layers[0])
    m = bpy.data.materials.new("Flat")
    m.use_nodes = True
    o.data.materials.append(m)
    r = kit_check.report(o)
    assert r["uv_ok"] and r["ok"], r


@case
def image_inside_node_group_counts():
    o = obj("GroupNoUV", GROUND)
    while o.data.uv_layers:
        o.data.uv_layers.remove(o.data.uv_layers[0])
    g = bpy.data.node_groups.new("Tex", "ShaderNodeTree")
    g.nodes.new("ShaderNodeTexImage")
    m = bpy.data.materials.new("Grouped")
    m.use_nodes = True
    grp = m.node_tree.nodes.new("ShaderNodeGroup")
    grp.node_tree = g
    o.data.materials.append(m)
    assert not kit_check.report(o)["uv_ok"]


# ---------- existing checks unchanged ----------

@case
def existing_keys_unchanged_on_a_clean_cube():
    r = kit_check.report(obj("Cube", GROUND))
    assert (r["tris"], r["tris_ok"], r["inside_out"], r["coplanar_pairs"], r["ground_z"], r["ground_ok"]) == \
        (12, True, 0, 0, 0.0, True), r
    json.dumps(r)


@case
def report_is_json_serializable_on_faults():
    o = obj("Faults", GROUND, ((0, 0, 3), (1, 1, 1)), build=sliver)
    o.scale = (1, 1, 1.5)
    bpy.context.view_layer.update()
    json.dumps(kit_check.report(o))
    json.dumps(kit_check.floating([o]))


# ---------- CLI ----------

def run_cli(names, extra=()):
    path = os.path.join(tempfile.mkdtemp(prefix="kit_check_test_"), "scene.blend")
    bpy.ops.wm.save_as_mainfile(filepath=path, copy=True)
    cmd = [bpy.app.binary_path, "-b", "--factory-startup", path, "--python", os.path.join(KIT, "kit_check.py"),
           "--"] + list(extra) + list(names)
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    lines = [json.loads(s) for s in p.stdout.splitlines() if s.startswith("{")]
    return p.returncode, lines


@case
def cli_passes_a_clean_piece_and_fails_a_floating_one():
    obj("Body", GROUND)
    obj("Glow", ((0, 0, 1.2), (0.3, 0.3, 0.4)))  # sits on the body, not on the ground
    code, lines = run_cli(["Body", "Glow"])
    assert code == 0, lines
    assert [d.get("name") for d in lines[:2]] == ["Body", "Glow"] and lines[-1]["kit"] == ["Body", "Glow"], lines
    obj("Loose", ((3, 0, 2), (0.5, 0.5, 0.5)))
    code, lines = run_cli(["Body", "Glow", "Loose"])
    assert code == 1 and not lines[-1]["ok"] and lines[-1]["floating_top"][0]["object"] == "Loose", lines


@case
def cli_held_flag_skips_ground():
    obj("Pick", ((0, 0, 0), (0.2, 0.2, 3)), ((0, 0, 1.6), (1.6, 0.3, 0.3)))
    code, lines = run_cli(["Pick"], extra=["--held"])
    assert code == 0 and len(lines) == 2 and lines[-1]["ok"] and not lines[-1]["grounded"], lines
    code, lines = run_cli(["Pick"])
    assert code == 1, lines


def main():
    failed = 0
    for fn in CASES:
        clear()
        try:
            fn()
            print("PASS", fn.__name__)
        except Exception:
            failed += 1
            print("FAIL", fn.__name__)
            traceback.print_exc(limit=3)
    print("%d passed, %d failed" % (len(CASES) - failed, failed))
    sys.exit(1 if failed else 0)


main()
