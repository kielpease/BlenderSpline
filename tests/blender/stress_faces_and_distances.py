"""Stress Add Face and distance calculations in the installed extension."""

from math import isclose
from time import perf_counter

import bpy
from mathutils import Vector

from distance_face_checks import make_curve, mesh_area


def rectangle(x, y):
    return ((x, y, 0), (x + 2, y, 0), (x + 2, y + 2, 0), (x, y + 2, 0))


def figure_eight(x, y):
    return ((x, y, 0), (x + 2, y + 2, 0), (x, y + 2, 0), (x + 2, y, 0))


def run(module):
    fill = module.face_fill
    settings = bpy.context.scene.unit_settings
    settings.system = "IMPERIAL"
    settings.length_unit = "FEET"
    settings.scale_length = 0.3048
    loops = [rectangle(4 * i, 4 * j) for i in range(16) for j in range(16)]
    obj = make_curve("256 rectangular paths", *loops)
    start = perf_counter()
    origin, vertices, faces = fill.fill(obj)
    assert len(vertices) == 1024 and len(faces) == 256
    assert len({tuple(sorted(face)) for face in faces}) == len(faces)
    assert isclose(mesh_area(vertices, faces), 1024, abs_tol=0.002)
    assert (origin - Vector((31, 31, 0))).length < 1e-4, tuple(origin)
    print(f"256 disjoint closed paths: {perf_counter() - start:.3f} s")
    start = perf_counter()
    labels = list(module.measurements.labels(obj, settings, include_hidden=True))
    assert len(labels) == 1024 and all(text == "2 ft" for _, text in labels)
    print(f"1,024 exact scene-unit distance labels: {perf_counter() - start:.3f} s")

    crossings = [figure_eight(4 * i, 4 * j) for i in range(8) for j in range(6)]
    obj = make_curve("48 tiled figure-eights", *crossings)
    start = perf_counter()
    origin, vertices, faces = fill.fill(obj)
    assert len(vertices) == 240 and len(faces) == 96
    assert all(len(face) == 3 and len(set(face)) == 3 for face in faces)
    assert isclose(mesh_area(vertices, faces), 96, abs_tol=0.002)
    assert (origin - Vector((15, 11, 0))).length < 1e-4, tuple(origin)
    print(f"48 figure-eights split into 96 faces: {perf_counter() - start:.3f} s")

    paths = [((x - 1, y, 0), (x + 1, y, 0)) for x in range(0, 24, 3) for y in range(0, 24, 3)]
    obj = make_curve("64 curved closed paths", *paths)
    for spline in obj.data.splines:
        a, b = spline.bezier_points
        for point, direction in ((a, 1), (b, -1)):
            tangent = Vector((0, direction, 0))
            point.handle_right = point.co + tangent
            point.handle_left = point.co - tangent
    start = perf_counter()
    origin, vertices, faces = fill.fill(obj)
    assert len(vertices) > 4096 and len(faces) == 64
    assert isclose(mesh_area(vertices, faces), 153.6, abs_tol=0.1)
    assert (origin - Vector((10.5, 10.5, 0))).length < 1e-4, tuple(origin)
    labels = list(module.measurements.labels(obj, settings, include_hidden=True))
    assert len(labels) == 128 and all(text.startswith("≈") and text.endswith(" ft") for _, text in labels)
    print(f"64 curved closed paths with {len(vertices):,} generated mesh vertices: {perf_counter() - start:.3f} s")

    obj.data.splines[-1].bezier_points[-1].handle_left.z = 0.02
    assert not bpy.ops.spline_maker.add_face.poll()
    obj.data.splines[-1].bezier_points[-1].handle_left.z = 0
    obj.data.splines[-1].use_cyclic_u = False
    assert not bpy.ops.spline_maker.add_face.poll()
    obj.data.splines[-1].use_cyclic_u = True
    name = obj.name
    assert bpy.ops.ed.undo_push(message="Before dense Add Face") == {"FINISHED"}
    assert bpy.ops.spline_maker.add_face("EXEC_DEFAULT", True) == {"FINISHED"}
    mesh = bpy.context.active_object
    mesh_name = mesh.name
    assert mesh.type == "MESH" and len(mesh.data.vertices) == len(vertices)
    assert len(mesh.data.polygons) == 64 and obj.hide_get()
    assert bpy.ops.ed.undo() == {"FINISHED"}
    assert bpy.data.objects.get(mesh_name) is None
    assert not bpy.data.objects[name].hide_get()
    assert bpy.ops.ed.redo() == {"FINISHED"}
    assert bpy.context.active_object == bpy.data.objects[mesh_name]
