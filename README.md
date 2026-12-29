# Spline for Blender

**A simple, classic way to draw and edit Bézier curves in Blender.**

Draw straight edges and smooth arcs directly in the 3D Viewport. Edit a single vertex, a segment, an individual spline, or the whole curve. Use your outlines to build live profiles or create mesh faces ready to extrude.

![Spline header showing Bézier control handles over a blue mesh face](docs/images/blender-extensions/spline-feature-v2.png)

**Version 1.2.4** · By **Pease Technology** · Tested on **Blender 5.2.5 LTS for Windows** with the Default and Industry Compatible keymaps. [Release notes](docs/releases/1.2.4.md) · [Validation scope](docs/TEST_PLAN.md#124-stable-promotion)

## Quick start

Install the published release from [Blender Extensions](https://extensions.blender.org/add-ons/spline-maker/). For development builds, follow the steps below. Maintainers: follow the [update and publishing process](docs/RELEASING.md) for every public release.

1. Build the ZIP from this checkout. In Blender, go to **Edit → Preferences → Get Extensions** and choose **Install from Disk** from the top-right menu. [Build instructions](docs/BUILD.md#build-and-validate)
2. In Object Mode, choose **Add → Curve → Draw Spline**, click **Draw Spline** in the **Spline** sidebar, or press **T** and click and hold **Add Cube** in the left toolbar to find **Draw Spline**. Click for corners or click-drag for linked handles. Right-click to finish an open spline. Click the first point to close it after placing at least three vertices.
3. Select a Bézier curve and press **6** to edit. Use **1–3** or the **All** sidebar button for the selection level and **Q/W/E/R** for Select, Move, Rotate, or Scale. Press **4** or **Enter** to return to Object Mode.

## Drawing and editing controls

Keep the mouse over the **3D Viewport** when using shortcuts. Start in **Object Mode → Add → Curve → Draw Spline**, or open the **Spline** sidebar tab and click **Draw Spline**. Click for a corner; click-drag for a Bézier vertex. Right-click or Enter finishes an open path; click the first vertex to close a path with at least three vertices. Esc cancels drawing. Shift constrains new segments to 45° steps; Backspace removes the last preview point.

Select a Bézier curve, then use the controls below. The sidebar buttons provide the same actions.

| Key / button | Action |
| --- | --- |
| **6 / Edit Spline** | Edit the active Bézier curve with Select active; isolates it when several objects are selected. |
| **1 Vertex** | Edit anchors and drag their handle diamonds. |
| **2 Segment** | Edit spans between anchors; a selection box includes any touched span. |
| **3 Spline** | Edit one open or closed path within the active curve. |
| Sidebar **All** | Select every path in the active curve object. |
| **Q / W / E / R** | Select / Move / Rotate / Scale. |
| **Shift-click** | Add or remove a component from the selection. |
| **Right-click** while idle | Choose Corner, Smooth, Bézier, or Bézier Corner. |
| **4 / Enter / Numpad Enter** | Return to Object Mode. |
| **Esc** | Cancel a live drag; when idle in a Spline editing tool, exit editing. |
| **Ctrl+Z** | Undo a completed edit. During drawing, remove the last preview point. |

With one supported curve selected in Object Mode, **1**, **2**, or **3** also enters that level directly. Open the sidebar with **N** (Default keymap) or **Ctrl+]** (Industry Compatible). Vertex Scale changes tangent lengths; Vertex Rotate offers Group or Tangents. Use Object Mode for object transforms. [Full user guide](docs/USER_GUIDE.md)

## Features

- Draw on the View Plane, XY, XZ, or YZ at the 3D cursor's depth, with first-point grid snapping, 45° direction constraints, and click-drag Bézier closure.
- Direct handle editing, a right-click vertex-type menu, and separate selection levels for vertices, segments, splines, and all geometry.
- Move, Rotate, and Scale gizmos with world-axis constraints, Shift snapping, and editable world coordinates in the sidebar.
- Insert, remove, break, and weld vertices, or attach, detach, and flatten splines.
- Sweep a live rectangle or circle along a spline. Adjust curve resolution, rectangle width/height/roll, or circle radius/sides/roll.
- Measure straight and curved spans in scene units with **Distances**. Show all measurements together or a single measurement **On Hover**.
- Use **Make Planar** and **Add Face** to turn closed outlines into editable meshes.
- **Direction wings** syncs across viewports. Opt in to **Auto-switch to Spline Panel on Selection** in the extension preferences if you want the sidebar to follow selection.
- Native Undo/Redo for completed gestures and native Bézier geometry that remains editable after saving and reopening the project.

![A Bézier outline with a live rectangular profile and editable dimensions in the Spline sidebar](docs/images/spline-profile.png)

## Feature demos

![Drawing and editing a Bézier outline in Blender](docs/images/spline-demo.gif)

<details>
<summary>Vertex editing</summary>

![Select two vertices with Shift-click and move them together with the centered gizmo](docs/images/vertex-editing.gif)

</details>

<details>
<summary>Segment editing</summary>

![Select a straight segment, move its endpoints together, and select a curved span](docs/images/segment-editing.gif)

</details>

<details>
<summary>Adding and removing vertices</summary>

![Use Add Vert to insert a vertex on a curved span, then use Remove Vert to remove it](docs/images/add-remove-vertices.gif)

</details>

<details>
<summary>Vertex types and Bézier handles</summary>

![Change an anchor from Corner to Smooth to Bézier Corner, then drag one independent handle](docs/images/vertex-types-and-handles.gif)

</details>

<details>
<summary>Attaching and detaching multiple splines</summary>

![Attach 12 curve objects, select four paths, and detach them together as a separate object](docs/images/attach-detach-splines.gif)

</details>

<details>
<summary>Live profile view</summary>

![Enable a live Rectangle profile, edit its width, and switch to a Circle profile](docs/images/profile-view.gif)

</details>

## Compatibility and scope

Spline edits one editable all-Bézier curve object at a time. That object can contain multiple splines. The gizmos edit the source geometry in Curve Edit Mode. Use Blender Object Mode to transform the object and its origin.

- [User guide](docs/USER_GUIDE.md) for controls, working examples, and known limits
- [Build and test instructions](docs/BUILD.md) for packaging and verification
- [Test results](docs/TEST_PLAN.md)
- [1.0 release preparation and roadmap](docs/ROADMAP.md#10-release-preparation)

## License

Copyright © 2026 Pease Technology. Spline’s source code is licensed under the GNU General Public License, version 3 or later. [Full license](LICENSE)
