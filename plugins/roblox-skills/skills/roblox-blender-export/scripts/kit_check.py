# kit_check: engine-side checks for a finished kit mesh before export (roblox-blender-export section 15).
# Faults no Blender render shows and Roblox does: inside-out closed islands (negative signed volume), coplanar
# islands (faces of two islands in one plane, facing the same way and overlapping: they flicker), a ground piece
# not standing on Blender z 0, and a triangle budget.
#   Python: import kit_check; kit_check.report(obj) -> dict with "ok"; kit_check.inside_out(obj, fix=True) flips.
#   CLI:    blender -b scene.blend --python kit_check.py -- [ObjectName ...]
#           (no names = every mesh object) prints one JSON line per object, exit code 1 when any is not ok.
# MIT, RoDesignerAI/roblox-skills.
import json
import sys

import bmesh
import bpy
from mathutils.bvhtree import BVHTree


def _islands(bm):
    bm.faces.ensure_lookup_table()
    isl = [-1] * len(bm.faces)
    n = 0
    for f0 in bm.faces:
        if isl[f0.index] >= 0:
            continue
        stack = [f0]
        isl[f0.index] = n
        while stack:
            f = stack.pop()
            for e in f.edges:
                for g in e.link_faces:
                    if isl[g.index] < 0:
                        isl[g.index] = n
                        stack.append(g)
        n += 1
    return n, isl


def _closed(faces):
    return all(len(e.link_faces) == 2 for f in faces for e in f.edges)


def _volume(faces):
    vol = 0.0
    for f in faces:
        vs = [v.co for v in f.verts]
        for i in range(1, len(vs) - 1):
            vol += vs[0].dot(vs[i].cross(vs[i + 1]))
    return vol / 6.0


def inside_out(obj, fix=False):
    """Closed islands with a negative signed volume: (n_bad, n_closed). With fix=True they are reversed in place.
    Open shells are skipped."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    n, isl = _islands(bm)
    groups = [[] for _ in range(n)]
    for f in bm.faces:
        groups[isl[f.index]].append(f)
    closed = [g for g in groups if _closed(g)]
    bad = [g for g in closed if _volume(g) < 0]
    if fix and bad:
        for g in bad:
            bmesh.ops.reverse_faces(bm, faces=g)
        bm.to_mesh(obj.data)
        obj.data.update()
    bm.free()
    return len(bad), len(closed)


def coplanar(obj, eps=0.004, min_dot=0.999, min_area=0.004):
    """Pairs of islands with overlapping faces in one plane (within eps studs) facing the same way:
    ({(island_a, island_b): {"hits", "at" (world position), "area"}}, n_islands). Pairs whose largest hit face is
    min_area studs^2 or less are dropped."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    n, isl = _islands(bm)
    bm.faces.ensure_lookup_table()
    bvh = BVHTree.FromBMesh(bm)
    pairs = {}
    for f in bm.faces:
        area = f.calc_area()
        if area < 1e-4:
            continue
        mid = f.calc_center_median()
        for c in [mid] + [(mid + v.co) / 2 for v in f.verts]:
            for loc, _nrm, idx, _d in bvh.find_nearest_range(c, eps):
                if idx == f.index or isl[idx] == isl[f.index]:
                    continue
                g = bm.faces[idx]
                if f.normal.dot(g.normal) < min_dot or (c - loc).length > eps:
                    continue
                key = (min(isl[f.index], isl[idx]), max(isl[f.index], isl[idx]))
                d = pairs.setdefault(key, {"hits": 0, "at": [round(x, 2) for x in (obj.matrix_world @ c)],
                                           "area": 0.0})
                d["hits"] += 1
                d["area"] = max(d["area"], area)
    bm.free()
    return {k: d for k, d in pairs.items() if d["area"] > min_area}, n


def report(obj, tris_cap=20000, ground_tol=0.05):
    """All checks on one mesh object. tris_cap: pass the piece's budget from section 1 (the default is Roblox's hard
    limit per mesh). ground_z is the lowest vertex in object space: with the pivot at the centre of the base
    (section 1) a ground piece has it at 0."""
    me = obj.data
    tris = sum(len(p.vertices) - 2 for p in me.polygons)
    zmin = min(v.co.z for v in me.vertices)
    flipped, _ = inside_out(obj)
    cop, n = coplanar(obj)
    top = sorted(cop.values(), key=lambda d: -d["area"])[:8]
    for d in top:
        d["area"] = round(d["area"], 4)
    out = {"name": obj.name, "tris": tris, "tris_ok": tris <= tris_cap, "islands": n, "inside_out": flipped,
           "coplanar_pairs": len(cop), "coplanar_top": top, "ground_z": round(zmin, 3),
           "ground_ok": abs(zmin) <= ground_tol}
    out["ok"] = out["tris_ok"] and flipped == 0 and not cop and out["ground_ok"]
    return out


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    objs = [bpy.data.objects[n] for n in argv] or [o for o in bpy.context.scene.objects if o.type == "MESH"]
    bad = 0
    for o in objs:
        r = report(o)
        bad += not r["ok"]
        print(json.dumps(r))
    sys.exit(1 if bad else 0)
