# Charts

Chart theme and colorblind-friendly colors for the site, on top of [plotnine](https://plotnine.org), a Python version of ggplot2. Jekyll skips this folder, so nothing here is published.

## Set up

```sh
cd charts
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python examples.py   # draws sample charts into charts/output/
```

## Use

```python
from plotnine import *
from parmet_viz import *

chart = (
    ggplot(df, aes("year", "value", color="name"))
    + geom_line(size=1.3)
    + label_ends(df, "year", "value", "name")
    + scale_x_continuous(expand=(0.02, 0, 0.15, 0))  # room for the names
    + scale_color_parmet()
    + theme_parmet()
    + theme(legend_position="none")
    + labs(title="My chart")
)
chart.save("../img/posts/my-chart.png")
```

| For | Add |
|---|---|
| Up to 5 categories | `scale_color_parmet()` for lines and points, `scale_fill_parmet()` for bars |
| One category that matters | `scale_color_parmet(highlight="Rent")` |
| The same colors in every chart | `scale_color_parmet(colors={"Rent": "teal", "Food": "orange"})` |
| Low to high | `scale_fill_parmet_c()` |
| Loss and gain | `scale_fill_parmet_div(limit=10)`, where 10 is the largest value either way |

## Colors

Assigned in this order, which keeps the first few as far apart as possible:

| Name | Hex | |
|---|---|---|
| ink | `#083340` | darker than the site's |
| orange | `#c3582c` | same as the site |
| mustard | `#ccb94b` | same as the site |
| plum | `#b280a5` | lighter than the site's |
| teal | `#265f66` | same as the site |

Under simulated colorblindness the closest pair, orange and teal, scores 11.6; 8 or more is comfortable. Mustard and plum are faint on cream, so name the lines directly with `label_ends()`.

The fonts in `fonts/` are the site's own, under the Open Font License.
