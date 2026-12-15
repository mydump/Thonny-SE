# SPDX-FileCopyrightText: 2026 Sebastian Ladhoff
# SPDX-License-Identifier: GPL-3.0-only
# See LICENSE in the project root for the full license text.

"""Relationship labels bound to local path sections and endpoints."""
from dataclasses import dataclass
from math import hypot
def overlaps(first, second, gap=3):
    return (first[0] < second[2]+gap and second[0] < first[2]+gap
            and first[1] < second[3]+gap and second[1] < first[3]+gap)


def crosses_box(first, last, box, gap=5):
    """Whether a segment touches the padded text box (including its interior)."""
    left, top, right, bottom = box
    low, high = 0.0, 1.0
    for start, end, minimum, maximum in (
            (first[0], last[0], left-gap, right+gap),
            (first[1], last[1], top-gap, bottom+gap)):
        delta = end-start
        if not delta:
            if not minimum <= start <= maximum:
                return False
            continue
        enter, leave = sorted(((minimum-start)/delta, (maximum-start)/delta))
        low, high = max(low, enter), min(high, leave)
        if low > high:
            return False
    return True


def path_position(points, fraction):
    """Point, unit tangent and length at a normalized polyline distance."""
    lengths = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(points, points[1:])]
    total = sum(lengths)
    distance = min(1, max(0, fraction))*total
    for (a, b), length in zip(zip(points, points[1:]), lengths):
        if length and distance <= length:
            ux, uy = (b[0]-a[0])/length, (b[1]-a[1])/length
            return (a[0]+ux*distance, a[1]+uy*distance), (ux, uy), total
        distance -= length
    return points[-1], (1, 0), total


def name_span(points, occupied):
    """Choose a visible part once; export keeps this normalized part and side."""
    lengths = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(points, points[1:])]
    total = sum(lengths)
    blocked, distance = [], 0
    if total:
        for (a, b), length in zip(zip(points, points[1:]), lengths):
            if not length:
                continue
            left, right = min(a[0], b[0]), max(a[0], b[0])
            top, bottom = min(a[1], b[1]), max(a[1], b[1])
            for box in occupied:
                if right < box[0]-4 or left > box[2]+4 or bottom < box[1]-4 or top > box[3]+4:
                    continue
                low, high = 0., 1.
                for axis in (0, 1):
                    delta = b[axis]-a[axis]
                    minimum, maximum = box[axis]-4, box[axis+2]+4
                    if not delta:
                        if not minimum <= a[axis] <= maximum:
                            high = -1
                            break
                    else:
                        enter, leave = sorted(((minimum-a[axis])/delta, (maximum-a[axis])/delta))
                        low, high = max(low, enter), min(high, leave)
                if low < high:
                    blocked.append(((distance+low*length)/total, (distance+high*length)/total))
            distance += length
    visible, end = [], 0.
    for first, last in sorted(blocked):
        if first > end:
            visible.append((end, first))
        end = max(end, last)
    if end < 1:
        visible.append((end, 1.))
    first, last = min(visible or [(0., 1.)],
                      key=lambda span: (round(max(span[0]-.5, .5-span[1], 0), 12),
                                        -round(span[1]-span[0], 12), span[0]))
    _, (ux, uy), _ = path_position(points, (first+last)/2)
    side = (1 if uy >= 0 else -1) if abs(uy) > abs(ux) else (1 if ux >= 0 else -1)
    return first, last, side


@dataclass(frozen=True)
class LabelAnchor:
    point: tuple
    tangent: tuple
    side: int
    along_limit: float = 12
    clearance: float = 6


def name_label_anchor(points, span, *, clearance=6):
    first, last, side = span
    point, tangent, length = path_position(points, (first+last)/2)
    return LabelAnchor(point, tangent, side, min(12, length*(last-first)/4), clearance)


def end_label_anchor(points, key, size, side, *, head=0, clearance=6):
    route = points if key == 'start' else tuple(reversed(points))
    _, (ux, uy), length = path_position(route, 0)
    half_along = (abs(ux)*size[0]+abs(uy)*size[1])/2
    distance = min(max(14, half_along+5)+head, length*.4)
    point, tangent, _ = path_position(route, distance/length if length else 0)
    return LabelAnchor(point, tangent, side, min(8, length*.05), clearance)


def place_label(center, size, occupied, segments=(), *, anchor=None):
    """Avoid nearby obstacles without losing the label's section, end or side.

    Search only along the local tangent and a short distance farther outwards.
    In an overcrowded layout prefer a local conflict to an unrelated free spot.
    """
    anchor = anchor or LabelAnchor(center, (1, 0), 1)
    width, height = size
    ux, uy = anchor.tangent
    nx, ny = uy*anchor.side, -ux*anchor.side
    distance = (abs(nx)*width+abs(ny)*height)/2 + anchor.clearance
    px, py = anchor.point
    alongs = sorted({0, -min(6, anchor.along_limit), min(6, anchor.along_limit),
                     -anchor.along_limit, anchor.along_limit}, key=lambda value: (abs(value), value))
    slots = []
    for extra in (0, 6, 12, 18):
        for along in alongs:
            cx, cy = px+ux*along+nx*(distance+extra), py+uy*along+ny*(distance+extra)
            box = (cx-width/2, cy-height/2, cx+width/2, cy+height/2)
            slots.append(((cx, cy), box, along*along+extra*extra))
    region = (min(box[0] for _, box, _ in slots), min(box[1] for _, box, _ in slots),
              max(box[2] for _, box, _ in slots), max(box[3] for _, box, _ in slots))
    occupied = [box for box in occupied if overlaps(region, box)]
    nearby = [(a, b) for a, b in segments
              if max(a[0], b[0]) >= region[0]-5 and min(a[0], b[0]) <= region[2]+5
              and max(a[1], b[1]) >= region[1]-5 and min(a[1], b[1]) <= region[3]+5]
    choices = []
    for position, box, movement in slots:
        collisions = [other for other in occupied if overlaps(box, other)]
        area = sum(max(0, min(box[2], other[2])-max(box[0], other[0]))
                   *max(0, min(box[3], other[3])-max(box[1], other[1])) for other in collisions)
        lines = sum(crosses_box(a, b, box) for a, b in nearby)
        score = (len(collisions), area, lines, movement)
        if score == (0, 0, 0, 0):
            return position, box
        choices.append((score, position, box))
    _, position, box = min(choices, key=lambda choice: choice[0])
    return position, box
