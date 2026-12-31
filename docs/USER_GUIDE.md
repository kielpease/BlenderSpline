# Spline user guide

This guide covers Spline **1.2.5**, verified on Blender **5.2.5 LTS for Windows**. The ZIP installs as **Spline** and uses the extension ID `spline_maker` for upgrades from earlier builds.

Version **1.1.0** adds Circle Sides/Roll and shaded sidebar boxes. See the [test results](TEST_PLAN.md#110-circle-controls-sidebar-contrast-and-usage-information--2026-11-27) for the exact validation scope and remaining cases.

## Install or update

Install an available release from [Blender Extensions](https://extensions.blender.org/add-ons/spline-maker/) or [GitHub releases](https://github.com/kielpease/BlenderSpline/releases). To install 1.2.5 from this checkout, use the local stable installer or build `dist/spline-1.2.5.zip`. [Build instructions](BUILD.md#build-and-validate)

In Blender, open **Edit → Preferences → Get Extensions**. From the top-right menu, choose **Install from Disk** and select the ZIP. Enable **Spline** under **Add-ons** if needed. If Blender reports an already-registered class during an upgrade, restart and check the installed version under **Add-ons** before enabling it again.

Expand **Spline** under **Add-ons** to find the **Website** link to the GitHub repository.

## Draw an outline

1. In Object Mode, orient the viewport and put the 3D cursor at the desired drawing depth. Choose **Add → Curve → Draw Spline**, marked with a Bézier icon, or use **Draw Spline** in the **Spline** sidebar tab. Open the sidebar with **N** in the Default keymap or **Ctrl+]** in Industry Compatible. The starting view fixes the drawing plane for that spline.
2. Click for a corner or click-drag to make a vertex with linked tangent handles. Hold **Shift** on the first point to snap to the drawing-plane grid. Hold it on later points for 45° direction steps.
3. Press **Backspace** or **Ctrl+Z** to remove the last preview point. Right-click or press **Enter** after at least two vertices to finish an open spline. To close a spline with three or more vertices, click its first point. Click-drag from that first point to set linked handles at the seam.
4. Press **Esc** or click **Cancel** to discard the drawing. Once the spline is finished, Blender Undo removes the created curve object in one step.

You can also press **T** to show the left viewport toolbar, click and hold **Add Cube**, and choose **Draw Spline** from the primitive-tool flyout.

In perspective and angled orthographic views, set **Drawing Plane** to **View Plane** (default), **XY**, **XZ**, or **YZ** before placing points. Find the dropdown in the **Spline** sidebar or in the active Draw Spline tool settings at the top of the viewport. The 3D cursor sets the depth, and the plane stays fixed once drawing starts. Standard orthographic views choose their matching plane automatically and show **Auto · Orbit to choose**.

![Draw Spline in the left toolbar primitive-tool flyout](images/draw-spline-toolbar.png)

![Draw Spline with a Bézier icon at the bottom of Blender’s Add Curve submenu](images/draw-spline-menu.png)

![A drawing preview with an arched top, straight sides, and the first anchor ready to close the outline](images/draw-spline.png)

You can orbit, pan, or zoom during drawing. Click placement works best when you can see the drawing plane. In an edge-on view, rotate the viewport back toward that plane before placing another point.

## Show segment distances

Enable **Spline → Curve display → Distances**. Choose **All** to label every segment or **On Hover** to show a single measurement when the pointer is near a segment. In Object Mode, measurements cover selected Bézier curves. In Curve Edit Mode, they cover the visible segments of the curve you are editing. **Show Overlays** must be on.

Straight spans show the distance between their anchors. Curved spans show an approximate length (marked **≈**) halfway along the curve. Labels face the viewport and follow the Scene Units settings, including unit scale. The measurements refer to the source path.

In Curve Edit Mode, changing **Direction wings (normals)** in one Spline sidebar applies the setting to the other 3D Viewports in the file, including other workspaces. Save the .blend to retain the setting. **Distances**, **All / On Hover**, and **Bright spline overlay** share their session settings across viewports.

## Change a curve's display

Select a Bézier curve in Object Mode or open **Edit Spline**. Under **Curve display**, choose its **Spline Color** and set **Spline Weight** in pixels. Weight defaults to **1 px**. Turn off **Use Spline Color** to use the Blender theme for the outline while keeping the weight. Distance labels use the object's chosen color when enabled and the default label color otherwise.

These controls apply to the active curve object, including all paths attached to it, and are saved with the .blend. **Bright spline overlay** and Blender's **Show Overlays** control outline visibility. Selected objects in Object Mode keep Blender's selection outline. Deselect a curve to see its own overlay in Object Mode.

## Make a face from a closed outline

Select a Bézier curve in Object Mode and click **Spline → Add Face**. All paths in the active object must be closed and share a plane, including their Bézier handles. If needed, use **Make Planar** beside **Add Face** to flatten the entire active curve. Use the original **Drawing Plane** when available, or choose **View Plane**. In Edit Mode, **Make Planar** flattens the selected vertices and handles.

A figure-eight makes two faces sharing a mesh vertex at the crossing. Nested outlines can cut holes. Curved outlines are sampled into mesh edges. The new mesh is selected and ready for **Extrude Region** in Mesh Edit Mode. The original curve stays in the Outliner, hidden in the viewport and render. Use Undo to reverse the operation in one step.

The generated mesh uses the filled surface's center of mass as its origin. Larger faces contribute more to the center, and holes contribute no area. The mesh stays in place when its origin is set.

## Select and edit

Select an editable Bézier curve in Object Mode and press **6** or use **Edit Spline** in the **Spline** sidebar. **6** enters Vertex mode with **Q Select** active. With a single curve selected, **1**, **2**, and **3** can enter the corresponding level directly. In Curve Edit Mode, **Q** also enters Spline Select from a native tool. The level buttons and tool icons in **Edit Spline** provide the same actions.

Starting in **1.1.1**, the sidebar stays on the tab you choose. To switch to **Spline** when selecting a different editable Bezier curve, enable **Auto-switch to Spline Panel on Selection** under **Edit > Preferences > Add-ons > Spline**. The option only switches tabs while the sidebar is open. In **1.1.2**, selecting a non-spline restores the tab Spline replaced. Manually choosing another tab takes priority.

| Key | Level | Behavior |
| --- | --- | --- |
| **1** | Vertex | Select individual anchors and handles. |
| **2** | Segment | Select spans between anchors. Box selection includes any segment the box touches. |
| **3** | Spline | Select an individual open or closed spline. A single-spline object selects its spline automatically when all vertices are visible. A box must enclose the spline. |
| Sidebar **All** | All | Select all source splines in the active curve object, including hidden points. |

Use **Shift-click** to toggle selection or **Shift-drag** a selection box to add to the selection. Small squares mark anchors and diamonds mark handles. Drag a handle's diamond directly in any Spline edit tool. Right-click while idle to choose **Corner** (straight tangents), **Smooth** (automatic tangents), **Bézier** (linked manual tangents), or **Bézier Corner** (independent tangents).

![The Move gizmo on the selected bottom segment of a Bézier outline in the Edit Spline panel](images/edit-spline.png)

| Key | Tool | Behavior |
| --- | --- | --- |
| **Q** | Select | Pick components and hide transform gizmos. |
| **W** | Move | Drag a world axis, a plane square, or the view-plane center. |
| **E** | Rotate | Drag an axis ring or the view-facing ring. In Vertex mode choose **Tangents** or **Group** in the sidebar. |
| **R** | Scale | Drag an axis box or the uniform center. At Segment, Spline, and All levels, the offset XY box scales world X and Y together with Z fixed. |

Segment, Spline, and All transforms pivot around the average of the unique selected anchors. Vertex Move also uses the selected anchors' average. Vertex Rotate in **Tangents** mode and Vertex Scale work around each anchor. **Group** rotation rotates the selected anchors and their handles together.

Hold **Shift** while rotating to snap in 10° steps with additional 45° stops. Hold it while scaling for 1% steps. For a single vertex Move, Shift can align with a nearby vertex along the eligible world X or Y direction. For a direct handle drag, Shift can align to the spline's X/Y directions or the adjoining segment line. Expand **Info** in the sidebar for the relevant hints. To set an exact position, select geometry and click an axis under **World position**.

With Industry Compatible, you can hold a gizmo drag and use the wheel to zoom or **Alt+middle-mouse** to pan. In the Default keymap, **middle-mouse** orbit was checked during Move. The preview holds its current shape while you navigate. Release the drag to commit it. **Esc** or an unmodified right-click cancels the active gesture. **4**, **Enter**, and **Numpad Enter** return to Object Mode from Curve Edit Mode. **Esc** exits when a Spline editing tool is active and idle.

## Change spline topology

- Click **Add Vert**, then pick where to insert a vertex on the curve. **Remove Vert** and **Remove Segment** act on the matching selection level, as does **Delete**. **Break Verts** splits an interior vertex into separate endpoints.
- In Object Mode, select editable Bézier curve objects, make the destination active, then click **Attach Curves**. Their paths stay in place inside one curve object. In **3 Spline**, select paths and click **Detach** to move them into a separate object. Leave at least one path on the original.
- To join two open endpoints, select them in **1 Vertex** on the same curve object and click **Weld Verts**. The join is placed at their midpoint. You can also weld the open ends of a single path to close it.
- Click **Make Planar** to project the selected anchors and handles onto the recorded drawing plane or a plane facing the current view.

## Make a profile

Select a Bézier curve in Object Mode and enable **Make Profile** in the **Spline** sidebar. Start with **Rectangle** and set **Height**, **Width**, and **Roll**, or choose **Circle** and set **Radius**. **Curve Resolution** controls the number of samples on curved spans. The file remembers the last Rectangle height and width you enter for newly enabled profiles. On an older profile, **Update Profile Corners** applies the current corner handling.

In **1.1.0**, Circle also offers **Sides**, an integer from **3 to 1024**, default **32**, and **Roll**, default **0°**. Sides counts edges around the cross-section: use 3 for a triangular tube, 4 for a square cross-section, or 100/128 and higher for a rounder sweep. Radius measures from the center to each corner. Curve Resolution still controls sampling along the path and is independent of Sides. Roll rotates the cross-section around the path; it is easiest to see on a low-sided polygon. Type an angle such as `30°` into Roll. Rectangle and Circle keep independent roll values when switching shapes.

Profiles saved by earlier versions keep their existing graph and dimensions. Click **Update Profile** (the renamed Update Profile Corners action) to expose the new controls. The upgrade preserves Shape, Height, Width, Radius, and Rectangle Roll, starts Circle at 32 sides and 0° roll, and takes one Undo step. Sides and both roll settings are saved with each object's profile in the `.blend` file. The source stays a native editable Bézier curve.

The Spline drawing/editing panels use Blender's shaded box background for separation from the viewport. Their exact shade follows your Blender theme; the extension does not change the theme shared by other panels.

## Save and reopen

Save the `.blend` normally. Committed anchors, handles, and closure are native Blender curve data. Saving cancels a pending preview. On reopen, Spline session controls return to their defaults and an open viewport using a Spline tool switches to native Select Box. Select the curve and press **6** to resume.

## Known limits

- Custom editing supports one editable all-Bézier curve object at a time. Use Blender's native tools for other curve types or multi-object editing.
- If a world axis faces the viewport or an active plane is edge-on, orbit to make the control usable.
- If a spline is partially hidden, unhide its vertices before using **3 Spline**. For overlapping or ambiguous closed interiors, pick a visible boundary.
- Weld requires two open endpoints. Branching welds and profile intersections remain future work.
- Profile sweeps can overlap where the centerline doubles back or crosses itself.
- Compatibility outside Blender 5.2.4 LTS on Windows is unverified. [Test results](TEST_PLAN.md)
