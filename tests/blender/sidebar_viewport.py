"""Check sidebar tab switching in an isolated window with --enable-event-simulate."""

import os
from pathlib import Path
import sys
import traceback

import bpy
from bpy_extras.view3d_utils import location_3d_to_region_2d
from mathutils import Quaternion, Vector

sys.path.insert(0, str(Path(__file__).parent))
from lifecycle_checks import viewport
from lifecycle_viewport import send
from profile_checks import line


def click(point):
    send(point, "LEFTMOUSE")
    send(point, "LEFTMOUSE", "RELEASE")


def project(obj, point):
    context = bpy.context
    return location_3d_to_region_2d(context.region, context.region_data, obj.matrix_world @ Vector(point))


def expect_tab(sidebar, category):
    # The sidebar layout can redraw a frame after selection and timer callbacks.
    for _ in range(5):
        if sidebar.active_panel_category == category:
            return
        yield f"wait for the {category} sidebar tab"
    assert sidebar.active_panel_category == category, sidebar.active_panel_category


def check(archive, test_directory, industry):
    context = bpy.context
    context.preferences.filepaths.temporary_directory = str(test_directory)
    repo = next(repo for repo in context.preferences.extensions.repos if repo.module == "user_default")
    assert Path(repo.directory).resolve().is_relative_to(test_directory)
    assert bpy.ops.extensions.package_install_files(
        filepath=str(archive), repo=repo.module, enable_on_install=True
    ) == {"FINISHED"}
    preferences = context.preferences.addons[f"bl_ext.{repo.module}.spline_maker"].preferences
    assert not preferences.auto_switch_sidebar
    if industry:
        preset = Path(bpy.utils.preset_paths("keyconfig")[0]) / "Industry_Compatible.py"
        assert bpy.ops.preferences.keyconfig_activate(filepath=str(preset)) == {"FINISHED"}
    context.region_data.view_rotation = Quaternion()
    context.region_data.view_perspective = "ORTHO"
    context.region_data.view_distance = 15
    context.space_data.show_region_ui = True
    send((190, 170), "ESC")
    yield "dismiss startup"

    for obj in context.scene.objects:
        obj.hide_set(True)
    curve = line("Sidebar spline")
    curve.location.x = -5
    assert bpy.ops.mesh.primitive_cube_add(size=1.6, location=(3, 0, 0)) == {"FINISHED"}
    box = context.active_object
    context.view_layer.update()
    sidebar = next(region for region in context.area.regions if region.type == "UI")
    sidebar.active_panel_category = "Item"
    yield "show the Item tab for the box"
    assert sidebar.active_panel_category == "Item"

    curve_point = project(curve, (1, 0, 0))
    box_point = project(box, (0, 0, 0))
    send(curve_point)
    yield "hover the spline"
    click(curve_point)
    yield "select the spline with the default preference"
    assert context.active_object == curve
    assert sidebar.active_panel_category == "Item"

    preferences.auto_switch_sidebar = True
    yield "enable follow with a spline already active"
    assert sidebar.active_panel_category == "Item"
    click(box_point)
    yield "select the box"
    assert context.active_object == box
    click(curve_point)
    yield "select the spline with follow enabled"
    assert context.active_object == curve
    yield from expect_tab(sidebar, "Spline")

    click(box_point)
    yield "leave the spline and restore Item"
    yield from expect_tab(sidebar, "Item")
    sidebar.active_panel_category = "View"
    context.area.tag_redraw()
    yield "choose View before selecting another spline"
    click(curve_point)
    yield "switch from View to Spline"
    yield from expect_tab(sidebar, "Spline")
    click(box_point)
    yield "leave the spline and restore View"
    yield from expect_tab(sidebar, "View")
    click(curve_point)
    yield "switch from View to Spline again"
    yield from expect_tab(sidebar, "Spline")
    sidebar.active_panel_category = "Item"
    context.area.tag_redraw()
    yield "manually choose Item while the spline is active"
    click(curve_point)
    yield "click the same spline"
    assert sidebar.active_panel_category == "Item"
    send(curve_point, "SIX")
    yield "edit the same spline"
    assert context.mode == "EDIT_CURVE"
    assert sidebar.active_panel_category == "Item"
    send(curve_point, "RET")
    yield "finish spline editing"
    assert context.mode == "OBJECT"
    assert sidebar.active_panel_category == "Item"

    click(box_point)
    yield "switch to a different object after manually choosing Item"
    assert context.active_object == box
    assert sidebar.active_panel_category == "Item"
    sidebar.active_panel_category = "View"
    context.space_data.show_region_ui = False
    yield "close the sidebar"
    click(curve_point)
    yield "select the spline with the sidebar closed"
    assert context.active_object == curve
    assert not context.space_data.show_region_ui
    context.space_data.show_region_ui = True
    yield "reopen the sidebar"
    assert sidebar.active_panel_category == "View"

    preferences.auto_switch_sidebar = False
    click(box_point)
    yield "select the box with follow disabled again"
    click(curve_point)
    yield "select the spline with follow disabled again"
    assert context.active_object == curve
    assert sidebar.active_panel_category == "View"


def main():
    archive, preset = sys.argv[sys.argv.index("--") + 1:]
    test_directory = Path(os.environ["BLENDER_USER_RESOURCES"]).resolve()
    result = test_directory / "sidebar-viewport.txt"
    steps = check(Path(archive).resolve(), test_directory, preset == "industry")
    phase = "startup"

    def tick():
        nonlocal phase
        try:
            with viewport():
                phase = next(steps)
            return 0.35
        except StopIteration:
            result.write_text(f"PASS on Blender {bpy.app.version_string} ({preset})", encoding="utf-8")
        except Exception:
            result.write_text(f"{phase}\n{traceback.format_exc()}", encoding="utf-8")
        bpy.ops.wm.quit_blender()
        return None

    bpy.app.timers.register(tick, first_interval=1.5)


if __name__ == "__main__":
    main()
