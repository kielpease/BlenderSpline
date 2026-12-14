"""Exercise measurements and planar mesh output in Blender."""

from math import isclose
from types import SimpleNamespace

import bpy
from mathutils import Vector

from lifecycle_checks import activate, geometry


def make_curve(name, *paths, closed=True):
    data = bpy.data.curves.new(name, "CURVE")
    data.dimensions = "3D"
    for path in paths:
        spline = data.splines.new("BEZIER")
        spline.bezier_points.add(len(path) - 1)
        for point, coordinate in zip(spline.bezier_points, path):
            point.co = coordinate
            point.handle_left_type = point.handle_right_type = "FREE"
            point.handle_left = point.handle_right = coordinate
        spline.use_cyclic_u = closed
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    activate(obj)
    return obj


def measure_distances(module):
    measurements = module.measurements
    chosen = make_curve("Measured edge", ((-1, 1, 0), (2, 5, 0)), closed=False)
    chosen.scale = (2, 1, 1)
    chosen.location = (5, -2, 3)
    bpy.context.view_layer.update()
    settings = SimpleNamespace(system="METRIC", scale_length=0.1, length_unit="CENTIMETERS", use_separate=False)
    center, text = next(measurements.labels(chosen, settings))
    assert (center - Vector((6, 1, 3))).length < 1e-5
    assert text == "72.111 cm", text
    settings.system, settings.scale_length, settings.length_unit = "IMPERIAL", 0.3048, "FEET"
    assert measurements.format_distance(2.5, settings) == "2.5 ft"
    settings.system = "NONE"
    assert measurements.format_distance(1.25, settings) == "1.25"
    points = chosen.data.splines[0].bezier_points
    points[0].hide = True
    assert not list(measurements.labels(chosen, settings))
    assert len(list(measurements.labels(chosen, settings, include_hidden=True))) == 1
    points[0].hide = False
    controls = tuple(Vector(v) for v in ((0, 0, 0), (0, 2, 0), (2, 2, 0), (2, 0, 0)))
    length, halfway, curved = measurements.measure(controls)
    assert curved and isclose(length, 4, abs_tol=0.0002)
    assert (halfway - Vector((1, 1.5, 0))).length < 1e-5
    assert measurements.measure((Vector(),) * 4) is None


def mesh_area(vertices, faces):
    return sum(sum((vertices[a].cross(vertices[b]) for a, b in zip(face, face[1:] + face[:1])), Vector()).length / 2
               for face in faces)


def check_mesh(module):
    face_fill = module.face_fill
    square = ((0, 0, 0), (6, 0, 0), (6, 6, 0), (0, 6, 0))
    hole = ((1, 2, 0), (3, 2, 0), (3, 4, 0), (1, 4, 0))
    crossing = ((-2, -1, 0), (2, 1, 0), (-2, 1, 0), (2, -1, 0))
    obj = make_curve("Square fill", square)
    origin, vertices, faces = face_fill.fill(obj)
    assert len(vertices) == 4 and len(faces) == 1 and len(faces[0]) == 4
    assert isclose(mesh_area(vertices, faces), 36, abs_tol=1e-4)
    assert (origin - Vector((3, 3, 0))).length < 1e-5
    assert {tuple(round(value, 5) for value in origin + vertex) for vertex in vertices} == set(square)
    obj = make_curve("Square with hole", square, hole)
    origin, vertices, faces = face_fill.fill(obj)
    assert len(vertices) == 8 and isclose(mesh_area(vertices, faces), 32, abs_tol=1e-4)
    assert (origin - Vector((3.125, 3, 0))).length < 1e-5
    shifted = ((10, 1, 0), (12, 1, 0), (12, 3, 0), (10, 3, 0))
    obj = make_curve("Separate outlines", square, shifted)
    origin, vertices, faces = face_fill.fill(obj)
    assert len(vertices) == 8 and len(faces) == 2
    assert (origin - Vector((3.8, 2.9, 0))).length < 1e-5
    concave = ((0, 0, 0), (6, 0, 0), (6, 2, 0), (2, 2, 0), (2, 6, 0), (0, 6, 0))
    obj = make_curve("Concave outline", concave[::-1])
    origin, vertices, faces = face_fill.fill(obj)
    assert len(faces) == 1 and isclose(mesh_area(vertices, faces), 20, abs_tol=1e-4)
    assert (origin - Vector((2.2, 2.2, 0))).length < 1e-5
    overlapping = tuple((x + 3, y + 2, z) for x, y, z in square)
    obj = make_curve("Overlapping outlines", square, overlapping)
    _, vertices, faces = face_fill.fill(obj)
    assert len(faces) == 2 and isclose(mesh_area(vertices, faces), 48, abs_tol=1e-4)

    obj = make_curve("Open outline", square, closed=False)
    assert not bpy.ops.spline_maker.add_face.poll()
    raised = tuple((x, y, 1) for x, y, _ in hole)
    obj = make_curve("Separate planes", square, raised)
    assert not bpy.ops.spline_maker.add_face.poll()
    obj = make_curve("Nonplanar handle", square)
    obj.data.splines[0].bezier_points[0].handle_right.z = 1
    assert not bpy.ops.spline_maker.add_face.poll()

    obj = make_curve("Curved two-anchor loop", ((-2, 0, 0), (2, 0, 0)))
    a, b = obj.data.splines[0].bezier_points
    a.handle_left, a.handle_right = (-2, -2, 0), (-2, 2, 0)
    b.handle_left, b.handle_right = (2, 2, 0), (2, -2, 0)
    _, vertices, faces = face_fill.fill(obj)
    assert len(vertices) > 4 and len(faces) == 1
    assert isclose(mesh_area(vertices, faces), 9.6, abs_tol=0.01)

    obj = make_curve("Figure eight", crossing)
    obj.location = (3, 4, 5)
    obj.rotation_euler.x = 0.7
    obj.scale = (1.5, 0.5, 2)
    bpy.context.view_layer.update()
    origin, vertices, faces = face_fill.fill(obj)
    assert len(vertices) == 5 and len(faces) == 2 and set(map(len, faces)) == {3}
    shared, = set(faces[0]) & set(faces[1])
    assert (origin + vertices[shared] - obj.location).length < 1e-5
    source_name, original = obj.name, geometry(obj)
    assert bpy.ops.ed.undo_push(message="Before Add Face") == {"FINISHED"}
    assert bpy.ops.spline_maker.add_face("EXEC_DEFAULT", True) == {"FINISHED"}
    mesh = bpy.context.active_object
    mesh_name = mesh.name
    assert mesh.type == "MESH" and len(mesh.data.polygons) == 2
    assert (mesh.location - origin).length < 1e-5
    assert obj.hide_get() and obj.hide_render and geometry(obj) == original
    bpy.context.view_layer.update()
    assert (mesh.matrix_world @ mesh.data.vertices[shared].co - obj.location).length < 1e-5
    assert bpy.ops.ed.undo() == {"FINISHED"}
    assert bpy.data.objects.get(mesh_name) is None
    obj = bpy.data.objects[source_name]
    assert not obj.hide_get() and not obj.hide_render and geometry(obj) == original
    assert bpy.ops.ed.redo() == {"FINISHED"}
    assert bpy.context.active_object == bpy.data.objects[mesh_name]
    assert (bpy.context.active_object.location - origin).length < 1e-5


def run(module):
    measure_distances(module)
    check_mesh(module)
