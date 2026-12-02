"""The lobulus of the liver: the maps of the zones on the hexagon of the lobule.

The liver of the model is a chain of zones along the sinusoid, from periportal
(zone 1) to pericentral (the last zone), a one-dimensional gradient. The
zonation engine of pkpdsim draws that gradient in two dimensions: the lobule is
the idealized hexagon with the portal triads at its corners and the central vein
in its middle, and a zone is the band between the isolines of the two ends of
its lobular position (`pkpdsim.zonation.render.lobule_bands`, drawn into a
chart of sbmlsim by `pkpdsim.zonation.figures.draw_lobule`). A map of this
model therefore draws ten
bands, one per zone, and the periportal zone lies at the six corners where the
blood enters the lobulus.

What the model composes of the engine is here: the reading of a result over the
zones, re-exported from `pkpdsim.zonation.results` so that the package has one
place it imports it from (`Band`, `zone_band`, `series_band`, `zone_column`,
`band_text`, `zone_positions`), and the figure of the study (`lobulus_figure`):
a row per quantity (`Row`) and a column per condition (`Column`), the colour
scale of a row shared by its columns, the profile of the zones along the
sinusoid in the last column, the measured zones of the histology where a row
has them (a three-band map, a NaN for the third without data, drawn in the grey
of `draw_lobule`)
and the legend of the conditions.

A measured score of the histology is a region of the real lobulus, the
periportal and the pericentral third, not a set of zones: its map has three
bands (`Row.measured`: the periportal third, the middle one without a
measurement, the pericentral third), so the colour and the border of a band
coincide. The simulated maps keep their ten bands with the dotted isolines of
1/3 and 2/3.

A run over the draws of the fitted parameters (`--uncertainty`) simulates every
condition once per draw: the maps show the median of the draws and the profiles
the median with the band of the quantiles of the run (`Band`).
"""

from collections.abc import Callable, Sequence
from dataclasses import dataclass, field, replace

import numpy as np
from pkpdsim.zonation.figures import (
    POSITION,
    Band,
    ColorScale,
    colorbar,
    draw_lobule,
    fill_band,
    lobule_axes,
    panel_aspects,
)
from pkpdsim.zonation.profiles import zone_positions
from pkpdsim.zonation.results import band_text, series_band, zone_band, zone_column
from sbmlsim.experiment.draws import UncertaintyRun
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot, LineType
from sbmlsim.result.scan import ScanResult

#: the sampling of the isolines of a band (`draw_lobule`), measured for the grid
#: of small maps of the figures: the file is about linear in it
POINTS = 4

#: the columns of the grid of a map and of the profile, the width ratio 1 : 1.4
_MAP_COLUMNS = 5
_PROFILE_COLUMNS = 7

#: the fonts of the figure
_FONTS: dict[str, float | str] = {
    "title": 14,
    "title_weight": "bold",
    "plot_title": 11,
    "label": 10,
    "tick": 9,
    "tick_y": 9,
    "legend": 8,
}

__all__ = [
    "Band",
    "Column",
    "Row",
    "band_text",
    "lobulus_figure",
    "series_band",
    "zone_band",
    "zone_column",
    "zone_positions",
]


@dataclass(frozen=True)
class Column:
    """A column of a figure: a condition at a time.

    Attributes:
        label: the header of the column.
        color: the colour of the condition in the profile.
        result: the result of the simulation.
        hours: the time.
        style: the line style of the column in the profile.
        run: the draws of a run over them, `None` without draws.
    """

    label: str
    color: str
    result: ScanResult
    hours: float
    style: LineType = "solid"
    run: UncertaintyRun | None = None


@dataclass(frozen=True)
class Row:
    """A row of a figure: a quantity of the zones.

    Attributes:
        label: the label of the quantity.
        unit: the unit of the quantity.
        cmap: the name of the colour map.
        selections: the selections of the zones.
        source_unit: the unit in which the selections are read, before the
            transformation; `None` is `unit`.
        transform: the transformation of the values of the zones.
        map_label: the label of the colour scale; `None` is only the unit above
            the scale (the profile next to it names the quantity).
        lower: the lower end of the scale of the row; `None` is the smallest
            value of the row.
        measured: optional data instead of the simulated zones, the values of
            the three bands of a column (the periportal third, the middle
            one, the pericentral third; a NaN for a third without a value,
            which `draw_lobule` draws in its grey); the profile still shows the
            simulated zones.
        extra: optional drawing into the axes of the profile, by column.
    """

    label: str
    unit: str
    cmap: str
    selections: tuple[str, ...]
    source_unit: str | None = None
    transform: Callable[[np.ndarray], np.ndarray] = field(default=lambda v: v)
    map_label: str | None = None
    lower: float | None = None
    measured: Callable[[Column], np.ndarray] | None = None
    extra: Callable[[ChartPlot, Column], None] | None = None

    def profile(self, column: Column) -> Band:
        """Get the values of the zones in a column, the median and band of a run."""
        band = zone_band(
            column.result,
            self.selections,
            column.hours,
            self.source_unit or self.unit,
            run=column.run,
            time_unit="hr",
        )
        return Band(
            self.transform(band.median),
            None if band.lower is None else self.transform(band.lower),
            None if band.upper is None else self.transform(band.upper),
        )

    def map_values(self, column: Column) -> np.ndarray:
        """Get the values the map of a column hands to `draw_lobule`.

        The measured bands where the row has them, the zones of the simulation
        otherwise (zone 1, periportal, first).
        """
        if self.measured is not None:
            return self.measured(column)
        return self.profile(column).median

    def axis_label(self) -> str:
        """Get the label of the axis of the row."""
        return (
            self.label
            if self.unit == "dimensionless"
            else f"{self.label} [{self.unit}]"
        )


def lobulus_figure(
    columns: Sequence[Column],
    rows: Sequence[Row],
    title: str,
    profile_legend: Sequence[tuple[str, str, LineType]] = (),
) -> Chart:
    """Get the maps of the zones on the lobulus, with the profiles along the sinusoid.

    A map is drawn by the renderer of the lobule of pkpdsim
    (`pkpdsim.zonation.figures.draw_lobule`), one band per zone (three bands of
    the thirds for a measured row) and the anatomy of the lobulus, on the axes
    of `lobule_axes` at the aspect of its panel (`panel_aspects`), and the
    colour scale of a row is one colour bar right of the maps of the row. The
    legend of the profiles is right of the profile of the first row.

    Args:
        columns: the conditions, a column of maps per condition.
        rows: the quantities, a row per quantity.
        title: the title of the figure.
        profile_legend: the entries of the legend of the profiles, by label,
            colour and line style; empty uses the labels of the columns.
    """
    n = len(columns)
    positions = np.asarray(zone_positions(len(rows[0].selections)))
    scales: list[ColorScale] = []
    for row in rows:
        maps = [row.map_values(c) for c in columns]
        finite = [m[np.isfinite(m)] for m in maps]
        lower = float(min(v.min() for v in finite)) if row.lower is None else row.lower
        upper = float(max(v.max() for v in finite))
        scales.append(
            ColorScale(lower, max(upper, lower + 1e-9), name=row.cmap.lower())
        )
    entries = profile_legend or [(c.label, c.color, c.style) for c in columns]

    def build(aspects: dict[str, float] | None) -> Chart:
        """Build the figure for the aspects of the panels of its maps."""
        chart = Chart(
            72.0 * (2.2 * n + 4.0),
            72.0 * (2.75 * len(rows) + 1.0),
            title=title + band_text(columns[0].run),
            rows=len(rows),
            columns=_MAP_COLUMNS * n + _PROFILE_COLUMNS,
            wspace=0.1,
            hspace=0.35,
            fonts=_FONTS,
            legend_position="outside",
        )
        for i, (row, scale) in enumerate(zip(rows, scales, strict=True)):
            for j, column in enumerate(columns):
                labels = i == 0 and j == 0
                plot_id = f"p{len(chart.plots)}"
                x, y = lobule_axes(
                    None if aspects is None else aspects[plot_id], labels=labels
                )
                plot = chart.plot(
                    i,
                    _MAP_COLUMNS * j,
                    column_span=_MAP_COLUMNS,
                    title=column.label if i == 0 else None,
                    x=replace(x, line_visible=False),
                    y=replace(y, line_visible=False),
                    legend=False,
                )
                draw_lobule(
                    plot,
                    row.map_values(column),
                    scale=scale,
                    thirds=row.measured is None,
                    anatomy=True,
                    labels=labels,
                    points=POINTS,
                )
                if j == n - 1:
                    label = row.map_label
                    if label is None and row.unit != "dimensionless":
                        label = row.unit
                    colorbar(plot, scale, label)
            plot = chart.plot(
                i,
                _MAP_COLUMNS * n,
                column_span=_PROFILE_COLUMNS,
                # the label of the engine, which names the ends of the axis
                x=ChartAxis(label=POSITION, min=0.0, max=1.0),
                y=ChartAxis(label=row.axis_label()),
                legend=i == 0,
                legend_loc="upper left",
            )
            for column in columns:
                band = row.profile(column)
                fill_band(plot, positions, band, column.color)
                plot.curve(
                    positions,
                    band.median,
                    color=column.color,
                    line=column.style,
                    width=1.8,
                )
                if row.extra is not None:
                    row.extra(plot, column)
            if i == 0:
                for text, color, style in entries:
                    plot.curve(
                        [np.nan],
                        [np.nan],
                        color=color,
                        line=style,
                        width=1.8,
                        label=text,
                    )
        return chart

    return build(panel_aspects(build(None)))
