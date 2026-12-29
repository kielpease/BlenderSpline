**A simple, classic way to draw and edit Bézier curves in Blender.**

Draw straight edges and smooth arcs directly in the 3D Viewport. Edit a single vertex, a segment, an individual spline, or the whole curve. Use your outlines to build live profiles or create mesh faces ready to extrude. Works with the Default and Industry Compatible keymaps.

## Three ways to start drawing

Start in **Object Mode** with any of these controls.

- **Add menu** — Choose **Add → Curve → Draw Spline**.
- **Spline sidebar** — Open the sidebar with **N** in the Default keymap or **Ctrl+]** in Industry Compatible, then click **Draw Spline** in the **Spline** tab.
- **Left toolbar** — Press **T**, then click and hold **Add Cube** and choose **Draw Spline** from the flyout. [See the toolbar screenshot](https://github.com/kielpease/BlenderSpline/blob/3be8ffb/docs/images/draw-spline-toolbar.png).

Click to place a corner or click-drag to pull Bézier handles. With at least two vertices, right-click or press **Enter** to finish an open path. With at least three, click the first point to close the outline.

## Edit a curve

Select a Bézier curve and click **Edit Spline** or press **6** over the viewport. Use **1 Vertex**, **2 Segment**, **3 Spline**, or **All** to pick what to edit. Drag handles directly or use **Q** to select, **W** to move, **E** to rotate, and **R** to scale. In Vertex mode, **Group** rotates selected vertices and their handles together. **Tangents** rotates the handles around their own vertices. Press **4** or **Enter** to return to Object Mode.

## What you can do

- **Draw on a plane.** In angled views, draw on the **View Plane**, **XY**, **XZ**, or **YZ**. Standard orthographic views pick their matching plane automatically.
- **Reshape and organize paths.** Insert, remove, or break vertices, remove segments, and weld open ends. Use **Attach Curves** to combine curve objects and **Detach** to move selected paths into their own object.
- **Measure as you work.** Show segment lengths in scene units with **Distances → All** or reveal one segment at a time with **On Hover**. Curved lengths are approximate. The **Direction wings** setting syncs across viewports in the file.
- **Make mesh faces.** Use **Make Planar** in Object Mode to flatten the whole curve, then **Add Face** to fill closed, coplanar paths. Nested outlines can leave holes, and a figure-eight can produce two faces at the crossing. The mesh origin is centered on the filled area and the editable source curve stays in the Outliner.
- **Build a live profile.** Sweep a rectangle or circle along the curve with **Make Profile**. Adjust dimensions, roll, and curve resolution. Circle profiles also have a side count.

[Full user guide](https://github.com/kielpease/BlenderSpline/blob/main/docs/USER_GUIDE.md) · [Feature demos](https://github.com/kielpease/BlenderSpline#feature-demos)

By **Pease Technology** · **GPL-3.0-or-later**. Version **1.2.4** was tested on Blender **5.2.5 LTS for Windows**. [Validation records](https://github.com/kielpease/BlenderSpline/blob/main/docs/TEST_PLAN.md#124-stable-promotion)
