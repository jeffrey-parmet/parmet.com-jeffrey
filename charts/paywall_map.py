"""Paywall map: price (up/down) against free posts (left/right).

Run: python paywall_map.py [output file]
"""

import sys
from pathlib import Path

import pandas as pd
from plotnine import (
    aes, arrow, coord_fixed, element_rect, geom_segment, geom_text, ggplot, theme, theme_void, xlim, ylim,
)

from parmet_viz import CREAM, DISPLAY_FONT, LABEL_FONT, PALETTE, TEXT

# The four ends of the axes: 12, 3, 6 and 9 o'clock.
ends = pd.DataFrame(
    [
        ("Higher $ paywall", 0, 1.09),
        ("Lots of\nfree posts", 1.22, 0),
        ("Lower $ paywall", 0, -1.09),
        ("No free\nposts", -1.22, 0),
    ],
    columns=["text", "x", "y"],
)

# What each corner between them means, clockwise from the top right.
corners = pd.DataFrame(
    [
        ("Early-stage\nrevenue", 0.52, 0.52),
        ("Sustainability\nfocus", 0.52, -0.52),
        ("Weird", -0.52, -0.52),
        ("Late-stage\nrevenue", -0.52, 0.52),
    ],
    columns=["text", "x", "y"],
)

axes = pd.DataFrame({"x": [-1, 0], "y": [0, -1], "xend": [1, 0], "yend": [0, 1]})

chart = (
    ggplot()
    + geom_segment(
        aes("x", "y", xend="xend", yend="yend"),
        data=axes,
        color=TEXT,
        size=1.1,
        arrow=arrow(length=0.12, ends="both", type="closed"),
    )
    + geom_text(aes("x", "y", label="text"), data=ends, family=LABEL_FONT, fontweight=700, size=14, color=TEXT)
    + geom_text(aes("x", "y", label="text"), data=corners, family=DISPLAY_FONT, size=20, lineheight=0.8, color=PALETTE["teal"])
    + xlim(-1.45, 1.45)
    + ylim(-1.18, 1.18)
    + coord_fixed(expand=False)
    + theme_void()
    + theme(figure_size=(8, 6.5), dpi=200, plot_background=element_rect(fill=CREAM, color=CREAM))
)

if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "output/paywall-map.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    chart.save(out, verbose=False)
    print(out)
