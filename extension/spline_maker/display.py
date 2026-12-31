# SPDX-FileCopyrightText: 2026 Pease Technology
# SPDX-License-Identifier: GPL-3.0-or-later

"""Readable source-curve overlay and viewport display controls."""

from collections import defaultdict

import blf
import bpy
import gpu
from bpy_extras.view3d_utils import location_3d_to_region_2d
from gpu_extras.batch import batch_for_shader

from .drawing_probe import draw_batch, refresh_plane_setting
from . import measurements, segment_selection, region_selection

DEFAULT_CURVE_COLOR = (0.65, 0.8, 0.95)

_handler = None
_native_handles = {}


def redraw(self, context):
    for manager in bpy.data.window_managers:
        for window in manager.windows:
            for area in window.screen.areas:
                if area.type == "VIEW_3D":
                    area.tag_redraw()


def viewport_overlays(context):
    from .vertex_selection import supported_curve
    return (context.area is not None and context.area.type == "VIEW_3D"
            and context.region is not None and context.region.type == "WINDOW"
            and context.region_data is not None
            and (context.mode == "OBJECT" or supported_curve(context))
            and context.space_data.overlay.show_overlays)


def active(context):
    return viewport_overlays(context) and context.window_manager.spline_maker_bright_curves


def draw():
    context = bpy.context
    from .ui import follow_active_object
    from .vertex_selection import selection_active
    follow_active_object(context)
    refresh_plane_setting(context)
    if (selection_active(context) and context.space_data.overlay.display_handle != "NONE"
            and not bpy.app.timers.is_registered(sync_native_handles)):
        bpy.app.timers.register(sync_native_handles)
    if viewport_overlays(context):
        if context.window_manager.spline_maker_bright_curves:
            draw_curves(context)
        if (context.window_manager.spline_maker_distances
                and context.window_manager.spline_maker_distance_mode == "ALL"):
            draw_distances(context)
    draw_transform_readout(context)


def restore_native_handles(spaces):
    for key in spaces:
        space, previous = _native_handles.pop(key)
        try:
            if space.overlay.display_handle == "NONE":
                space.overlay.display_handle = previous
        except ReferenceError:
            pass


def sync_native_handles():
    # Defer RNA writes until after the draw callback. Blender's native handle
    # overlay otherwise draws the same handles independently of our picker.
    from .vertex_selection import selection_active
    context = bpy.context
    active_spaces = set()
    for manager in bpy.data.window_managers:
        for window in manager.windows:
            for area in window.screen.areas:
                if area.type != "VIEW_3D":
                    continue
                region = next((region for region in area.regions if region.type == "WINDOW"), None)
                if region is None:
                    continue
                with context.temp_override(window=window, area=area, region=region):
                    if selection_active(context):
                        space = context.space_data
                        key = space.as_pointer()
                        active_spaces.add(key)
                        if space.overlay.display_handle != "NONE":
                            _native_handles[key] = (space, space.overlay.display_handle)
                            space.overlay.display_handle = "NONE"
    restore_native_handles(_native_handles.keys() - active_spaces)
    return 0.15 if _native_handles else None


def reset_native_handles():
    if bpy.app.timers.is_registered(sync_native_handles):
        bpy.app.timers.unregister(sync_native_handles)
    restore_native_handles(tuple(_native_handles))


def draw_curves(context):
    shader = gpu.shader.from_builtin("POLYLINE_UNIFORM_COLOR")
    if context.mode == "OBJECT":
        batches = defaultdict(list)
        for obj in object_curves(context):
            color = curve_line_color(context, obj)
            if color is None:
                continue
            projected = segment_selection.projected_segments(obj.data, obj.matrix_world,
                lambda p: location_3d_to_region_2d(context.region, context.region_data, p), include_hidden=True)
            batches[color, obj.spline_maker_curve_weight].extend(
                p for _, edges in projected for edge in edges for p in edge)
        for (color, weight), lines in batches.items():
            draw_curve_lines(shader, lines, color, weight)
        return
    obj = context.edit_object
    projected = segment_selection.viewport_segments(context)
    from .feasibility import active_mode
    if active_mode(context) is not None and segment_selection.composite(context):
        selected = region_selection.outline_keys(context)
    else:
        selected = {key for key, a, b in segment_selection.segments(obj.data)
                    if a.select_control_point and b.select_control_point}
    color = curve_line_color(context, obj)
    if color is not None:
        plain = [p for key, edges in projected if key not in selected for edge in edges for p in edge]
        draw_curve_lines(shader, plain, color, obj.spline_maker_curve_weight)
    chosen = [p for key, edges in projected if key in selected for edge in edges for p in edge]
    draw_curve_lines(shader, chosen, (0.35, 0.72, 1.0), obj.spline_maker_curve_weight)


def curve_line_color(context, obj):
    if obj.spline_maker_use_curve_color:
        return tuple(obj.spline_maker_curve_color)
    if obj.spline_maker_curve_weight == 1:
        return None  # Blender already draws the native curve at its default weight.
    theme = context.preferences.themes[0].view_3d
    return tuple(theme.wire_edit if context.mode == "EDIT_CURVE" else theme.wire)


def draw_curve_lines(shader, lines, color, weight):
    if lines:
        shader.bind()
        shader.uniform_float("viewportSize", gpu.state.viewport_get()[2:])
        shader.uniform_float("lineWidth", float(weight))
        shader.uniform_float("color", (*color, 1.0))
        batch_for_shader(shader, "LINES", {"pos": lines}).draw(shader)


def distance_color(obj):
    return tuple(obj.spline_maker_curve_color) if obj.spline_maker_use_curve_color else DEFAULT_CURVE_COLOR


def distance_objects(context):
    if context.mode == "OBJECT":
        return [obj for obj in context.visible_objects if obj.type == "CURVE" and obj.select_get()
                and obj.data.splines and all(spline.type == "BEZIER" for spline in obj.data.splines)]
    return [context.edit_object]


def draw_distances(context):
    region = context.region
    labels = []
    for obj in distance_objects(context):
        color = distance_color(obj)
        for center, text in measurements.labels(obj, context.scene.unit_settings,
                                                 include_hidden=context.mode == "OBJECT"):
            pixel = location_3d_to_region_2d(region, context.region_data, center)
            if pixel is not None and 0 <= pixel.x < region.width and 0 <= pixel.y < region.height:
                labels.append((pixel, text, color))
    draw_distance_labels(context, labels)


def draw_hover_distance(context, window_pixel):
    manager = context.window_manager
    if (not manager.spline_maker_distances or manager.spline_maker_distance_mode != "HOVER"
            or not viewport_overlays(context)):
        return
    from .vertex_selection import pointer_in_viewport
    pointer = pointer_in_viewport(context, window_pixel)
    if pointer is None:
        return
    region = context.region

    def project(point):
        return location_3d_to_region_2d(region, context.region_data, point)

    projected = (((obj, key), edges) for obj in distance_objects(context)
                 for key, edges in segment_selection.projected_segments(
                     obj.data, obj.matrix_world, project, include_hidden=context.mode == "OBJECT"))
    hit = segment_selection.pick(projected, pointer)
    if hit is None:
        return
    obj, (spline, start) = hit
    points = obj.data.splines[spline].bezier_points
    label = measurements.segment_label(points[start], points[(start + 1) % len(points)],
                                       obj.matrix_world, context.scene.unit_settings)
    if label is None:
        return
    center, text = label
    color = distance_color(obj)
    pixel = project(center)
    if pixel is not None:
        midpoint = (pixel.x + region.x, pixel.y + region.y)
        if pointer_in_viewport(context, midpoint) is not None:
            draw_distance_labels(context, [(midpoint, text, color)])
            return
    # A visible stretch of a long segment can be hovered with its midpoint
    # outside the viewport. Keep the measurement alongside the pointer there.
    offset = 18 if pointer[1] + 30 < region.height else -18
    draw_distance_labels(context, [((window_pixel[0], window_pixel[1] + offset), text, color)])


def draw_distance_labels(context, labels):
    if not labels:
        return
    font = 0
    blf.size(font, max(12, round(13 * context.preferences.system.ui_scale)))
    positions, backgrounds = [], []
    for (cx, cy), text, color in labels:
        width, height = blf.dimensions(font, text)
        x, y = cx - width * 0.5, cy - height * 0.5
        positions.append((x, y, text, color))
        a, b = (x - 3, y - 3), (x + width + 3, y - 3)
        c, d = (b[0], y + height + 3), (a[0], y + height + 3)
        backgrounds.extend((a, b, c, a, c, d))
    shader = gpu.shader.from_builtin("UNIFORM_COLOR")
    draw_batch(shader, "TRIS", backgrounds, (0.09, 0.11, 0.14, 1.0))
    for x, y, text, color in positions:
        blf.position(font, x, y, 0)
        blf.color(font, *color, 1.0)
        blf.draw(font, text)


def draw_transform_readout(context):
    from .tangent_drag import _active
    if (_active is None or context.window is None or context.area is None or context.region is None
            or tuple(item.as_pointer() for item in (context.window, context.area, context.region)) != _active.key
            or not _active.viewport.matches(context)):
        return
    center = location_3d_to_region_2d(context.region, context.region_data, _active.center_world)
    if center is None:
        return
    font = 0
    blf.size(font, 14)
    width, height = blf.dimensions(font, _active.readout)
    offset = 95 * context.preferences.system.ui_scale
    x = center.x + offset
    if x + width + 12 > context.region.width:
        x = center.x - offset - width
    x = max(8, min(x, context.region.width - width - 12))
    y = max(8, min(center.y + 12, context.region.height - height - 18))
    background = ((x - 6, y - 5), (x + width + 6, y - 5),
                  (x + width + 6, y + height + 5), (x - 6, y + height + 5))
    shader = gpu.shader.from_builtin("UNIFORM_COLOR")
    draw_batch(shader, "TRI_FAN", background, (0.08, 0.1, 0.13, 1.0))
    blf.position(font, x, y, 0)
    blf.color(font, 1.0, 1.0, 1.0, 1.0)
    blf.draw(font, _active.readout)


def object_curves(context):
    # Keep Blender's native selection outline on selected objects. Point.hide
    # only affects Edit Mode; it must not erase visible Object Mode geometry.
    return [obj for obj in context.visible_objects if obj.type == "CURVE" and not obj.select_get()
            and obj.data.splines and all(s.type == "BEZIER" for s in obj.data.splines)]


class SPLINE_MAKER_OT_set_direction_wings(bpy.types.Operator):
    bl_idname = "spline_maker.set_direction_wings"
    bl_label = "Direction wings (normals)"
    bl_description = "Show or hide curve direction wings in every 3D Viewport in this file"
    bl_options = {"INTERNAL"}

    visible: bpy.props.BoolProperty(options={"SKIP_SAVE"})

    @classmethod
    def poll(cls, context):
        return context.mode == "EDIT_CURVE" and context.area is not None and context.area.type == "VIEW_3D"

    def execute(self, context):
        # Store the choice in Blender's viewport overlays so the .blend keeps
        # it, including for workspaces and editors that are currently inactive.
        for screen in bpy.data.screens:
            for area in screen.areas:
                for space in area.spaces:
                    if space.type == "VIEW_3D" and space.overlay.show_curve_normals != self.visible:
                        space.overlay.show_curve_normals = self.visible
        redraw(None, context)
        return {"FINISHED"}


def draw_settings(layout, context):
    from .curve_connections import selected_active_curve
    from .vertex_selection import supported_curve

    layout.separator()
    layout.label(text="Curve display")
    if context.mode == "EDIT_CURVE":
        visible = context.space_data.overlay.show_curve_normals
        icon = "CHECKBOX_HLT" if visible else "CHECKBOX_DEHLT"
        row = layout.row()
        row.alignment = "LEFT"
        row.operator("spline_maker.set_direction_wings", icon=icon, emboss=False).visible = not visible
    manager = context.window_manager
    layout.prop(manager, "spline_maker_distances", text="Distances")
    if manager.spline_maker_distances:
        layout.row(align=True).prop(manager, "spline_maker_distance_mode", expand=True)
    layout.prop(manager, "spline_maker_bright_curves", text="Bright spline overlay")
    obj = context.edit_object if supported_curve(context) else selected_active_curve(context)
    if obj is None:
        return
    row = layout.row()
    row.enabled = manager.spline_maker_bright_curves or manager.spline_maker_distances
    row.prop(obj, "spline_maker_use_curve_color")
    row = layout.row()
    row.enabled = obj.spline_maker_use_curve_color and (
        manager.spline_maker_bright_curves or manager.spline_maker_distances)
    row.prop(obj, "spline_maker_curve_color")
    row = layout.row()
    row.enabled = manager.spline_maker_bright_curves
    row.prop(obj, "spline_maker_curve_weight")


def register():
    global _handler
    bpy.types.WindowManager.spline_maker_bright_curves = bpy.props.BoolProperty(
        name="Bright spline overlay", default=True, options={"SKIP_SAVE"}, update=redraw,
    )
    bpy.types.WindowManager.spline_maker_distances = bpy.props.BoolProperty(
        name="Distances", description="Show lengths at the midpoints of straight and curved segments",
        default=False, options={"SKIP_SAVE"}, update=redraw,
    )
    bpy.types.WindowManager.spline_maker_distance_mode = bpy.props.EnumProperty(
        name="Distance display",
        items=(("ALL", "All", "Show the distance of every segment"),
               ("HOVER", "On Hover", "Show only the distance of the nearest segment under the pointer")),
        default="ALL", options={"SKIP_SAVE"}, update=redraw,
    )
    bpy.types.Object.spline_maker_use_curve_color = bpy.props.BoolProperty(
        name="Use Spline Color", description="Use this curve object's custom viewport color",
        default=True, update=redraw,
    )
    bpy.types.Object.spline_maker_curve_color = bpy.props.FloatVectorProperty(
        name="Spline Color", description="Color of this curve object's overlay and distance labels",
        subtype="COLOR", size=3, min=0, max=1, default=DEFAULT_CURVE_COLOR, update=redraw,
    )
    bpy.types.Object.spline_maker_curve_weight = bpy.props.IntProperty(
        name="Spline Weight", description="Width of this curve object's viewport outline in pixels",
        subtype="PIXEL", min=1, max=64, soft_max=12, default=1, update=redraw,
    )
    if not bpy.app.background:
        _handler = bpy.types.SpaceView3D.draw_handler_add(draw, (), "WINDOW", "POST_PIXEL")


def unregister():
    global _handler
    reset_native_handles()
    if _handler is not None:
        bpy.types.SpaceView3D.draw_handler_remove(_handler, "WINDOW")
        _handler = None
    for manager in bpy.data.window_managers:
        manager.property_unset("spline_maker_bright_curves")
        manager.property_unset("spline_maker_distances")
        manager.property_unset("spline_maker_distance_mode")
    del bpy.types.WindowManager.spline_maker_bright_curves
    del bpy.types.WindowManager.spline_maker_distances
    del bpy.types.WindowManager.spline_maker_distance_mode
    del bpy.types.Object.spline_maker_use_curve_color
    del bpy.types.Object.spline_maker_curve_color
    del bpy.types.Object.spline_maker_curve_weight
    redraw(None, bpy.context)


CLASSES = (SPLINE_MAKER_OT_set_direction_wings,)
