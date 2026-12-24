"""Draws one chart per feature, with made-up data. Run: python examples.py [output folder]"""

import sys
from pathlib import Path

import pandas as pd
from plotnine import (
    aes, coord_flip, element_blank, geom_col, geom_line, geom_tile, ggplot, labs, scale_x_continuous, theme,
)

from parmet_viz import (
    label_ends, scale_color_parmet, scale_fill_parmet, scale_fill_parmet_c, scale_fill_parmet_div, theme_parmet,
)

NOTE = "Made-up data."
series = {
    "Alpha": [30, 34, 33, 39, 44, 48],
    "Bravo": [28, 27, 31, 30, 36, 35],
    "Charlie": [22, 25, 24, 28, 27, 29],
    "Delta": [18, 17, 21, 19, 22, 23],
    "Echo": [12, 14, 11, 15, 13, 16],
}
trend = pd.DataFrame(
    [(name, 2021 + i, v) for name, vals in series.items() for i, v in enumerate(vals)],
    columns=["name", "year", "value"],
)
latest = trend[trend.year == 2026]
change = latest.assign(change=[14, -6, 9, -11, 3])

room = scale_x_continuous(expand=(0.02, 0, 0.15, 0), breaks=range(2021, 2027))
lines = ggplot(trend, aes("year", "value", color="name")) + geom_line(size=1.3) + room + theme_parmet()
named = [label_ends(trend, "year", "value", "name"), theme(legend_position="none")]

charts = {
    "lines": lines + named + scale_color_parmet() + labs(title="Five series", x="", y="", caption=NOTE),
    "highlight": lines + named + scale_color_parmet(highlight="Bravo")
    + labs(title="One series highlighted", x="", y="", caption=NOTE),
    "bars": ggplot(latest, aes("name", "value", fill="name")) + geom_col(width=0.8) + scale_fill_parmet()
    + theme_parmet() + theme(legend_position="none", panel_grid_major_x=element_blank())
    + labs(title="Bars", x="", y="", caption=NOTE),
    "low_to_high": ggplot(trend, aes("factor(year)", "name", fill="value")) + geom_tile(color="#f3ead6", size=1)
    + scale_fill_parmet_c() + theme_parmet() + labs(title="Low to high", x="", y="", fill="", caption=NOTE),
    "gain_loss": ggplot(change, aes("name", "change", fill="change")) + geom_col(width=0.8) + coord_flip()
    + scale_fill_parmet_div(limit=14) + theme_parmet()
    + labs(title="Loss and gain", x="", y="", fill="", caption=NOTE),
}

if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "output")
    out.mkdir(parents=True, exist_ok=True)
    for name, chart in charts.items():
        chart.save(out / f"{name}.png", verbose=False)
        print(out / f"{name}.png")
