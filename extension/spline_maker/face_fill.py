# SPDX-FileCopyrightText: 2026 Pease Technology
# SPDX-License-Identifier: GPL-3.0-or-later

"""Turn closed coplanar Bézier boundaries into a native mesh."""

from math import isfinite

import bpy
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt, tessellate_polygon

from .curve_connections import selected_active_curve
from .region_geometry import cross, edges, inside
from .segment_selection import curve_edges, segments

_EPSILON = 1e-7


def planar_source(obj):
    """Use world-oriented offsets to retain scaling and parent transforms."""
    splines = obj.data.splines
    if any(not spline.use_cyclic_u or len(spline.bezier_points) < 2 for spline in splines):
        raise ValueError("Close every spline in this object before adding a face")

    anchor = splines[0].bezier_points[0].co
    origin = obj.matrix_world @ anchor
    linear = obj.matrix_world.to_3x3()
    paths = [[] for _ in splines]
    for (index, _), a, b in segments(obj.data, include_hidden=True):
        paths[index].append(tuple(linear @ (p - anchor) for p in (a.co, a.handle_right, b.handle_left, b.co)))
    points = [point for path in paths for controls in path for point in controls]
    if not all(isfinite(value) for point in (origin, *points) for value in point):
        raise ValueError("Spline coordinates are out of range")

    u = max(points, key=lambda point: point.length_squared)
    scale = u.length
    if not scale:
        raise ValueError("The splines have no area")
    u = u / scale
    normal = max((u.cross(point / scale) for point in points), key=lambda axis: axis.length_squared)
    if normal.length < _EPSILON:
        raise ValueError("The splines have no area")
    normal.normalize()
    if any(abs(point.dot(normal)) > scale * 1e-5 for point in points):
        raise ValueError("All splines and their handles must share a plane. Use Make Planar first")
    # Choose a repeatable normal even when the curve direction is reversed.
    dominant = max(range(3), key=lambda axis: abs(normal[axis]))
    if normal[dominant] < 0:
        normal.negate()
    return paths, origin, u, normal.cross(u), scale


def polygon_for(path, u, v, scale):
    # Use the same adaptive subdivision as segment picking, in normalized
    # plane coordinates. A small hole gets its own sampling tolerance.
    start = path[0][0]
    extent = max((point - start).length for controls in path for point in controls)
    if extent <= scale * _EPSILON:
        raise ValueError("Each closed spline must enclose an area")
    factor = 8192 / extent
    normalization = scale * factor

    def project(point):
        return point.dot(u) * factor, point.dot(v) * factor

    polygon = []
    for controls in path:
        for a, _ in curve_edges(controls, project):
            point = Vector((a[0] / normalization, a[1] / normalization))
            if not polygon or (point - polygon[-1]).length > _EPSILON:
                polygon.append(point)
    if len(polygon) > 1 and (polygon[0] - polygon[-1]).length <= _EPSILON:
        polygon.pop()
    if len(polygon) < 3:
        raise ValueError("Each closed spline must enclose an area")
    baseline = max(polygon, key=lambda point: (point - polygon[0]).length_squared)
    if not any(abs(cross(polygon[0], baseline, point)) > _EPSILON ** 2 for point in polygon):
        raise ValueError("Each closed spline must enclose an area")

    # CDT accepts oriented input polygons. A self-crossing path can have
    # zero signed area, so final inclusion is determined geometrically below.
    if sum(a.x * b.y - b.x * a.y for a, b in edges(polygon)) < 0:
        polygon.reverse()
    return polygon


def face_inside(face, vertices, boundaries):
    # A vertex average can leave a concave face or fall in a hole. Use the
    # centroid of an interior triangle instead.
    polygon = [vertices[index].to_3d() for index in face]
    triangles = tessellate_polygon([polygon])
    if not triangles:
        return False
    triangle = max(triangles, key=lambda tri: abs(cross(*(polygon[index] for index in tri))))
    point = sum((polygon[index] for index in triangle), Vector()) / 3
    return sum(inside(point.xy, boundary) for boundary in boundaries) % 2 == 1


def surface_centroid(vertices, faces):
    """Area-weight the filled faces in the normalized plane."""
    area = moment_x = moment_y = 0.0
    for face in faces:
        a = vertices[face[0]]
        face_area = face_x = face_y = 0.0
        # Signed triangles from the first vertex also integrate concave faces:
        # any triangle outside the polygon is canceled by opposite winding.
        for first, second in zip(face[1:], face[2:]):
            b, c = vertices[first], vertices[second]
            weight = cross(a, b, c)
            face_area += weight
            face_x += weight * (a.x + b.x + c.x)
            face_y += weight * (a.y + b.y + c.y)
        if face_area:
            sign = 1 if face_area > 0 else -1
            area += abs(face_area)
            moment_x += sign * face_x
            moment_y += sign * face_y
    if not area:
        raise ValueError("The closed splines do not enclose any fillable faces")
    return moment_x / (3 * area), moment_y / (3 * area)


def fill(obj):
    paths, origin, u, v, scale = planar_source(obj)
    boundaries = [polygon_for(path, u, v, scale) for path in paths]
    vertices, input_faces = [], []
    for boundary in boundaries:
        input_faces.append(list(range(len(vertices), len(vertices) + len(boundary))))
        vertices.extend(boundary)

    # Type 5 splits intersections and produces valid mesh polygons, with
    # support edges where a region with a hole needs more than one face.
    vertices, _, cells, *_ = delaunay_2d_cdt(vertices, [], input_faces, 5, _EPSILON, False)
    faces = [cell for cell in cells if face_inside(cell, vertices, boundaries)]
    center_x, center_y = surface_centroid(vertices, faces)
    center_world = origin + scale * (center_x * u + center_y * v)

    used = sorted({index for face in faces for index in face})
    remap = {index: new_index for new_index, index in enumerate(used)}
    coords = [scale * ((vertices[index].x - center_x) * u + (vertices[index].y - center_y) * v)
              for index in used]
    return center_world, coords, [[remap[index] for index in face] for face in faces]


class SPLINE_MAKER_OT_add_face(bpy.types.Operator):
    bl_idname = "spline_maker.add_face"
    bl_label = "Add Face"
    bl_description = "Create a mesh from closed planar splines and keep the original curve hidden"
    bl_options = {"UNDO", "INTERNAL"}

    @classmethod
    def poll(cls, context):
        obj = selected_active_curve(context)
        if obj is None:
            cls.poll_message_set("Select a Bézier curve in Object Mode")
            return False
        try:
            planar_source(obj)
        except ValueError as error:
            cls.poll_message_set(str(error))
            return False
        return True

    def execute(self, context):
        source = selected_active_curve(context)
        try:
            origin, vertices, faces = fill(source)
        except (ValueError, RuntimeError) as error:
            self.report({"WARNING"}, str(error))
            return {"CANCELLED"}

        name = f"{source.name} Faces"
        mesh = bpy.data.meshes.new(name)
        obj = None
        try:
            mesh.from_pydata(vertices, [], faces)
            if mesh.validate():
                raise ValueError("The outline produced invalid mesh faces")
            mesh.update()
            obj = bpy.data.objects.new(name, mesh)
            obj.location = origin
            context.collection.objects.link(obj)
        except (ValueError, RuntimeError) as error:
            if obj is not None:
                bpy.data.objects.remove(obj, do_unlink=True)
            bpy.data.meshes.remove(mesh)
            self.report({"WARNING"}, str(error))
            return {"CANCELLED"}

        for selected in context.selected_objects:
            selected.select_set(False)
        source.hide_set(True)
        source.hide_render = True
        obj.select_set(True)
        context.view_layer.objects.active = obj
        self.report({"INFO"}, f"Created {len(faces)} {'face' if len(faces) == 1 else 'faces'}")
        return {"FINISHED"}


CLASSES = (SPLINE_MAKER_OT_add_face,)
