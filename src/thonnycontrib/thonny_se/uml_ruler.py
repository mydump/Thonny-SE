# SPDX-FileCopyrightText: 2026 Sebastian Ladhoff
# SPDX-License-Identifier: GPL-3.0-only
# See LICENSE in the project root for the full license text.

"""Separate UML ruler widgets and selected-card coordinate guides."""
from math import ceil, floor
from .uml_geometry import GRID_ORIGIN, GRID_STEP, ruler_step
from .ui_style import DARK_DIAGRAM_COLORS, RULER_FILL, MUTED, DISABLED, SELECT, SELECTION_FILL


def draw_ruler(view):
    """Keep the canvas origin untouched; rulers occupy their own grid cells."""
    canvas = view.canvas
    canvas.delete('uml-ruler')
    surfaces = (view.top_ruler, view.left_ruler, view.ruler_corner)
    shown = view.show_ruler and not view.exporting
    size = view.typography.units(25)
    layout = (shown, size)
    if getattr(view, '_ruler_layout', None) != layout:
        view._ruler_layout = layout
        if shown:
            view.top_ruler.configure(height=size)
            view.left_ruler.configure(width=size)
            view.ruler_corner.configure(width=size, height=size)
            view.top_ruler.grid(row=0, column=1, sticky='ew')
            view.left_ruler.grid(row=1, column=0, sticky='ns')
            view.ruler_corner.grid(row=0, column=0)
        else:
            for surface in surfaces:
                surface.grid_remove()
    for surface in surfaces:
        surface.delete('all')
    if not shown:
        return
    palette = DARK_DIAGRAM_COLORS if view._colors else {}
    background, ink, border, accent, highlight = (
        palette.get(color, color) for color in (RULER_FILL, MUTED, DISABLED, SELECT, SELECTION_FILL))
    for surface in surfaces:
        surface.configure(background=background)
    zoom, u, face = view.zoom, view.typography.units, view.normal
    left, top = canvas.canvasx(0), canvas.canvasy(0)
    width, height = canvas.winfo_width(), canvas.winfo_height()
    major = ruler_step(zoom, u(75))
    selected = view.editor.selected_class_ids()
    tag = 'uml-ruler'
    for cid in selected:
        if cid not in view.cards:
            continue
        x1, y1, x2, y2 = view.cards[cid]
        for x in (x1, x2):
            sx = round(x*zoom)
            canvas.create_line(sx, top, sx, top+height, fill=accent, dash=(4,3), tags=tag)
        for y in (y1, y2):
            sy = round(y*zoom)
            canvas.create_line(left, sy, left+width, sy, fill=accent, dash=(4,3), tags=tag)
    for axis, surface, origin, length in ((0,view.top_ruler,left,width), (1,view.left_ruler,top,height)):
        for index in range(ceil((origin/zoom-GRID_ORIGIN)/GRID_STEP),
                           floor(((origin+length)/zoom-GRID_ORIGIN)/GRID_STEP)+1):
            value = GRID_ORIGIN+index*GRID_STEP
            pos = round(value*zoom-origin)
            primary = value % major == 0
            tick = u(7 if primary else 3)
            points = (pos,size-tick,pos,size) if axis == 0 else (size-tick,pos,size,pos)
            surface.create_line(*points,fill=ink,tags='ruler-tick')
            if primary:
                if axis == 0:
                    surface.create_text(pos if pos > u(8) else pos+u(3),size/2,
                        anchor='center' if pos > u(8) else 'w', text=str(value),font=face,fill=ink,tags='ruler-tick-label')
                else:
                    surface.create_text(size/2,max(u(5),pos),angle=90,text=str(value),font=face,fill=ink,tags='ruler-tick-label')
        border_points = (0,size-1,length,size-1) if axis == 0 else (size-1,0,size-1,length)
        surface.create_line(*border_points,fill=border)
        for cid in selected:
            if cid not in view.cards:
                continue
            bounds = view.cards[cid]
            for value in (bounds[axis],bounds[axis+2]):
                pos = round(value*zoom-origin)
                if not 0 <= pos <= length:
                    continue
                text = f'{"X" if axis == 0 else "Y"}={value:g}'
                half = face.measure(text)/2+u(3)
                center = max(half,min(pos,length-half))
                xy = (center,size/2) if axis == 0 else (size/2,center)
                item = surface.create_text(*xy,text=text,angle=0 if axis == 0 else 90,
                                           font=face,fill=accent,tags='ruler-coordinate')
                box = surface.bbox(item)
                padded = (box[0]-u(2),box[1]-u(2),box[2]+u(2),box[3]+u(2))
                for other in surface.find_overlapping(*padded):
                    if 'ruler-tick-label' in surface.gettags(other):
                        surface.itemconfigure(other,state='hidden')
                cover = surface.create_rectangle(*padded,fill=highlight,outline='')
                surface.tag_lower(cover,item)
    view.ruler_corner.create_text(size/2,size/2,text='X/Y',fill=ink,font=face)
