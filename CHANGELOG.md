# Changelog

## 1.2.5 - 2026-12-31

- Set a custom viewport color and line weight for each Bézier curve object. **Use Spline Color** toggles its custom color, and **Spline Weight** defaults to 1 px.
- Added the **Add Mesh** discovery tag for finding Spline's **Add Face** workflow. [Release notes](docs/releases/1.2.5.md).

## 1.2.4 - 2026-12-13

- **Direction wings** in the Spline sidebar now applies to every 3D Viewport in the file and is retained when saving the .blend.
- The stable ZIP includes **Distances**, **Make Planar** in Object Mode, and **Add Face** from the 1.2 test builds below. [Release notes](docs/releases/1.2.4.md).
- Updated the Blender Extensions overview and featured image. The overview shows three ways to launch Draw Spline, and the new header leads the gallery.

## 1.2.3 test build

- **Add Face** places the generated mesh origin at the filled surface's center of mass.

## 1.2.2 test build

- Added **On Hover** to **Distances**. It shows one measurement for the segment nearest the pointer.

## 1.2.1 test build

- Added **Make Planar** to the Object Mode sidebar beside **Add Face**. It flattens all paths of the active Bézier object.

## 1.2.0 test build

- Added optional **Distances** labels for straight and curved Bézier segments in scene units.
- Added **Add Face** for closed coplanar Bézier splines. Intersections become mesh vertices, nested outlines can leave holes, and the source curve stays available in the Outliner.

## 1.1.3 - 2026-12-07

- Choose View Plane (default), XY, XZ, or YZ in perspective or angled orthographic views. Standard orthographic views select their plane automatically and show a hint to orbit for more choices.
- The Drawing Plane label fits above the dropdown in narrow sidebars.
- Updated the tagline to describe Bézier curve drawing and editing.
- Published the mirrored Bézier icon and new feature image on Blender Extensions. The feature image leads the gallery, followed by the demo video.
- [Release notes](docs/releases/1.1.3.md).

## 1.1.2 - 2026-12-06

- Preserve the active sidebar tab by default. Add an opt-in switch to Spline, with restoration of the previous tab on non-spline selection.
- [Release notes and Draw Spline menu screenshot](docs/releases/1.1.2.md).

## 1.1.0 — 2026-11-27

- Add Circle profile Sides (3–1024, default 32) and independent Roll (default 0°).
- Add a one-step upgrade for older profiles while preserving their existing dimensions and Rectangle Roll.
- Add shaded boxes to the drawing and editing sidebar panels; the shade follows Blender's theme.
- Expand drawing and editing instructions on GitHub and the Blender Extensions listing. Add supported Add Curve, Modeling, and 3D View manifest tags.
- Owner accepted 1.1.0 on 2026-11-27 after testing. Background checks and selected viewport checks passed on Blender 5.2.5 LTS for Windows; see `docs/TEST_PLAN.md` for remaining unverified cases.

- Add a release preparation command and automatic upload of tested stable GitHub release assets to the existing Blender Extensions Spline listing.
- Document versioning, owner acceptance, account setup, upload recovery, and verification of updates through Blender.

## 1.0.0 — 2026-11-22

- Publish Spline by Pease Technology under GPL-3.0-or-later, with native Bézier drawing and editing, topology tools, and live Rectangle/Circle profiles.
- Recorded validation targets Blender 5.2.4 LTS for Windows with Default and Industry Compatible keymaps; see `docs/TEST_PLAN.md` for scope and limitations.
