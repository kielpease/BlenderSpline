A simple and classic way to draw and edit Blender bezier curves. Draw native Bézier curves with straight edges and smooth arcs, then edit vertices, segments, individual splines, or the whole curve in the 3D Viewport.

## New in Spline 1.2.4

- **Measure segments in scene units.** Turn on **Distances** under **Curve display**. Choose **All** to see every measurement or **On Hover** to see one at a time. Straight spans show the distance between vertices. Curved spans show approximate arc length.
- **Flatten a whole curve in Object Mode.** Select a Bézier object and choose **Make Planar** in the Spline sidebar. Use the recorded **Drawing Plane** when available, or use **View Plane** to flatten toward the current view.
- **Turn closed outlines into editable meshes.** Once the paths and their handles share one plane, choose **Add Face** in Object Mode. A figure-eight splits into two faces with a shared crossing vertex, and nested outlines can leave holes. The mesh origin is at the filled surface's center of mass. Use Blender's mesh tools to extrude it. The original curve stays available in the Outliner.
- **Sync direction wings.** Toggling **Direction wings (normals)** in a Spline sidebar updates the other 3D Viewports in the file. Save the .blend to keep the setting.

## Start drawing a spline

1. Switch to **Object Mode** in the **3D Viewport**.
2. Choose **Add → Curve → Draw Spline**, or open the **Spline** sidebar tab and click **Draw Spline**. You can also press **T** to show the left toolbar, click and hold **Add Cube**, and choose **Draw Spline** from the primitive-tool flyout. Open the sidebar with **N** in the Default keymap or **Ctrl+]** in Industry Compatible. [See the toolbar flyout screenshot](https://github.com/kielpease/BlenderSpline/blob/3be8ffb/docs/images/draw-spline-toolbar.png).
3. In perspective or an angled orthographic view, choose **View Plane** (default), **XY**, **XZ**, or **YZ** in the **Drawing Plane** dropdown. Find it in the Spline sidebar or the active Draw Spline tool settings. Standard orthographic views choose their matching plane automatically and show **Auto · Orbit to choose**.
4. Click to place a corner or click-drag to pull linked Bézier handles. The drawing plane passes through the 3D cursor and stays fixed once drawing starts.
5. Right-click or press **Enter** after at least two vertices to finish an open path. To close a path with at least three vertices, click its first vertex or click-drag there to adjust its closing handles.

Hold **Shift** for 45° direction steps, or to snap the first point to the drawing-plane grid. **Backspace** or **Ctrl+Z** removes the last preview point. **Esc** cancels the unfinished drawing. Orbit, pan, and zoom remain available.

## Select and edit

Select a Bézier curve in Object Mode and press **6**, or click **Edit Spline** in the sidebar. Keep the pointer over the 3D Viewport when using shortcuts. With several objects selected, **6 / Edit Active** edits the active Bézier curve by itself.

| Key / button | Action |
| --- | --- |
| **1 Vertex** | Select and edit anchors; drag handle diamonds directly. |
| **2 Segment** | Select the spans between anchors. A selection box includes any span it touches. |
| **3 Spline** | Select an individual open or closed path in the active curve object. |
| Sidebar **All** | Select all source paths in the active curve object. |
| **Q** | Select. |
| **W** | Move. |
| **E** | Rotate. In Vertex mode, Group rotates the selected vertices and their handles together. Tangents rotates the handles around their own vertices. |
| **R** | Scale. Vertex mode scales tangent handles around each anchor. |
| **Shift-click** | Add or remove components from the selection. |
| **Right-click** while idle | Choose Corner, Smooth, Bézier, or Bézier Corner. |
| **4 / Enter / Numpad Enter** | Return to Object Mode. |
| **Esc** | Cancel an active drag; exit Spline editing when idle. |
| **Ctrl+Z** | Undo a completed edit. |

With one editable Bézier curve selected in Object Mode, **1**, **2**, and **3** also enter their editing levels directly with Q Select active. Essential actions have sidebar buttons or context-menu entries. Use Blender Object Mode to transform the object and its origin.

## More tools

- Insert and remove vertices, remove segments, break vertices, weld open endpoints, and flatten selected geometry with **Make Planar**.
- In Object Mode, **Attach Curves** combines selected Bézier objects into the active object while keeping their paths separate. In **3 Spline**, **Detach** moves selected paths into a separate curve object.
- In Object Mode, enable **Make Profile** and choose a live **Rectangle** or **Circle** sweep. Rectangle provides Height, Width, and Roll; Circle provides **Radius**, **Sides** (3–1024, default 32), and its own **Roll** (default 0°). Use 3 or 4 sides for polygonal profiles or 100/128 and higher for a rounder sweep. Roll rotates the cross-section about the path. **Curve Resolution** controls smoothness along curved spans independently of Sides.
- On an older profile, click **Update Profile** to add the new controls while keeping the existing dimensions and Rectangle Roll. The source remains editable, and the update takes one Undo step.
- Save normally as a `.blend`. The source curves remain native editable Bézier geometry, including after disabling the extension.

Spline edits one all-Bézier curve object at a time. Tight or intersecting profile sweeps can overlap. See the [full user guide and current development notes](https://github.com/kielpease/BlenderSpline/blob/main/docs/USER_GUIDE.md) and [feature demos](https://github.com/kielpease/BlenderSpline#feature-demos).

By **Pease Technology**. Licensed under **GPL-3.0-or-later**. Spline **1.2.4** was verified on Blender **5.2.5 LTS for Windows** with the Default and Industry Compatible keymaps. The [validation records](https://github.com/kielpease/BlenderSpline/blob/main/docs/TEST_PLAN.md#124-stable-promotion) describe the tested workflows.
