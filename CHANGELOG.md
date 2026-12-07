# Changelog

## 1.1.3 - 2026-12-07

- Choose View Plane (default), XY, XZ, or YZ in perspective or angled orthographic views. Standard orthographic views select their plane automatically and show a hint to orbit for more choices.
- The Drawing Plane label fits above the dropdown in narrow sidebars.
- Updated the tagline to describe Bézier curve drawing and editing.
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
