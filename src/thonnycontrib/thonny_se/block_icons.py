# SPDX-FileCopyrightText: 2026 Sebastian Ladhoff
# SPDX-License-Identifier: GPL-3.0-only
# See LICENSE in the project root for the full license text.

"""The same small block symbols in the palette and editing dialogs."""
from .model import IF_KINDS


def draw_block_symbol(canvas, kind, bounds, *, fill, ink, width=1):
    left, top, right, bottom = bounds
    def point(x, y):
        return left+(x-10)*(right-left)/40, top+(y-17)*(bottom-top)/28
    def line(*points):
        canvas.create_line(*(v for x,y in points for v in point(x,y)),fill=ink,width=width)
    symbol=canvas.create_rectangle(*bounds,fill=fill,outline=ink,width=width)
    if kind=='statement':
        line((18,27),(42,27));line((18,34),(36,34))
    elif kind=='call':
        line((15,17),(15,45));line((45,17),(45,45))
    elif kind in IF_KINDS or kind=='switch':
        line((10,17),(30,33),(50,17));line((30,33),(30,45))
        if kind=='switch':line((20,25),(20,45))
    elif kind=='try':
        line((10,25),(50,25));line((18,25),(18,45));line((18,35),(50,35))
    else:
        line((19,27),(50,27));line((19,27),(19,45))
    return symbol
