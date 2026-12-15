# SPDX-FileCopyrightText: 2026 Sebastian Ladhoff
# SPDX-License-Identifier: GPL-3.0-only
# See LICENSE in the project root for the full license text.

"""Opt-in diagnostics, independent of user settings and saved documents."""
import os
from math import ceil


def enabled():
    return os.environ.get('THONNY_SE_DEBUG', '').strip().lower() in ('1', 'true', 'yes', 'on')


def draw_coordinates(view):
    """Viewport rulers show model coordinates; guides mark selected card bounds."""
    canvas = view.canvas
    tag = 'uml-debug'
    canvas.delete(tag)
    if view.exporting or not enabled():
        return
    zoom = view.zoom
    left, top = canvas.canvasx(0), canvas.canvasy(0)
    right, bottom = left+canvas.winfo_width(), top+canvas.winfo_height()
    u = view.typography.units
    ruler = u(25)
    face = view.normal
    ink, background = ('#dce8f5', '#253342') if view._colors else ('#34465b', '#edf2f7')
    accent = '#ffbf69' if view._colors else '#a84a00'
    selected = view.editor.selected_class_ids()
    for cid in selected:
        if cid not in view.cards:
            continue
        x1, y1, x2, y2 = view.cards[cid]
        for x in (x1, x2):
            sx = x*zoom
            canvas.create_line(sx, top+ruler, sx, bottom, fill=accent, dash=(4, 3), tags=tag)
        for y in (y1, y2):
            sy = y*zoom
            canvas.create_line(left+ruler, sy, right, sy, fill=accent, dash=(4, 3), tags=tag)
    canvas.create_rectangle(left, top, right, top+ruler, fill=background, outline='', tags=tag)
    canvas.create_rectangle(left, top, left+ruler, bottom, fill=background, outline='', tags=tag)
    # Choose readable ticks in model units, independently of design scaling.
    step = next((s for s in (25, 50, 100, 200, 500, 1000) if s*zoom >= u(75)), 1000)
    for axis, low, high in ((0, left+ruler, right), (1, top+ruler, bottom)):
        for value in range(ceil(low/zoom/step)*step, ceil(high/zoom/step)*step, step):
            pos = value*zoom
            if axis == 0:
                canvas.create_line(pos, top+ruler-u(4), pos, top+ruler, fill=ink, tags=tag)
                canvas.create_text(pos, top+ruler/2, text=str(value), fill=ink, font=face, tags=tag)
            else:
                canvas.create_line(left+ruler-u(4), pos, left+ruler, pos, fill=ink, tags=tag)
                canvas.create_text(left+ruler/2, pos, text=str(value), angle=90, fill=ink, font=face, tags=tag)
    for cid in selected:
        if cid not in view.cards:
            continue
        x1, y1, x2, y2 = view.cards[cid]
        for value in (x1, x2):
            pos = value*zoom
            if left+ruler <= pos <= right:
                item = canvas.create_text(pos, top+ruler/2, text=f'X={value:g}', fill=accent, font=face, tags=tag)
                box = canvas.bbox(item)
                cover = canvas.create_rectangle(*box, fill=background, outline='', tags=tag)
                canvas.tag_lower(cover, item)
        for value in (y1, y2):
            pos = value*zoom
            if top+ruler <= pos <= bottom:
                item = canvas.create_text(left+ruler/2, pos, text=f'Y={value:g}', angle=90, fill=accent, font=face, tags=tag)
                box = canvas.bbox(item)
                cover = canvas.create_rectangle(*box, fill=background, outline='', tags=tag)
                canvas.tag_lower(cover, item)
    canvas.create_text(left+ruler/2, top+ruler/2, text='X/Y', fill=ink, font=face, tags=tag)
