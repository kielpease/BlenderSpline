# SPDX-FileCopyrightText: 2026 Pease Technology
# SPDX-License-Identifier: GPL-3.0-or-later

"""Spline viewport controls and selection-aware sidebar navigation."""

import bpy

from .drawing_probe import SPLINE_MAKER_OT_draw_spline, draw_plane_setting


SIDEBAR_CATEGORY = "Spline"
_sidebar_selection = {}
_sidebar_updates = {}
_sidebar_return_tabs = {}


def _active_selection(context):
    if context.mode == "EDIT_CURVE":
        return context.edit_object
    obj = context.active_object
    return obj if context.mode == "OBJECT" and obj is not None and obj.select_get() else None


class SPLINE_MAKER_Preferences(bpy.types.AddonPreferences):
    bl_idname = __package__

    auto_switch_sidebar: bpy.props.BoolProperty(
        name="Auto-switch to Spline Panel on Selection",
        description=("Switch to the Spline tab when selecting a different editable Bezier curve "
                     "and restore the previous tab when selecting another object"),
        default=False,
        update=lambda self, context: reset_sidebar_following(),
    )

    def draw(self, context):
        self.layout.prop(self, "auto_switch_sidebar")


def _sidebar_follow_enabled(context):
    addon = context.preferences.addons.get(__package__)
    return addon is not None and addon.preferences.auto_switch_sidebar


def follow_active_object(context):
    """Track object changes and queue tab switches outside the draw callback."""
    if (context.window is None or context.area is None or context.area.type != "VIEW_3D"
            or not _sidebar_follow_enabled(context)):
        return
    area = context.area
    key = (context.window.as_pointer(), area.as_pointer())
    obj = _active_selection(context)
    signature = obj.as_pointer() if obj is not None else None
    previous = _sidebar_selection.get(key, signature)
    _sidebar_selection[key] = signature
    if not context.space_data.show_region_ui:
        _sidebar_updates.pop(key, None)
        _sidebar_return_tabs.pop(key, None)
        return
    sidebar = next((region for region in area.regions if region.type == "UI"), None)
    if sidebar is None:
        return
    current = sidebar.active_panel_category
    if current != SIDEBAR_CATEGORY:
        # A manual tab change ends the automatic switch for this viewport.
        _sidebar_return_tabs.pop(key, None)
    if previous == signature:
        return
    _sidebar_updates.pop(key, None)
    if obj is None:
        return

    from .curve_connections import editable_curve
    target = SIDEBAR_CATEGORY if editable_curve(obj) else _sidebar_return_tabs.get(key)
    if target and target != current:
        _sidebar_updates[key] = (context.window, area, signature, current, target)
        if not bpy.app.timers.is_registered(apply_sidebar_updates):
            bpy.app.timers.register(apply_sidebar_updates)


def apply_sidebar_updates():
    pending = tuple(_sidebar_updates.items())
    _sidebar_updates.clear()
    context = bpy.context
    if not _sidebar_follow_enabled(context):
        return
    for key, (window, area, signature, previous_category, target) in pending:
        try:
            if (window not in tuple(context.window_manager.windows)
                    or area not in tuple(window.screen.areas)
                    or area.type != "VIEW_3D" or not area.spaces.active.show_region_ui):
                _sidebar_selection.pop(key, None)
                continue
            sidebar = next((region for region in area.regions if region.type == "UI"), None)
            if sidebar is None or sidebar.active_panel_category != previous_category:
                continue
            with context.temp_override(window=window, area=area, region=sidebar):
                obj = _active_selection(context)
                if obj is None or obj.as_pointer() != signature:
                    continue
                sidebar.active_panel_category = target
                if target == SIDEBAR_CATEGORY:
                    _sidebar_return_tabs[key] = previous_category
                else:
                    _sidebar_return_tabs.pop(key, None)
                sidebar.tag_redraw()
        except (ReferenceError, TypeError):
            # The area or tab may no longer exist after a workspace change.
            _sidebar_selection.pop(key, None)
            _sidebar_return_tabs.pop(key, None)


def reset_sidebar_following():
    if bpy.app.timers.is_registered(apply_sidebar_updates):
        bpy.app.timers.unregister(apply_sidebar_updates)
    _sidebar_updates.clear()
    _sidebar_selection.clear()
    _sidebar_return_tabs.clear()


class VIEW3D_PT_spline_maker(bpy.types.Panel):
    bl_label = "Spline"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = SIDEBAR_CATEGORY
    bl_context = "objectmode"

    def draw(self, context):
        layout = self.layout.box()
        row = layout.row()
        row.operator_context = "INVOKE_REGION_WIN"
        row.operator(SPLINE_MAKER_OT_draw_spline.bl_idname)
        draw_plane_setting(layout, context)
        row = layout.row()
        row.operator_context = "EXEC_REGION_WIN"
        label = "6  Edit Active" if len(context.selected_objects) > 1 else "6  Edit Spline"
        row.operator("spline_maker.enter_edit", text=label)
        row.operator("spline_maker.attach_curves")
        from .curve_connections import selected_active_curve
        if selected_active_curve(context) is not None:
            row = layout.row(align=True)
            row.operator_context = "INVOKE_REGION_WIN"
            row.operator("spline_maker.make_planar")
            row.operator("spline_maker.add_face", icon="FACESEL")
        from .profile import draw_profile_settings
        draw_profile_settings(layout, context)
        from .display import draw_settings
        draw_settings(layout, context)


def draw_curve_add_menu(self, context):
    row = self.layout.row()
    row.operator_context = "INVOKE_REGION_WIN"
    row.operator(SPLINE_MAKER_OT_draw_spline.bl_idname, icon="CURVE_BEZCURVE")


CLASSES = (SPLINE_MAKER_Preferences, SPLINE_MAKER_OT_draw_spline, VIEW3D_PT_spline_maker)
