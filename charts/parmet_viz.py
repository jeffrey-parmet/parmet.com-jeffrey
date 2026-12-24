"""Chart theme and color scales for parmet.com, built on plotnine (ggplot2 for Python)."""

from collections import defaultdict
from pathlib import Path

from matplotlib import font_manager
from plotnine import (
    aes,
    element_blank,
    element_line,
    element_rect,
    element_text,
    geom_text,
    scale_color_gradientn,
    scale_color_manual,
    scale_fill_gradientn,
    scale_fill_manual,
    theme,
    theme_minimal,
)

# Series colors, in the order they are assigned. The order matters: it keeps the
# first two, three and four colors as far apart as possible for colorblind readers.
# Orange, mustard and teal are exact style.css values; ink and plum are adjusted.
PALETTE = {
    "ink": "#083340",
    "orange": "#c3582c",
    "mustard": "#ccb94b",
    "plum": "#b280a5",
    "teal": "#265f66",
}

CREAM = "#f3ead6"  # page background
TEXT = "#0e3f50"  # the site's --ink
GRAY = "#b5b0a1"  # series pushed into the background by highlight=

DISPLAY_FONT = "Lilita One"
LABEL_FONT = "Josefin Sans"

for _font in (Path(__file__).parent / "fonts").glob("*.ttf"):
    font_manager.fontManager.addfont(str(_font))


def _hex(color):
    return PALETTE.get(color, color)


def _discrete(scale, highlight, colors, kwargs):
    if highlight is not None and colors is not None:
        raise ValueError("Use highlight= or colors=, not both.")

    if highlight is not None:
        names = [highlight] if isinstance(highlight, str) else list(highlight)
        order = ["orange", "ink", "mustard", "plum", "teal"]
        if len(names) > len(order):
            raise ValueError(f"Can highlight at most {len(order)} series.")
        lookup = defaultdict(lambda: GRAY, zip(names, map(_hex, order)))
        result = scale(values=list(PALETTE.values()), **kwargs)
        result.palette = lambda n: lookup
        return result

    if colors is not None:
        return scale(values={k: _hex(v) for k, v in colors.items()}, **kwargs)

    values = list(PALETTE.values())

    def palette(n):
        if n > len(values):
            raise ValueError(
                f"This chart has {n} series but the palette has {len(values)} colors. "
                "Use highlight='name' to gray out the rest, or facet_wrap() to split it up."
            )
        return values

    result = scale(values=values, **kwargs)
    result.palette = palette
    return result


def scale_color_parmet(highlight=None, colors=None, **kwargs):
    """Colors for categories (lines, points).

    highlight: a series name, or a list of them; everything else turns gray.
    colors: pin series to colors, e.g. {"Rent": "teal", "Food": "orange"}, so a
        series keeps its color from one chart to the next.
    """
    return _discrete(scale_color_manual, highlight, colors, kwargs)


def scale_fill_parmet(highlight=None, colors=None, **kwargs):
    """Colors for categories (bars, areas). Same options as scale_color_parmet."""
    return _discrete(scale_fill_manual, highlight, colors, kwargs)


# Low to high. Starts a step darker than the page so the lowest values stay visible.
_SEQUENTIAL = ["#dcd8c8", "#7f9490", PALETTE["ink"]]
_DIVERGING = [PALETTE["orange"], CREAM, PALETTE["ink"]]


def _diverging(scale, limit, kwargs):
    # Symmetric limits are what put zero on the neutral middle color.
    if limit <= 0:
        raise ValueError("limit must be a positive number.")
    return scale(colors=_DIVERGING, limits=(-limit, limit), **kwargs)


def scale_color_parmet_c(**kwargs):
    """Light-to-dark shading for low-to-high numbers."""
    return scale_color_gradientn(colors=_SEQUENTIAL, **kwargs)


def scale_fill_parmet_c(**kwargs):
    """Light-to-dark shading for low-to-high numbers."""
    return scale_fill_gradientn(colors=_SEQUENTIAL, **kwargs)


def scale_color_parmet_div(limit, **kwargs):
    """Orange for negative, ink for positive, cream at zero.

    limit: the largest value in either direction. Values beyond it are not colored.
    """
    return _diverging(scale_color_gradientn, limit, kwargs)


def scale_fill_parmet_div(limit, **kwargs):
    """Orange for negative, ink for positive, cream at zero. See scale_color_parmet_div."""
    return _diverging(scale_fill_gradientn, limit, kwargs)


def label_ends(data, x, y, series, size=11, **kwargs):
    """Write each series' name at the right-hand end of its line.

    Leave room for the names with scale_x_continuous(expand=(0.02, 0, 0.2, 0)),
    or the same expand= on scale_x_date.
    """
    present = data.dropna(subset=[x, y])
    last = present.loc[present.groupby(series, observed=True)[x].idxmax()].copy()
    last["_label"] = "  " + last[series].astype(str)
    return geom_text(
        aes(x=x, y=y, label="_label"),
        data=last,
        inherit_aes=False,
        ha="left",
        va="center",
        size=size,
        color=TEXT,
        family=LABEL_FONT,
        fontweight=600,
        **kwargs,
    )


class theme_parmet(theme_minimal):
    """The site's look: cream background, Lilita One titles, Josefin Sans labels."""

    def __init__(self, base_size=12):
        super().__init__(base_size=base_size, base_family=LABEL_FONT)
        self += theme(
            figure_size=(8, 5),
            dpi=200,
            text=element_text(family=LABEL_FONT, weight=600, color=TEXT),
            plot_title=element_text(
                family=DISPLAY_FONT, weight=400, size=base_size * 1.8, color=PALETTE["teal"], ha="left"
            ),
            plot_subtitle=element_text(size=base_size * 1.05, ha="left"),
            plot_caption=element_text(size=base_size * 0.8, ha="left"),
            plot_title_position="plot",
            plot_caption_position="plot",
            axis_text=element_text(color=TEXT, size=base_size * 0.9),
            strip_text=element_text(weight=700, size=base_size),
            plot_background=element_rect(fill=CREAM, color=CREAM),
            panel_background=element_rect(fill=CREAM, color=CREAM),
            legend_background=element_blank(),
            legend_key=element_blank(),
            legend_position="top",
            legend_justification="left",
            panel_grid_major=element_line(color="#d9d3c1", size=0.6),
            panel_grid_minor=element_blank(),
            panel_spacing=0.04,
            plot_margin=0.03,
        )
