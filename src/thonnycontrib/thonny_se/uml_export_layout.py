# SPDX-FileCopyrightText: 2026 Sebastian Ladhoff
# SPDX-License-Identifier: GPL-3.0-only
# See LICENSE in the project root for the full license text.

"""Vertical export compaction, derived without changing saved coordinates."""


from bisect import bisect_right


def vertical_offsets(bounds, reductions):
    """Keep direct vertical gaps, searching only their sorted predecessor range."""
    ordered = sorted(bounds, key=lambda key: (bounds[key][3], bounds[key][1], str(key)))
    bottoms = [bounds[key][3] for key in ordered]
    highest_tops = []
    for key in ordered:
        previous = highest_tops[-1] if highest_tops else float('-inf')
        highest_tops.append(max(previous, bounds[key][1]))
    offsets, weights = {}, []
    for index, key in enumerate(ordered):
        # Eligible predecessors end before this card starts. Those ending
        # before another eligible card starts are indirect and can be skipped.
        end = bisect_right(bottoms, bounds[key][1], 0, index)
        start = bisect_right(bottoms, highest_tops[end-1], 0, end) if end else 0
        offset = min(weights[start:end]) if end else 0
        offsets[key] = offset
        weights.append(offset + reductions.get(key, 0))
    return offsets
