# SPDX-FileCopyrightText: 2026 Pease Technology
# SPDX-License-Identifier: GPL-3.0-or-later

"""World-space distances and label anchors for native Bézier segments."""

from mathutils.geometry import interpolate_bezier
from bpy.utils import units

from .segment_selection import segments

_LENGTH_UNITS = {
    "KILOMETERS": (1000.0, "km"),
    "METERS": (1.0, "m"),
    "CENTIMETERS": (0.01, "cm"),
    "MILLIMETERS": (0.001, "mm"),
    "MICROMETERS": (0.000001, "µm"),
    "MILES": (1609.344, "mi"),
    "FEET": (0.3048, "ft"),
    "INCHES": (0.0254, "in"),
    "THOU": (0.0000254, "thou"),
}


def format_distance(length, settings):
    if settings.system == "NONE":
        return f"{length:.5g}"
    scaled = length * settings.scale_length
    fixed = _LENGTH_UNITS.get(settings.length_unit)
    if fixed is not None and not settings.use_separate:
        size, suffix = fixed
        return f"{scaled / size:.5g} {suffix}"
    return units.to_string(settings.system, "LENGTH", scaled, precision=5,
                           split_unit=settings.use_separate)


def measure(controls):
    """Return (length, halfway point, curved), or None for a collapsed segment."""
    start, outgoing, incoming, end = controls
    chord = end - start
    length = chord.length
    if length:
        axis = chord / length
        tolerance = length * 1e-6

        def on_segment(point):
            offset = point - start
            along = offset.dot(axis)
            return (-tolerance <= along <= length + tolerance
                    and (offset - along * axis).length <= tolerance)

        if on_segment(outgoing) and on_segment(incoming):
            return length, start.lerp(end, 0.5), False

    points = interpolate_bezier(*controls, 129)
    spans = [(a, b, (b - a).length) for a, b in zip(points, points[1:])]
    total = sum(length for _, _, length in spans)
    if not total:
        return None
    remaining = total * 0.5
    for a, b, length in spans:
        if length and remaining <= length:
            return total, a.lerp(b, remaining / length), True
        remaining -= length


def segment_label(a, b, matrix, settings):
    # Measure relative to the first anchor so translations cannot affect length.
    linear = matrix.to_3x3()
    controls = tuple(linear @ (p - a.co) for p in (a.co, a.handle_right, b.handle_left, b.co))
    result = measure(controls)
    if result is None:
        return None
    length, center, curved = result
    text = format_distance(length, settings)
    return matrix @ a.co + center, f"≈ {text}" if curved else text


def labels(obj, settings, *, include_hidden=False):
    matrix = obj.matrix_world
    for _, a, b in segments(obj.data, include_hidden=include_hidden):
        label = segment_label(a, b, matrix, settings)
        if label is not None:
            yield label
