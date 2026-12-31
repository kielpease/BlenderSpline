# Acceptance and validation plan

Record Blender version, extension version/commit, input/keymap setup, exact actions, expected behavior, actual behavior, and screenshots/video when useful.

## Foundation gate

For SM-001, run the background installation and registration smoke test and complete the viewport check in [Build and test](BUILD.md). Record the background and visual results separately.

SM-001 passed on Blender 5.2.4 LTS for Windows with Spline Maker 0.1.0.

- Background: The ZIP installed in an isolated profile. Enable, disable, and re-enable passed, including registration cleanup and a single Add → Curve menu callback after re-enable.
- Viewport: The owner confirmed the menu entry and sidebar panel, the status message without object creation, and that both entries disappeared on disable and returned once on re-enable.

## Interaction feasibility

SM-002 viewport results for Spline Maker 0.2.3 on Blender 5.2.4 LTS for Windows:

- The owner confirmed Q Select, W Move, E Rotate, and R Scale work in the vertex editing workflow and that Ctrl+Z reverses each edit. The 0.2.3 viewport retest resolved the earlier missing and mismatched gizmos.
- The owner observed that 1 entered vertex Edit Mode and 4 selected the whole curve, while 2 and 3 did not provide curve selection. SM-002 registers Q/W/E/R only. The number-key behavior in the test setup has not been attributed to a specific keymap.
- Background results are recorded in the [architecture decision](ARCHITECTURE.md#sm-002-interaction-approach). The viewport report covers the tool and Undo sequence. Independent handle picking and switching back to Blender's own shortcut and gizmo controls were not separately reported.

## Drawing plane and undo feasibility

SM-003's Blender 5.2.4 LTS Windows background check passed orthographic and perspective ray math, near-parallel and behind-eye rejection, point removal and cancellation, native Bézier output, and toolbar Add flyout membership.

The owner confirmed straight corners, the light-blue preview, pan during drawing, and right-click to finish in 0.3.0. The owner verified that Industry Compatible zoom stays active during drawing in 0.3.1. In 0.3.2, the background test finishes a new curve and then checks Move gizmo eligibility, Rotate, and Scale in Edit Mode. The owner reported that 0.3.2 worked in the viewport after this retest. Individual results for the other [SM-003 viewport checks](BUILD.md#sm-003-viewport-check) were not separately reported.

The owner confirmed the crosshair worked in 0.3.3.

## SM-004 fixed drawing plane

The 0.4.0 background test on Blender 5.2.4 LTS for Windows uses Blender's viewport projection helpers with top, front, side, and angled view matrices. It verifies orthographic and perspective placement through an offset 3D cursor and checks that the same world point maps to the same plane coordinate after orbiting. The owner confirmed drawing across different views, first-click placement from the left toolbar in 0.4.1, and the two-right-click Finish and Exit sequence in 0.4.2.

## SM-005 corner placement and preview

The 0.5.0 background checks cover Finish and Cancel hit regions, consecutive duplicate rejection, the two-point minimum, one open Bézier result on Finish, and cancellation leaving the scene and selection unchanged. The owner confirmed the [viewport check](BUILD.md#sm-005-viewport-check), including the corner preview, open spline finish, and cancellation.

## SM-006 click-drag Bézier creation

The 0.6.0 background checks on Blender 5.2.4 LTS for Windows verify the drag threshold, preview curvature, a mixed native Bézier spline, equal and opposite Aligned handles, and Rotate on a selected Aligned anchor. The owner confirmed the [viewport check](BUILD.md#sm-006-viewport-check) for click-drag Bézier creation.

## SM-007 Shift direction constraints

The 0.7.0 background checks on Blender 5.2.4 LTS for Windows cover all eight directions near snap boundaries, preservation of distance, first-point placement, consistent results across viewport orientations and after orbiting, and unchanged handle drag offsets. The owner confirmed Shift snapping in the viewport.

The 0.7.1 background checks confirm the new origin matches the average of the anchors and preserves world-space anchor and handle coordinates. The owner confirmed the centered whole-spline Move gizmo in the viewport.

## SM-008 closing and drawing undo

The 0.8.0 background checks on Blender 5.2.4 LTS for Windows exercise the modal event logic for the close tolerance, three-anchor minimum, Backspace and Ctrl+Z point removal, and cancellation of a close click released outside the target. They verify that the finished cyclic spline has no duplicate endpoint and preserves its Aligned and Vector closing handles. The owner confirmed that the [SM-008 viewport behavior](BUILD.md#sm-008-viewport-check) worked as intended.

## Drawing gate

1. Start from Top Orthographic with cursor at a known location. Draw four corners and close. Confirm flat XY geometry and no duplicate endpoint.
2. Repeat in Front, Right, angled orthographic, and perspective views. Confirm plane through cursor facing starting view.
3. Orbit mid-draw. Confirm plane stays fixed; navigation works. Check nearly edge-on placement gives safe feedback.
4. Mix click corners with click-drag Bézier vertices. Check tiny cursor movement remains a corner; tangent direction and length follow a deliberate drag.
5. Hold/release Shift while placing points. Check 0/45/90/135-degree directions in plane coordinates and no jump to world axes.
6. Finish an open path, close a path, cancel a session, remove last point, undo/redo. Check no leftovers or changes to unrelated objects.

## Editing gate

The 0.9.0 SM-009 background checks on Blender 5.2.4 LTS for Windows validate click and Shift-click selection, empty-space deselection, anchor-only box selection, hidden components, and the tool guard. The tests use an object with translation, rotation, and nonuniform scale at two projection scales. The owner confirmed selection toggling and Undo, then verified the square and diamond in 0.9.1 after clicking the sidebar Q Select button. An isolated Industry Compatible viewport test verified rendered pixels for both hover markers and the selected-handle marker after pressing Q from Spline Maker Move. Pressing Q from Blender's Move tool activates Blender's Select Box. Box-drag behavior was covered by background checks and was not separately reported in the owner's viewport.

1. Pick anchors/handles at several zoom levels; Shift-select and box-select vertices; click empty space.
2. Use right-click types on individual and multiple vertices. Check independent tangents remain part of the same spline.
3. Select adjacent segments. Check common endpoints are neither duplicated nor transformed twice.
4. Try Region mode on open and simple closed curves. Check unsupported loops/overlaps produce explicit feedback.

## SM-010 vertex types

Version 0.10.0 passes package validation and the background smoke test on Blender 5.2.4 LTS for Windows. Checks cover tool-context guards, disabled actions without selection, multiple vertices including a selected handle owner, all four handle-type mappings, anchor and topology invariance, manual handle length preservation, independent tangent edits, hidden vertex protection, component selection preservation, and registration cleanup. SM-009 was accepted by the owner on 2026-11-20.

The owner confirmed all four vertex types and Ctrl+Z in 0.10.0, accepting SM-010. They reported oversized Move arrows and missing usable Rotate/Scale controls.

Version 0.10.1 adds a view-facing rotation ring and a square-ended uniform tangent-scale arrow, removes zoom-dependent display scaling, and accepts selected handles of all four types. Background checks cover single-handle eligibility, linked and independent rotation, scale, repeated updates from a fixed snapshot, nonuniform object transforms, anchor/neighbor invariance, and restoration of coordinates/types. Physical drag, screen size, and drag Undo/redo remain unverified: Computer Use was stopped with Escape during viewport investigation before the revised build was tested.

## 0.10.2 switching and redraw regression

The owner reported keyboard/sidebar differences and gizmos refreshing only after viewport navigation in 0.10.1, preferring Blender's standard axis appearance. They confirmed individual Bézier-handle Move worked. The 0.10.2 background suite on Blender 5.2.4 LTS for Windows passes all 16 tool transitions through the shortcut and sidebar operator paths, preserves component selection and geometry, checks merged Q/W/E/R priority in both Curve and 3D View maps with the installed Industry Compatible preset, and verifies cleanup. Existing tangent/vertex/drawing checks also pass.

Tool-owned rendering, live switching without navigation, axis dragging, Cancel and Undo/redo still require the [0.10.2 UI procedure](BUILD.md#0102-tool-switching-regression-check). A separate Blender session was prepared for physical testing, but Computer Use was stopped with Escape before the revised controls could be exercised. Background tests do not establish visual or responsiveness acceptance.

## 0.10.3 selection and direct manipulation

ZIP validation and the full background suite pass on Blender 5.2.4 LTS for Windows. Real curve data and synthetic modal events cover anchor box selection without changing Q/W/E/R, handle-drag versus box branching, stationary handle owners, cancel restoration of geometry/types/selection, independent/linked/Auto/Vector handle behavior, repeated noncompounding updates, and Move constraints/rollback on rotated/nonuniformly scaled objects. Both default and Industry Compatible keymap tests continue to pass. Gizmos now require selected anchors; handle-only selections use direct manipulation.

The owner accepted the 0.10.3 interaction follow-up on 2026-11-20, reporting that everything worked wonderfully. This is overall acceptance of the [viewport workflow](BUILD.md#0103-selection-and-direct-handle-test); no separate per-case results were supplied. The background checks remain distinct from the owner's hands-on acceptance. The earlier pending 0.10.1/0.10.2 interaction reports are superseded by this acceptance.

## SM-011 segment selection (0.11.0)

Package validation and the complete background suite pass on Blender 5.2.4 LTS for Windows. New checks cover curved midpoint picking at three projection scales on transformed geometry; separate spline identities; Shift toggle and deselection; box enclosure; separated segments without an inferred middle segment; cyclic closing edges; hidden endpoints; unique shared endpoints under translation; preserved identity across Q/W/E/R and direct handle data edits; and disabled segment Rotate/Scale. Native Edit Mode Undo and Redo restore the exact logical selected segment after explicit undo boundaries. Registration/cleanup checks include the transient level property and scoped 1/2 bindings.

The owner accepted SM-011 after verifying segment highlighting, selection, gizmo Move, and switching back to Vertex for further editing. This is acceptance of those reported behaviors, not a separately itemized result for every case in the [viewport procedure](BUILD.md#sm-011-segment-selection-test).

The owner accepted the centered Move gizmo in 0.11.1. Vertex-mode positioning and segment Rotate/Scale scope are unchanged.

## SM-012 whole curve and closed regions (0.12.0)

The package and full background suite pass on Blender 5.2.4 LTS for Windows. New checks cover valid separate planar loops with an open spline, curved loop sampling/interior classification, native Region and Whole geometry selection Undo/Redo, Shift-toggle and box enclosure via synthetic projection, boundary endpoint union/center, object activation distinct from geometry selection, geometry-preserving whole selection, and disabled deferred transforms. Tests verify ray-plane picking through tilted/nonuniform object transforms, cache invalidation after handle edits, and rejection of open, collinear, self-intersecting, nonplanar, overlapping, nested and touching boundaries. Regions on different planes that overlap in projection report ambiguity without changing selection.

Physical picking/hover, drawing default level, disabled-button layout, actual gizmo dispatch, Region Move and UI operator Undo grouping still need the [SM-012 viewport procedure](BUILD.md#sm-012-whole-curve-and-region-test). Background data and projection tests are not UI verification.

## 0.12.1 keyboard entry and curve display

The owner reported that native 1/4 worked but 2/3 required clicking sidebar Q Select. New background checks on Blender 5.2.4 LTS cover direct Segment entry from native Select Box and Region entry from native Move, the resulting active Spline Maker tool/level, entry rejection in Object Mode, merged 2/3 keymap priority with Industry Compatible, and cleanup of the display properties/handler. The complete suite, native Region/Whole Undo/Redo, package validation, and diff checks pass.

The [0.12.1 viewport check](BUILD.md#0121-keyboard-and-visibility-check) remains pending. Background tests do not establish physical key delivery, color/contrast, overlay ordering, or the checkbox's visual effect on normals.

## 0.12.2 explicit editing exit

The owner reported being stuck in component editing after choosing Whole curve and Q Select. Version 0.12.2 exposes Finish Editing → Object Mode and adds a guarded Esc binding in Curve and 3D View keymaps. The full suite and ZIP validation pass on Blender 5.2.4 LTS for Windows. New background checks exercise button and shortcut operator paths across all four tools and four selection levels, verify unchanged native curve geometry/object lists, keep the same selected active object, reset both Object/Edit tools to Select Box, reset the transient level, and reject the shortcut in native Edit tools and Object Mode. Lifecycle checks verify removal of the Esc bindings.

The [0.12.2 viewport check](BUILD.md#0122-finish-editing-test) remains pending, especially physical event priority: Esc during a modal drag must cancel only the drag, and the next Esc must leave Edit Mode. Operator/background checks do not establish that UI dispatch sequence.


## 0.12.3 finish, Object Mode visibility, and mode keys

Validation and the complete suite pass on Blender 5.2.4 LTS for Windows. Drawing checks activate the actual Draw workspace tool before open Finish and closing-click modal logic, then verify Select Box is active. Display eligibility checks cover unselected/selected/hidden curve objects and inclusion of edit-hidden points in Object Mode source sampling. Keymap checks verify 4/Esc exit, removal of 4/Whole, and no extension 5/6 bindings. Existing selection, geometry, native Undo/Redo and edit-exit checks continue to pass.

The owner reports selection working. Actual finish/edit/reselect click dispatch, rendered Object Mode colors/depth behavior, and physical key priority in the owner's keymap remain pending under the 0.12.3 procedure in BUILD.md. Background checks are not UI verification.

The owner subsequently accepted 0.12.3 and explicitly confirmed spline color and 4 returning to Object Mode with the menu disappearing. Selection had already been reported working. This is overall acceptance, not a separately itemized execution of every test above.

## 0.12.4 Edit Spline entry

ZIP validation and the complete background suite pass on Blender 5.2.4 LTS for Windows. Background checks cover entering Q Select / Vertex Edit Mode, returning with the shared 4 exit operator, repeating entry without geometry/object changes, entry from a native Edit tool and Whole level, and rejection for no selection, meshes in Object/Edit Mode, mixed curve types, and multiple selected objects. Lifecycle checks cover 6 bindings in Object Mode, Curve, and 3D View, plus merged shortcut priority with the installed Industry Compatible preset. Physical 6 delivery and the Object Mode Edit Spline button still require the procedure in BUILD.md.

The owner subsequently confirms pressing 6 works well. The sidebar button and unsupported-context cases were not separately reported.

## 0.12.5 Spline level

ZIP validation and the complete background suite pass on Blender 5.2.4 LTS for Windows. New checks cover sole-spline auto-selection for open, closed, nonplanar, self-intersecting, and one-anchor paths; repeating 3; native selection Undo/Redo; retention on returning to Vertex; geometry invariance; and rejection of partially hidden paths. Multi-spline checks cover independent open-path picking, centered Move eligibility, Shift toggles, whole-path box enclosure, nonplanar boundary picking, and no arbitrary automatic selection when multiple paths exist. Closed-loop validation and ambiguity tests remain in place for interior picking. Physical 3 entry, highlights, picking, boxes and Move require the 0.12.5 procedure in BUILD.md.

The owner subsequently reported that 0.12.5 works well and requested the next task. This accepts the Spline selection refinement overall; individual cases above were not separately reported.

## SM-013 tool/level integration (0.13.0)

ZIP validation and the complete background suite pass on Blender 5.2.4 LTS for Windows. New checks use real native curve data under translation, rotation and nonuniform scale. They cover direct entry into each level from a native Edit tool; availability of all level buttons in the panel's draw path; all 16 Q/W/E/R transitions per level through keyboard/button operators; unchanged selection flags, level, geometry and handle types; Q disabling transform operators; native-tool shortcut guards; and Object Mode/mesh exclusion. Synthetic gizmo controls verify the actual draw-preparation method's visibility state and world-space origin, including all controls hidden for Q. Merged Industry Compatible checks now include 1 entry. Physical key delivery, panel layout, redraw timing and rendered gizmos require the SM-013 procedure in BUILD.md.

The owner subsequently called 0.13.0 a success, explicitly confirming Move works well in 1 Vertex, 2 Segment and 3 Spline. SM-013 is accepted on that overall report; no separate per-case results were supplied. Whole curve Move and non-vertex Rotate/Scale are still pending implementation in SM-014/015.

## SM-014 Whole curve Move (0.14.0)

The owner already accepts Move in Vertex/Segment/Spline. The audit found the separate Whole curve action disabled; this build adds it to the shared geometry-translation implementation. ZIP validation and the complete background suite pass on Blender 5.2.4 LTS for Windows.

New native-data/synthetic-event checks exercise multiple open splines and every handle type, including an edit-hidden point. Under parent and object rotation/nonuniform scale, XYZ/XY/XZ/YZ/view-plane drags translate every anchor and handle by the same world delta while keeping the object/parent/child matrices unchanged. Repeated preview, handle types, selection flags, no-op release, Esc/right-click/Ctrl+Z/window-deactivation cancellation, tool-change/unregister rollback, cleared-selection guards and native Curve Edit Undo/Redo pass. Gizmo-state integration now expects Whole Move to be visible in W and hidden in Q. The added Whole interaction and physical undo grouping still need the 0.14.0 viewport procedure in BUILD.md.

An installed-version diagnostic verified why source geometry is moved: changing object location in Curve Edit Mode was not undone by native Curve Edit undo pushes. Object Mode remains the native object-transform workflow.

The owner subsequently confirms Move in 0.14.0 works as intended. SM-014 is accepted on that overall report; individual constraint/undo cases were not separately reported.

## 0.14.1 Segment crossing-box selection

ZIP validation and the complete background suite pass on Blender 5.2.4 LTS for Windows. Focused checks cover horizontal/vertical crossings with both endpoints outside, exact edge/corner touches, degenerate sampled edges, and a bounding-box overlap that does not intersect the rectangle. Native curve checks use a small box around a curved segment's middle at three zoom levels under a rotated/nonuniform transform, both box directions, Shift-add, empty-space replace/add, hidden endpoints, empty projected spans and sparse samples crossing a box. Existing native selection Undo/Redo and the full interaction suite pass. Physical drag selection and the changed panel hint need the 0.14.1 procedure in BUILD.md.

The owner subsequently confirms the 0.14.1 correction works great. Segment crossing-box selection is accepted on that overall report; individual cases were not separately reported.

## SM-015 selection-center Rotate/Scale (0.15.0)

New checks use a parented curve under rotation and nonuniform scale, with multiple open splines. For Segment/Spline/Whole they verify unique selected endpoints and the average-anchor pivot, world XYZ rotations and scales, uniform scaling, transformed anchors and Free handles, unchanged unselected geometry/object matrices, stable flags/types, and no compounded preview. Whole includes edit-hidden points. Synthetic modal tests exercise all axis/view rings and axis/center scale controls, no press jump, preview-owned gizmo hiding, Esc/right-click/Ctrl+Z/window-deactivation rollback, returning to identity, no-op release, tool-change/unregister rollback, empty selections and unavailable orthographic axes.

Native Curve Edit Undo/Redo restores geometry and flags for committed synthetic drags and discrete step actions at each composite level. A separate native-data check preserves Vector/Auto/Aligned/Free types through whole-geometry uniform scaling and Undo. ZIP validation, the focused SM-015 checks and the complete background suite pass on Blender 5.2.4 LTS for Windows, including existing vertex tangent and all Move/selection/lifecycle regressions. Physical controls and operator undo grouping need the 0.15.0 procedure in BUILD.md.

The owner subsequently confirms Move/Rotate/Scale work great for 1/2/3/4. SM-015 is accepted on this overall report; individual control cases were not separately reported. Select re-entry is the separate 0.15.1 correction.

## 0.15.1 Q Select entry regression

ZIP validation, focused entry checks and the complete background suite pass on Blender 5.2.4 LTS for Windows. Tests resolve operators from actual merged keymap items with their polls/properties in default and Industry Compatible configurations. Repeated Object Mode 1/6 entry after native/custom exits must activate Select and Vertex immediately. Native mode entry followed by 1/6 must also activate Select. Q from native Select Box/Move or custom W/E/R activates Select, preserves geometry and composite level/selection, and sets the panel draw path's Q button to pressed. No-selection and mesh Object/Edit contexts reject owned entry actions. Lifecycle tests check every new binding is removed on disable/re-enable. Physical key dispatch and the actual pressed button still need the 0.15.1 viewport procedure.

The owner subsequently confirms the previously mentioned entry fixes work well, accepting 0.15.1 overall.

## 0.15.2 XY scale square

ZIP validation, focused control/transform checks and the complete background suite pass on Blender 5.2.4 LTS for Windows. Synthetic gizmos exercise the actual setup method and confirm SCALE/XY operator routing, positive diagonal offset, and visibility only in Segment/Spline/Whole Scale. Native-data/synthetic-event tests extend all composite transform levels with XY scaling on parented/nonuniformly scaled objects, including nonzero Z geometry. They verify the no-jump offset press, equal world X/Y factors, unchanged world Z, repeated preview, cancel and native Curve Edit Undo/Redo. An edge-on XY view rejects the drag. Physical square size, offset, hit testing and feel require the 0.15.2 viewport procedure.

The owner subsequently confirms 0.15.2 works great, accepting the XY scale control overall and requesting a committed home-session handoff. Individual edge cases were not separately reported.

## SM-016 interaction integration

The 0.16.0 ZIP validation and full background suite passed on Blender 5.2.4 LTS for Windows. Regression tests cover preview preservation and resumed drags after a projection change, world-axis constraints, the view rotation ring, cancellation, and selection on native curve data. The transform suite exercises parented and nonuniformly scaled curves across the selection levels.

An isolated Blender viewport test used Industry Compatible input events to check zoom and pan during active gizmo and handle drags, Alt+right-mouse zoom during Scale, and wheel zoom during a marquee. One native Undo and Redo restored Whole Move immediately after entering through 6 and selecting 4 All, Spline Rotate, Segment Scale, and a Vertex handle drag. Esc and plain right-click canceled active gestures. Idle right-click opened the vertex menu, Q re-entered from native Select Box with the existing selection, and idle Esc finished editing. The default keymap passed a middle-mouse orbit during active Move.

The owner [viewport check](BUILD.md#0160-interaction-integration-viewport-check) covers testing with their own curves and input devices. The viewport checks used representative controls at each level. Remaining axis and plane combinations were exercised in the background suite. Lifecycle and save/reopen belong to SM-017.

## SM-017 lifecycle and save/reopen

The 0.17.0 ZIP validation and background suite passed on Blender 5.2.4 LTS for Windows. The round trip saves open and closed Bézier curves across two scenes, including a completed Edit Mode move. It verifies anchors, handles, handle types, closure, object transforms, scene membership, and reset of Splines session controls. It also checks independent editing of two curves and guards for Blender's native multi-object Edit Mode.

The isolated Industry Compatible viewport check installed the ZIP and used Blender mouse and keyboard events to start real drawing and Move gestures. It verified preview cleanup on tool and scene changes, saving during Move, opening during a drawing, Undo during Move, and disable/re-enable. Undo and Redo restored a committed drawing, and Undo restored a deleted curve and preserved neighboring geometry. Disable returned the viewport to Select Box and removed the owned draw, cursor, and lifecycle callbacks. Re-enable restored one copy of each lifecycle callback and Q Select worked again.

The automated viewport check is `tests/blender/lifecycle_viewport.py`. Run it with `--factory-startup --enable-event-simulate --python tests/blender/lifecycle_viewport.py -- dist/spline_maker-0.17.0.zip` and a fresh `BLENDER_USER_RESOURCES` directory. It writes `lifecycle-viewport.txt` in that directory. [Hands-on check](BUILD.md#0170-lifecycle-viewport-check)

## SM-018 package and user guide

Version 0.18.0 packages the accepted 0.17.0 lifecycle changes. Blender 5.2.4 LTS for Windows validated the manifest and ZIP and installed the archive into two fresh profiles. The full background suite passed native drawing and editing checks, Default and Industry Compatible keymap checks, save/reopen, and registration cleanup. The isolated Industry Compatible viewport run passed drawing, Move, scene and tool changes, Undo/Redo, save/reopen, and disable/re-enable.

The versioned package is `dist/spline_maker-0.18.0.zip`. This build used a local-testing license placeholder. [User guide](USER_GUIDE.md) · [Build commands](BUILD.md#build-and-validate)

Version 0.18.1 sets the maintainer to Pease Technology, LLC. The local stable ZIP is a verified copy of `dist/spline_maker-0.18.1.zip`.

## M6 menu polish and Add Vert

The 0.19.0 background tests check projected picking at an off-center parameter, shape preservation along the split segment and neighboring spans, and one-step Undo/Redo on open and closed curves. Cases include a closing seam, both sides of a two-vertex loop, hidden neighboring geometry, and automatic and vector tangents. Coordinate tests use a controlled clipboard value to check the copied axis, a numeric paste, and invalid inputs.

The isolated Industry Compatible viewport check on Blender 5.2.4 LTS verified the centered icons, Group default, and the two right-click entries on a coordinate button. It also clicked Add Vert in the sidebar, inserted at the seam of a closed spline, and verified Undo/Redo. [Hands-on checklist](BUILD.md#0190-menu-polish-and-add-vert)

## M6 Remove and Break

The 0.20.0 background suite on Blender 5.2.4 LTS checks vertex removal on open and closed paths, nonadjacent segment removal, removal across a closing seam, breaking at multiple vertices, and two-vertex loops. It compares surviving spans and point attributes, checks unaffected splines and hidden points, and verifies one-step Undo/Redo and finishing Edit Mode.

The isolated Industry Compatible viewport check selected a vertex and clicked Break Verts in the sidebar. It also picked a segment and a vertex and tested the Delete shortcut in their respective levels. Undo restored the original path in Edit Mode. [Hands-on checklist](BUILD.md#0200-remove-and-break)

## M6 handle visibility, collapse, and restore

Version 0.20.1 passed ZIP validation and the full background suite on Blender 5.2.4 LTS. The tests cover hidden Vector and disconnected handles, the six-pixel collapse radius, cancellation, keeping the opposite tangent fixed, and restoring the connected side.

The isolated Industry Compatible viewport test dragged a linked handle into the collapse radius and confirmed the preview and committed geometry. It verified Undo/Redo, clicked **Restore Right Handle** in the right-click menu, and confirmed the hidden sides after segment removal. The collapsed handle survived saving and reopening. Blender's usual handle display returned after tool exit, reopen, and extension disable. [Hands-on checklist](BUILD.md#0201-handle-visibility-collapse-and-restore)

## M6 Attach and Weld

The 0.21.0 background suite on Blender 5.2.4 LTS verifies Attach with rotated, parented, nonuniformly scaled curves, a 2D destination, and shared destination data. It checks world-space anchors and handles, path closure, the active object's transform, independent geometry on the neighboring linked object, and native Undo/Redo. Weld checks all four endpoint orientations, closing an open path, rewelding a broken loop, preserving the two connected tangent offsets, and Undo/Redo.

The isolated Industry Compatible viewport test clicked **Attach Curves** in Object Mode, verified both paths stayed in place, and used **4 All** after entering Edit Mode. It then selected two endpoints with Shift-click, clicked **Weld Verts**, and verified the midpoint and both connected handles. Each edit passed native Undo/Redo. [Hands-on checklist](BUILD.md#0210-attach-and-weld)

## M6 Make Planar and batch Attach

Version 0.22.0 passed ZIP validation and the full background suite on Blender 5.2.4 LTS for Windows. Attach preserved the world-space geometry of 512 open and closed paths from 256 curve objects, including curves with shared data and nonuniform transforms. One Undo restored every source object, and Redo restored the batch. The tests reject mixed selections and confirm an unsupported source leaves the whole batch intact.

Make Planar checks exact control-point projection within floating-point tolerance at all four selection levels, including hidden points selected by **4 All**. The checks cover the original drawing plane on a parented, nonuniformly scaled curve, the view plane at the selection center, native Undo/Redo, and the saved drawing plane after reopening a .blend. They also flatten all 512 attached paths in one operation and check the legacy 2D safeguard.

The isolated Industry Compatible viewport suite clicked **Attach Curves** with three selected objects, then used **4 All** and welded two endpoints. It also clicked **Make Planar**, confirmed the default Drawing Plane and verified Undo/Redo, then switched to View Plane and checked the projected anchors and handles. Esc in the dialog left the geometry intact. The 0.22.0 ZIP also passed the lifecycle, coordinate menu, Add Vert, topology, handle collapse and restore, drag-to-close drawing, and gizmo navigation viewport regressions. The owner accepted 0.22.0. [Hands-on checklist](BUILD.md#0220-make-planar-and-batch-attach)

## M6 Detach

Version 0.23.0 passed ZIP validation and the full background suite on Blender 5.2.4 LTS for Windows. The background checks detach one closed path and multiple open paths, verify unchanged anchors, handles and object transforms, and cover independent curve data, hidden paths, partial native selection flags, shared data, and one-step Undo/Redo.

An isolated Industry Compatible viewport test attached three paths, pressed **6** and **3**, selected one path by clicking it, and clicked **Detach** in the Splines sidebar. It verified that the path stayed in place in a separate object, then checked Ctrl+Z, Redo, and finishing Edit Mode. [Hands-on checklist](BUILD.md#0230-detach)

## M5 Make Profile

Version 0.24.0 passed ZIP validation and the full background suite on Blender 5.2.4 LTS for Windows. Evaluated mesh checks measured the unit rectangle, an Imperial 8 ft × 1 ft rectangle at nondefault scene scale, 90° roll, and the circle radius. They verified end caps and closed paths, live source edits, off/on toggling, attaching an unprofiled source to a profiled destination, and saved shape and dimensions after reopening a .blend.

The isolated Industry Compatible viewport test clicked **Make Profile**, typed **8 ft** and **90°**, switched from Rectangle to Circle, and typed a new radius. It verified live dimensions and Undo/Redo, toggled the profile off and on, and pressed **2** and **3** directly from Object Mode. The background suite also checks those bindings in the default Blender keymap. [Hands-on checklist](BUILD.md#0240-make-profile)

## M5 Curve Resolution and profile defaults

The 0.25.0 background suite on Blender 5.2.4 LTS for Windows measured the increase in evaluated mesh vertices and faces between Curve Resolution 4 and 32 and compared the Bézier geometry before and after. It checks independent Height and Width defaults, existing modifier values, and a .blend save/reopen followed by creating a profile in a different scene unit scale.

The isolated Industry Compatible viewport test typed **8 ft** and **6 in** into Rectangle Height and Width, verified Undo and Redo of a value and the remembered default, and measured the effect of changing Curve Resolution. It confirmed that cancelling a typed edit preserved the previous default and checked both inherited dimensions on a second curve. [Hands-on checklist](BUILD.md#0250-curve-resolution-and-profile-defaults)

## Edit Mode recovery

The 0.25.1 ZIP and full background suite passed on Blender 5.2.4 LTS for Windows. The multi-object fixture verified that the Splines panel explains why the tools are unavailable, routes **Return to Object Mode** to Blender's mode operator, and preserves both curves. An isolated Industry Compatible viewport check clicked the recovery button and pressed **6** on a single selected curve to restore the Splines controls. [Hands-on checklist](BUILD.md#0251-edit-mode-recovery)

The 0.25.2 test repeats the multi-object recovery using main **Enter**, verifies **Numpad Enter** from a native curve tool with the Splines tab visible, and exits with an active Splines tool and the sidebar hidden. The native Industry Compatible Rename prompt still opens from a native curve tool with the sidebar hidden. Both the background suite and the isolated viewport checks passed. [Hands-on checklist](BUILD.md#0252-enter-from-the-splines-panel)

## M5 Mitered profile corners

The 0.26.0 background suite on Blender 5.2.4 LTS for Windows measures both wall offsets and profile height at mirrored right angles, 60° and 105° turns, and closed paths in both winding directions. It checks the 2× extension limit on a 165° turn, finite output at duplicate points, retained straight-run tilt, and the source Bézier coordinates.

The isolated Industry Compatible viewport test opened a .blend created with 0.25.2, clicked **Update Profile Corners**, and compared the before-and-after wireframes. It verified matched widths at the two bottom corners, independent remembered dimensions on a new curve, and Undo/Redo of the update. [Hands-on checklist](BUILD.md#0260-mitered-profile-corners)

## Edit and Object Mode

The 0.26.0 viewport reproduction confirmed that **1/2/3/6** entered editing on a single upgraded profile, and that **6** was disabled with multiple objects selected. The 0.26.1 ZIP validation and full background suite passed on Blender 5.2.4 LTS for Windows.

Isolated viewport checks with Industry Compatible and Default verified **6** from multi-selection, **1/2/3** on one curve, the sidebar **All** button, repeated **4** in Object Mode, and **4** from native multi-object Curve Edit Mode with the sidebar closed. The Industry Compatible checks also clicked **Edit Active** and **4 Object Mode**, exercised **4** during Move, Rotate, Scale, and Add Vert previews, and reran the native editing lifecycle and save/reopen checks. [Hands-on checklist](BUILD.md#0261-edit-and-object-mode)

The 0.26.2 background suite and isolated viewport checks passed on Blender 5.2.4 LTS for Windows. Both keymaps passed all three exit keys from native multi-object editing and from a Splines tool with the sidebar hidden. The Industry Compatible check verified cancellation during Move and Rotate previews using the Enter keys. It also confirmed Make Planar with Enter and checked Blender's Rename prompt in Object Mode. [Hands-on checklist](BUILD.md#0262-enter-and-numpad-enter)

### 0.15.3 edit controls

ZIP validation and the full background suite passed on Blender 5.2.4 LTS for Windows. Regression checks verify the averaged Vertex Move pivot and a Group rotation that moves selected anchors and handles together on a parented, nonuniformly scaled curve. An isolated Industry Compatible Blender session verified keyboard entry with 6, 4 All in Edit Mode, and exit with Enter and Numpad Enter. Physical gizmo gestures and the panel layout remain in the [viewport check](BUILD.md#0153-edit-controls-viewport-check).

The owner confirmed Group rotation on vertices. The 0.15.4 background suite exercises Shift press and release during axis and plane Move and direct handle drags, the 10-pixel threshold, open and closed handle neighbors, and Esc rollback on real curve data. Physical snapping gestures remain in the [viewport check](BUILD.md#0154-edit-snapping-viewport-check).

### 0.15.5 compact controls and readouts

Blender 5.2.4 LTS for Windows passed ZIP validation and background checks for icon and tooltip definitions, the default-collapsed Info panel, signed angle snaps, integer scale percentages, Shift release, and Esc rollback. An isolated Industry Compatible viewport test rendered **Rotate 45°** and **Scale 141%** in the framebuffer. The [viewport check](BUILD.md#0155-compact-controls-and-transform-readouts) covers the sidebar layout and physical gizmo gestures.

The owner confirmed Shift snapping for Move and Rotate. The 0.15.6 background suite checks numeric world Y edits at all four levels on a parented, nonuniformly scaled curve and verifies horizontal, vertical, and adjoining-line handle snaps. An isolated Industry Compatible viewport test activated the outer rotation ring through Blender input events, verified that it stayed visible while the side readout rendered **Rotate 45°**, and opened and canceled the Y edit dialog.

The owner confirmed the other workflows in 0.15.6 and requested persistent Scale controls and first-point grid snapping. Version 0.15.7 passed ZIP validation and the full background suite on Blender 5.2.4 LTS for Windows. An isolated Industry Compatible viewport test kept Scale visible through a gizmo drag with the side readout and placed a Shift-clicked first point on the Top grid at the original drawing depth. The [hands-on check](BUILD.md#0157-scale-and-first-point-grid-snap) covers the rest of the controls.

Version 0.15.8 passed ZIP validation and the full background suite on Blender 5.2.4 LTS. The close tests cover plain click, drag closure, the pinned first anchor, the native aligned handle pair, the absence of a duplicate vertex, and Esc cancellation. An isolated Industry Compatible viewport test routed a close drag through Blender and verified the preview and resulting three-vertex loop. See the [hands-on check](BUILD.md#0158-bézier-handles-on-close).

## Transform gate

1. Q shows selection without gizmo. W/E/R activate gizmos without moving geometry until manipulated.
2. Move anchor: both handles follow. Move handle: correct linked/independent behavior.
3. Rotate/scale one vertex: handles change around fixed anchor. Repeat with multiple vertices and documented pivots.
4. Transform segment, region, and whole curve. Repeat after object rotation and nonuniform scale.
5. Cancel each transform and undo/redo. Switch tools/levels without losing intended selection.
6. Leave Spline Maker context. Confirm normal Blender shortcuts remain intact.

### 0.26.3 Sidebar follows selection

Isolated viewport checks passed on Blender 5.2.4 LTS for Windows with Industry Compatible and Default. They clicked between a Bézier curve and an existing cube, added a new cube through Blender’s command search, and checked sidebar switching through Undo and Redo. They also verified **6** and **Enter** on the curve, a manual tab choice, and selecting a curve while the sidebar was closed. The packaged background suite passed. [Hands-on checklist](BUILD.md#0263-sidebar-follows-selection)

### 0.26.4 Draw Spline menu icon

- Clean ZIP install, menu registration and the full background suite passed on Blender 5.2.4 LTS for Windows. The native Add → Curve menu showed the Bézier icon beside **Draw Spline** with both keymaps. Clicking the entry started drawing, placed corners and Bézier handles, closed a nine-vertex path, and supported Undo and Redo. The same path was used to verify Segment Move gizmo activation and preview a live Rectangle profile.
- The sidebar and lifecycle viewport regressions passed. A separate profile upgraded from 0.26.3 to 0.26.4 across a Blender restart and retained exactly one **Draw Spline** callback. [Hands-on checklist](BUILD.md#0264-draw-spline-menu-icon)

### 1.0.0 Spline package

- Blender 5.2.4 LTS for Windows validated the final ZIP. The package includes the same GPL text as the repository and identifies Spline and Pease Technology in the manifest.
- The background suite and viewport lifecycle checks passed. The Industry Compatible viewport recording drew and closed an outline from **Add → Curve → Draw Spline**, undid and restored it, moved a selected segment, and adjusted a Bézier handle. The renamed **Spline** tab passed the curve-to-mesh switching test with both the Default and Industry Compatible keymaps.
- A clean profile upgraded from 0.26.4 and reopened an existing Bézier curve with its live profile dimensions intact. The upgrade kept one **Draw Spline** menu entry.
- The six feature demos were recorded in Blender 5.2.4 LTS with the Industry Compatible keymap. The viewport checks verified grouped vertex and segment moves, vertex insertion and removal, independent handle editing, Attach of 12 objects and Detach of four paths, and changing a live profile’s width and shape. The rebuilt ZIP passed package validation and the background suite. [Feature demos](../README.md#feature-demos)

## Release gate

### 1.1.0 Circle controls, sidebar contrast, and usage information — 2026-11-27

- **Blender 5.2.5 LTS for Windows**, build `5f2fd03c4701`: source and ZIP extension validation passed; the full isolated background smoke suite passed. Profile checks cover 3, 4, 32, 100, 128, and 1024 sides, capped surface counts, radius preservation, 30° cross-section rotation, independent Rectangle/Circle Roll, unchanged native source geometry, off/on persistence, and legacy graph upgrades with Undo/Redo. The lifecycle round trip retains 128 sides and Circle Roll after save/reopen.
- Real isolated **Default-keymap** viewport checks entered **Sides = 3** and **Roll = 30°** through the sidebar and observed the profile update. Ctrl+Z restored Roll to 0°, and native **Edit → Redo** restored 30°. Object Mode and Edit Spline shaded boxes were visibly darker than the viewport with **Blender Dark**. Edit Spline entry and the Object Mode button worked. A keyboard Redo attempt did not restore the intended step; Redo was verified through the menu, so physical Ctrl+Shift+Z priority remains unverified.
- The Blender Extensions About text was saved through the signed-in editor and verified on the public page: drawing entry, finish/cancel behavior, component levels, Q/W/E/R, and editing exit are visible, including a rendered hotkey table. Source: `docs/EXTENSIONS_DESCRIPTION.md`. Existing media and published 1.0.0 were preserved. The new manifest declares **Add Curve**, **Modeling**, and **3D View**; these will reach the live listing with the candidate's version upload. Bézier is included in descriptive text because it is not a supported platform tag.
- Candidate: `dist/spline-1.1.0.zip`, SHA256 `78cc2d82c18f167693466689e0560522ff22d548411d4f2570967e51614bfa8f` (verify against the asset before release). Release asset/source checks and all 11 synthetic release-tool checks passed.
- **Owner accepted 1.1.0 on 2026-11-27**, reporting that it appears to work well and requesting GitHub/Blender Extensions publication with updated descriptions. This is overall acceptance, not a separate result for every checklist item. New controls have not been checked on Blender 5.2.4. Industry Compatible mouse entry, high-side-count UI input, alternate themes, physical Redo shortcut, and opening a real owner file with an old profile remain unverified. Distribution results are recorded below after publication.
- Owner check: install the candidate in a fresh profile; select a curve → **Make Profile → Circle**; try Sides 3/4/100/128 and Roll 0°/30°/90°; check Undo/Redo and save/reopen. Switch Rectangle/Circle to check independent rolls, use **Update Profile** on an older profile, and inspect sidebar contrast in Object and Edit Mode. Confirm acceptance before publishing.

#### 1.1.0 distribution

- [GitHub release v1.1.0](https://github.com/kielpease/BlenderSpline/releases/tag/v1.1.0) is published with `docs/releases/1.1.0.md` as its description and the owner-tested `spline-1.1.0.zip` attached. GitHub reports the same SHA256 recorded above. Tag `v1.1.0` points to release-preparation commit `cbae69d`.
- The same ZIP was copied to `stable/spline_maker-stable.zip`; it was not rebuilt. The [release-tool CI check](https://github.com/kielpease/BlenderSpline/actions/runs/46096801073) passed. The [publishing workflow](https://github.com/kielpease/BlenderSpline/actions/runs/46097060520) downloaded and verified the release asset successfully, then failed at upload because `BLENDER_EXTENSIONS_TOKEN` is not configured.
- The owner completed the upload-form approval and authorized final submission. The manual fallback is now **published and Approved** on [Blender Extensions](https://extensions.blender.org/add-ons/spline-maker/versions/#v110). The finalized release notes from `docs/releases/1.1.0.md` were saved and verified in public Version History. The main About text now matches `docs/EXTENSIONS_DESCRIPTION.md`, including Circle Sides/Roll and Update Profile instructions. The public listing shows **Add Curve**, **Modeling**, and **3D View**.
- Downloaded the public 1.1.0 ZIP to `dist/spline-1.1.0-from-platform.zip`; its SHA256 exactly matches the owner-tested asset above. The official repository API queried for `platform=windows-x64&blender_version=5.2.5` returns `spline_maker` version **1.1.0**, the same archive hash, and the new tags. Public distribution is verified; an end-to-end upgrade of an existing installation through Blender's Preferences UI remains untested. No normal Blender profile or open user project was modified for this verification.

Public distribution also follows [Publishing Spline updates](RELEASING.md). Record the exact ZIP SHA256, owner acceptance, GitHub release/tag, platform upload/publication status, and an existing-installation update check in Blender for each release.

### Release process tooling — 2026-11-27

- Windows PowerShell 5.1 ran `powershell -NoProfile -ExecutionPolicy Bypass -File tests/release_checks.ps1`: **11 checks passed** against synthetic ZIP fixtures. Coverage includes a valid package/hash, mismatched and prerelease tags, wrong identity/version/metadata, missing license, duplicate/extra entries, and altered source bytes.
- This is release-process verification only. No extension runtime code or manifest version changed. No Blender executable was found on PATH or in the usual Program Files installation directory on this laptop, so no Blender build, validation, background suite, or UI tests were run for this change.
- Owner acceptance of the new process, GitHub-hosted workflow execution, repository secret configuration, a real API upload, and platform-to-Blender update delivery remain unverified. The existing published 1.0.0 was not uploaded again.

### Blender release checklist

Repeat the checks against the final release ZIP. Install in a clean Blender profile, then verify drawing from the Add menu and switching the sidebar between curves and meshes. Check edit entry and exit, transform and topology Undo/Redo, and live profile dimensions. Save and reopen the .blend. Exercise scene and active-object changes, deletion, undo through creation, and disable/re-enable. Confirm Blender restores its native tools and the extension removes its handlers, keymaps, menus, and overlays.

### 1.1.3 drawing-plane choices

The version-only `spline-1.1.3.zip` passed ZIP validation and the package smoke suite on Blender 5.2.5 LTS for Windows. Isolated viewport checks with the Default and Industry Compatible keymaps used the default View Plane in perspective and drew on XY, XZ, and YZ through an offset 3D cursor. The View Plane remained fixed during an orbit between points. A 196-pixel sidebar showed the full Drawing Plane label, changed to **Auto · Orbit to choose** in Front view, and brought back the dropdown after orbiting away. Front automatically drew on XZ. The background suite checked all six standard orientations and reset the setting to View Plane on file load.

The owner accepted 1.1.3 for stable distribution on 2026-12-07.

#### 1.1.3 distribution

- [GitHub release v1.1.3](https://github.com/kielpease/BlenderSpline/releases/tag/v1.1.3) and the local stable installer use the owner-tested ZIP. The [publishing workflow](https://github.com/kielpease/BlenderSpline/actions/runs/47855032298) stopped at asset verification before the upload step.
- The owner uploaded the tested ZIP manually. [Blender Extensions](https://extensions.blender.org/add-ons/spline-maker/#new) lists 1.1.3 as Approved and shows the revised tagline, drawing-plane instructions, and finalized release notes.
- The public Blender Extensions download matches the stable ZIP at SHA256 137df316b25a4421de4beac80c15dc85a8213a4af947f6645570d131a122bc5b. The official Windows x64 Blender 5.2.5 repository feed returns the same version, tagline, and hash. The upgrade of an existing installation through Blender Preferences remains untested.

## Meaningful automated checks

- Plane/ray intersections including parallel rays.
- Angle constraints around boundaries and all quadrants.
- Transform affected-set union for adjacent segments.
- Bézier vertex/handle transformation invariants.
- Background Blender register/unregister, native data creation, save/reopen as relevant.
- Extension package validation and build when available.

Automated/background checks do not establish correctness of mouse picking, cursor feedback, gizmos, or navigation. Each release must list manual tests actually run and remaining limitations.

## 1.2.0 distances and planar faces test build — 2026-12-12

- Blender **5.2.5 LTS for Windows** validated and installed `dist/spline-1.2.0.zip` in an isolated profile. The complete registration and smoke suite passed. The ZIP SHA256 is `fe210688fed309780fdd8739ad358532732e49624aa2ce4bfcec1cdcc234ac50`.
- Background checks verified transformed straight lengths and midpoints, approximate curved length and halfway placement, unitless/metric/Imperial formatting, and hidden anchors. Face checks covered a simple polygon, a hole, disjoint and overlapping outlines, a curved two-anchor loop, open and nonplanar rejection, a tilted and scaled figure-eight, and single-step Undo/Redo.
- Isolated 3D Viewport runs with Default and Industry Compatible keymaps checked visible labels on straight and curved segments, Edit Mode, and the Show Overlays toggle. Clicking **Add Face** in the Object Mode sidebar created the figure-eight mesh, and Blender extruded it successfully in Mesh Edit Mode. Owner testing and exact Blender 5.2.4 testing are pending.

## 1.2.1 Object Mode Make Planar — 2026-12-13

- Blender 5.2.5 LTS for Windows validated and installed `dist/spline-1.2.1.zip`. The full background suite passed, including both planes, multiple paths, edit-hidden points, shared curve data, and Undo/Redo.
- In an isolated Industry Compatible viewport, clicking **Spline → Make Planar** from Object Mode opened the dialog. Confirming used the recorded drawing plane when available and the View Plane otherwise. **Add Face** became available for both test outlines after flattening.

## 1.2.2 hover distances

- Blender 5.2.5 LTS for Windows validated and installed `dist/spline-1.2.2.zip` and passed the background smoke suite, including the session reset and unregister checks.
- In an isolated Industry Compatible viewport, **All** showed the straight and curved measurements. Clicking **On Hover** displayed one at a time as the pointer moved among segments in Object and Curve Edit Mode. The label cleared over empty space and the sidebar, respected **Show Overlays**, and appeared by the pointer when the hovered segment's midpoint was offscreen.

## 1.2.3 Add Face mesh origin

- Blender 5.2.5 LTS for Windows validated and installed `dist/spline-1.2.3.zip` and passed the full smoke suite. Centroid checks covered a square, a concave outline, an off-center hole, unequal disjoint faces, and a tilted figure-eight with Undo/Redo.
- In an isolated Industry Compatible viewport, clicking **Add Face** on a translated, rotated, and scaled L-shaped curve set the mesh origin to its expected surface centroid and preserved all vertex positions in world space.

## 1.2.4 shared direction wings

- Blender 5.2.5 LTS for Windows validated and installed `dist/spline-1.2.4.zip`. The background suite verified that the setting reaches other workspaces and survives saving and reopening the .blend.
- In an isolated Industry Compatible split view, turning wings off from the orthographic viewport and back on from the perspective viewport updated both Spline sidebars and the visible wings. Each viewport kept its orientation and projection.

### 1.2.4 stable promotion

- The owner requested promotion if the stress tests passed. Blender 5.2.5 LTS for Windows validated the exact ZIP and passed the full installed-extension smoke suite. The ZIP matched the package source and has SHA256 `4aeee2fbf8e0830827535252c8d330ec8aafaae8bdc1f1959a1b4d7f4bfe32ba`.
- The stress run filled 256 distinct closed paths, measured 1,024 exact Imperial labels, split 48 figure-eights into 96 faces, and generated 16,384 mesh vertices from 64 curved paths. It rejected a single off-plane handle and a single open path in the dense fixture. Native Add Face, Undo, and Redo passed on the curved fixture.
- Isolated viewport sidebar and mode-entry checks passed with the Default and Industry Compatible keymaps. The candidate checks above cover the new features in the viewport. Blender 5.2.4 and an in-app marketplace upgrade were not tested for this version.
- The verified ZIP was promoted to `stable/spline_maker-stable.zip`.
- Blender Extensions lists 1.2.4 with its release notes and the verified ZIP checksum. The refreshed overview and new lead gallery image were verified on the public listing on 2026-12-28.

## 1.2.5 per-curve color and weight

- Blender 5.2.5 LTS for Windows validated and installed `dist/spline-1.2.5.zip` and passed the full background smoke suite. The save/reopen check covered independent object settings, defaults even when two objects share curve data, and recoloring distance labels when custom color is enabled again.
- An isolated Blender GPU check used the production overlay shader to draw red 1 px and green 7 px strokes and confirmed the wider raster coverage. The owner accepted the tested build and requested stable promotion and release.
- The exact ZIP passed the isolated viewport lifecycle suite with Default and Industry Compatible keymaps in Blender 5.2.5 LTS. Drawing, edit entry and exit, undo and redo, and handler cleanup passed.
- For the viewport check, draw two separate splines, edit one, and set a different **Spline Color** and **Spline Weight**. Confirm the second stays at its own color and 1 px. Toggle **Use Spline Color** off and on, and reopen the .blend to confirm each object's choices.
- On 2026-12-31, the tested installer was promoted to `stable/spline_maker-stable.zip` and published through GitHub and the Blender Extensions manual upload. Blender Extensions shows Approved, the release notes, and the **Add Mesh** tag. Both public packages match the stable ZIP SHA-256 `20c2766abdc3a9f2903f0755b9180f6872b8536174fc4c23ddae96b50b4659df`. The GitHub workflow passed package verification and stopped at upload because the repository secret is absent.
- Blender 5.2.5 LTS refreshed the official repository and upgraded an enabled 1.2.4 installation to 1.2.5 in an isolated profile. The upgraded add-on stayed enabled, declared **Add Mesh**, and registered the 1 px default.

## 1.1.2 sidebar selection - 2026-12-06

Owner accepted the tested ZIP. Blender 5.2.5 LTS for Windows passed background smoke tests and the sidebar viewport regression with Default and Industry Compatible keymaps. Checked the default-off preference, opt-in switching, restoration of Item and View, manual tab choice, repeated clicks, Edit Mode transitions, and a closed sidebar. Exact 5.2.4 and an upgrade through the official repository remain unverified.

Blender Extensions lists 1.1.2 as Approved after the manual upload. The public download advertises the same SHA-256 as the tested ZIP, and the public release notes link to the Draw Spline menu screenshot. The in-app upgrade remains untested.
