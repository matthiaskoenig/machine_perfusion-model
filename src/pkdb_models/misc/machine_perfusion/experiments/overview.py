"""The overview of the model: the circuit, the lobulus, the cells and the study.

The figure is written with the figures of the flow study (`FlowRate`) so that
it is in the report of the simulation experiments: the circuit of the rat liver
in the machine, the liver as a chain of zones and its mapping on the hexagon of
the lobulus, a band per zone (`pkpdsim.zonation.figures.draw_lobule`), the
processes of the cells of a zone (from the definition of the model) and the
groups of the study in the colours of the manuscript. It is a chart of sbmlsim:
the panels of the schematic are plots of the unit square without axes, its
boxes polygons, its arrows lines ending in an arrow with a filled head.
"""

import textwrap
from dataclasses import dataclass, replace
from typing import Literal

import numpy as np
from pkpdsim.perfusion.figure import process_groups
from pkpdsim.zonation.figures import ColorScale, draw_lobule, lobule_axes
from sbmlsim.engine import import_core
from sbmlsim.plot.chart import Chart, ChartAxis, ChartPlot, LineType

from pkdb_models.misc.machine_perfusion.experiments.lobulus import zone_positions
from pkdb_models.misc.machine_perfusion.experiments.palette import (
    DONOR_CONTROL,
    DONOR_FEMALE,
    DONOR_OLD,
    FLOW_1,
    FLOW_2,
    FLOW_3,
    FLOW_3_MC1,
    FLOW_3_MC2,
)
from pkdb_models.misc.machine_perfusion.models.definition import (
    DEFINITION,
    MEDIUM_CHANGE_VOLUME,
    PERFUSATE_VOLUME,
    TEMPERATURE,
    ZONES,
)

__all__ = ["model_overview_figure"]

_FLOW = "#6b7280"
_BILE = "#2e7d32"
_LIVER = "#9a4f37"
_INJURY = "#7b2d8b"
_EDGE = "#4d4d4d"
_CARDS: tuple[tuple[str, str, str], ...] = (
    ("TRA", "Transport", "#1a7f37"),
    ("MET", "Metabolism", "#3b5bdb"),
    ("ROS", "Redox", "#c2255c"),
    ("NEC", "Necrosis and release", "#c92a2a"),
)

_SIZE = (13.0 * 72.0, 9.0 * 72.0)
"""The size of the figure in pixels."""
_ROWS = 8
"""The rows of the grid: the schematics above take 6, the groups below 2."""
_COLUMNS = 13
"""The columns of the grid: the circuit takes 5, the zones and the cells 4 each."""
_ROUNDING = 0.02
"""The radius of the corners of a box, in units of its panel."""
_CELLS_BOTTOM = -0.36
"""The lower end of the panel of the cells, which holds its last line."""
_HEAD = (5.2, 2.6)
"""The length and the half width of the head of an arrow in pixels, those of
matplotlib's `-|>` of `mutation_scale=13`."""
_JOINT = 4.0
"""The pixels a line of an arrow of several segments runs into the arrow of its
last segment, over the shrunk tail of that arrow."""
_HIDDEN = ChartAxis(
    min=0.0,
    max=1.0,
    label_visible=False,
    ticks_visible=False,
    tick_marks_visible=False,
    line_visible=False,
)
"""The axes of a panel of the schematic, the unit square without lines."""

type _Anchor = Literal["start", "middle", "end"]


@dataclass(frozen=True)
class _Panel:
    """A panel of the schematic: its plot and its size in pixels."""

    plot: ChartPlot
    width: float
    height: float

    def text(
        self,
        x: float,
        y: float,
        text: str,
        size: float,
        *,
        anchor: _Anchor = "start",
        va: Literal["baseline", "top"] = "baseline",
        color: str = "#000000",
        bold: bool = False,
    ) -> None:
        """Write a text whose position is its baseline or its top (`va`)."""
        self.plot.text(
            x,
            y,
            text,
            anchor=anchor,
            baseline=va,
            size=size,
            weight="bold" if bold else "normal",
            color=color,
        )

    def box(
        self, x: float, y: float, w: float, h: float, fill: str, edge: str, lw: float
    ) -> None:
        """Draw a box with rounded corners."""
        r = _ROUNDING
        arc = np.linspace(0.0, 0.5 * np.pi, 6)
        corners = (
            (x + w - r, y + h - r, 0.0),
            (x + r, y + h - r, 0.5 * np.pi),
            (x + r, y + r, np.pi),
            (x + w - r, y + r, 1.5 * np.pi),
        )
        ring = [
            (cx + r * np.cos(start + a), cy + r * np.sin(start + a))
            for cx, cy, start in corners
            for a in arc
        ]
        self.plot.polygon([ring], color=edge, fill=fill, fill_opacity=1.0, width=lw)

    def rectangle(
        self, x: float, y: float, w: float, h: float, fill: str, lw: float
    ) -> None:
        """Draw a rectangle with a grey edge."""
        ring = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
        self.plot.polygon([ring], color=_EDGE, fill=fill, fill_opacity=1.0, width=lw)

    def arrow(
        self,
        points: list[tuple[float, float]],
        color: str = _FLOW,
        lw: float = 2.2,
        line: LineType = "solid",
        both: bool = False,
    ) -> None:
        """Draw an arrow along points with a filled head at the end (and the start).

        A head is the arrow of the last segment of the path (with `both` also of
        the first), whose head is `_HEAD` pixels long and wide; a line runs along
        the inner segments and `_JOINT` pixels into the arrows, over the tails
        which the renderer shrinks as matplotlib's `annotate`. An arrow with two
        heads along a single segment is the two arrows of its halves.
        """
        path = [(float(x), float(y)) for x, y in points]
        if both and len(path) == 2:
            path.insert(
                1, ((path[0][0] + path[1][0]) / 2, (path[0][1] + path[1][1]) / 2)
            )
            ends = [(path[1], path[2]), (path[1], path[0])]
        else:
            ends = [(path[-2], path[-1])] + ([(path[1], path[0])] if both else [])
        for tail, head in ends:
            self.plot.arrow(
                *head,
                *tail,
                head_length=_HEAD[0],
                head_width=2 * _HEAD[1],
                color=color,
                width=lw,
                line=line,
            )
        inner = path[1:-1] if both else path[:-1]
        if len(inner) < 2:
            return

        def into(a: tuple[float, float], b: tuple[float, float]) -> tuple[float, float]:
            """The point `_JOINT` pixels from a towards b."""
            d = np.array([(b[0] - a[0]) * self.width, (b[1] - a[1]) * self.height])
            step = _JOINT * d / np.linalg.norm(d)
            return a[0] + step[0] / self.width, a[1] + step[1] / self.height

        rest = [*inner, into(path[-2], path[-1])]
        if both:
            rest.insert(0, into(path[1], path[0]))
        xs, ys = zip(*rest, strict=True)
        self.plot.curve(xs, ys, color=color, width=lw, line=line)


def _circuit(panel: _Panel) -> None:
    """Draw the circuit of the machine perfusion."""
    boxes = (
        (
            "Reservoir",
            f"{PERFUSATE_VOLUME.value:g} ml perfusate",
            0.03,
            0.08,
            "#dbe7f3",
        ),
        ("Pump", "1 to 3 ml/min/g liver", 0.03, 0.42, "#eceff3"),
        ("Oxygenator", "95 % O₂, 5 % CO₂", 0.03, 0.74, "#eceff3"),
    )
    for name, text, x, y, color in boxes:
        panel.box(x, y, 0.34, 0.2, fill=color, edge=_EDGE, lw=1.0)
        panel.text(x + 0.17, y + 0.13, name, 11, anchor="middle", bold=True)
        panel.text(x + 0.17, y + 0.05, text, 9, anchor="middle")
    panel.box(0.58, 0.42, 0.37, 0.28, fill=_LIVER, edge="#404040", lw=1.0)
    panel.text(0.765, 0.60, "Liver", 12, anchor="middle", color="#ffffff", bold=True)
    panel.text(
        0.765,
        0.50,
        f"{ZONES} zones,\nperiportal to pericentral",
        8.5,
        anchor="middle",
        color="#ffffff",
    )
    panel.box(0.72, 0.05, 0.23, 0.14, fill="#e6f2e6", edge=_BILE, lw=1.2)
    panel.text(0.835, 0.105, "Bile (hourly)", 10, anchor="middle")
    panel.arrow([(0.20, 0.28), (0.20, 0.42)])
    panel.arrow([(0.20, 0.62), (0.20, 0.74)])
    # oxygenator to the portal vein and back from the hepatic vein
    panel.arrow([(0.37, 0.87), (0.68, 0.87), (0.68, 0.70)])
    panel.text(0.55, 0.89, "Portal vein", 9, color=_FLOW)
    panel.arrow([(0.63, 0.42), (0.63, 0.18), (0.37, 0.18)])
    panel.text(0.40, 0.21, "Hepatic vein", 9, color=_FLOW)
    panel.arrow([(0.835, 0.42), (0.835, 0.19)], color=_BILE)
    panel.arrow([(0.13, 0.0), (0.13, 0.08)], lw=1.6, line="dashed", both=True)
    panel.text(
        0.17, 0.01, f"Medium change: {MEDIUM_CHANGE_VOLUME.value:g} ml", 9, color=_FLOW
    )
    panel.text(0.58, 0.97, f"{TEMPERATURE.value:g} °C", 10, anchor="middle")


def _zones(panel: _Panel, scale: ColorScale) -> None:
    """Draw the zones of the liver along the sinusoid, mapped on the lobulus below."""
    positions = zone_positions(ZONES)
    width = 0.8 / ZONES
    x0 = 0.1
    for k, colour in enumerate(scale.colors(positions)):
        panel.rectangle(x0 + k * width, 0.58, width, 0.24, fill=str(colour), lw=0.6)
    panel.text(x0, 0.895, "Periportal", 9)
    panel.text(x0 + 0.8, 0.895, "Pericentral", 9, anchor="end")
    panel.text(x0 + 0.4, 0.40, f"{ZONES} zones along the sinusoid", 9, anchor="middle")
    panel.arrow([(x0 + 0.4, 0.30), (x0 + 0.4, 0.0)], lw=1.2)


def _cells(panel: _Panel) -> None:
    """Draw the processes of the cells of a zone of the definition."""
    groups = process_groups(DEFINITION)
    released = sorted({name.split(" ")[0] for _, name in groups["NEC"]})
    y = 0.95
    for code, title, color in _CARDS:
        panel.text(0.0, y, title, 11, va="top", color=color, bold=True)
        names = (
            [f"Necrosis of the cells, release of {', '.join(released)}"]
            if code == "NEC"
            else [name for _, name in groups[code]]
        )
        y -= 0.015
        for text in textwrap.wrap(", ".join(names), width=46):
            y -= 0.055
            panel.text(0.02, y, text, 9.5, va="top")
        y -= 0.085
    panel.text(0.0, y, "Bile", 11, va="top", color=_BILE, bold=True)
    y -= 0.07
    panel.text(0.02, y, "Secretion by the hepatocytes of every zone", 9.5, va="top")
    y -= 0.09
    panel.text(0.0, y, "Reperfusion injury", 11, va="top", color=_INJURY, bold=True)
    for line in (
        "Hypoxic and dying cells release a signal into the",
        "perfusate, which recirculates to every zone",
        "Signal x oxygen gradient: ROS, loss of nuclear HMGB1",
        "and necrosis",
    ):
        y -= 0.055
        panel.text(0.02, y, line, 9.5, va="top")


def _study(panel: _Panel) -> None:
    """Draw the groups of the study in the colours of the manuscript."""
    rows = (
        (
            "Flow (ml/min/g) and medium changes",
            (
                (FLOW_1, "1"),
                (FLOW_2, "2"),
                (FLOW_3, "3"),
                (FLOW_3_MC1, "3 + MC"),
                (FLOW_3_MC2, "3 + 2 MC"),
            ),
        ),
        (
            "Donors at 3 ml/min/g + MC",
            (
                (DONOR_CONTROL, "Young male (control)"),
                (DONOR_FEMALE, "Young female"),
                (DONOR_OLD, "Old male"),
            ),
        ),
    )
    y = 0.82
    for title, entries in rows:
        panel.text(0.0, y, title, 11, bold=True)
        x = 0.0
        y -= 0.28
        for color, text in entries:
            panel.rectangle(x, y, 0.05, 0.16, fill=color, lw=1.0)
            panel.text(x + 0.06, y + 0.04, text, 9.5)
            x += 0.09 + 0.011 * len(text)
        y -= 0.22


def model_overview_figure() -> Chart:
    """Get the overview of the model.

    The chart is built twice: the first build measures the panels, for whose
    sizes the texts, the heads of the arrows and the aspect of the lobule are
    drawn.
    """
    scale = ColorScale(0.0, 1.0, name="ylorrd")

    def build(rects: dict[str, tuple[float, float]] | None) -> Chart:
        """Build the chart for the sizes of its panels in pixels."""
        chart = Chart(
            *_SIZE,
            title="Model of the rat liver in a normothermic machine perfusion",
            rows=_ROWS,
            columns=_COLUMNS,
            wspace=0.15,
            hspace=0.5,
            fonts={"title": 15, "title_weight": "bold", "plot_title": 13, "label": 9},
        )

        def panel(
            title: str,
            row: int,
            column: int,
            rows: int,
            columns: int,
            bottom: float = 0.0,
        ) -> _Panel:
            """Add a panel of the schematic at a cell of the grid.

            The unit square of the panel reaches down to `bottom`.
            """
            plot = chart.plot(
                row,
                column,
                row_span=rows,
                column_span=columns,
                title=title,
                x=_HIDDEN,
                y=replace(_HIDDEN, min=bottom),
                legend=False,
            )
            width, height = (100.0, 100.0) if rects is None else rects[plot.id]
            # the height of the unit of y in pixels
            return _Panel(plot, width, height / (1.0 - bottom))

        _circuit(panel("A  Circuit", 0, 0, 6, 5))
        _zones(panel("B  Zones and lobulus", 0, 5, 2, 4), scale)
        plot_id = f"p{len(chart.plots)}"
        aspect = None if rects is None else rects[plot_id][0] / rects[plot_id][1]
        x, y = lobule_axes(
            aspect, label="Zones mapped on the bands of the lobulus", labels=True
        )
        lobule = chart.plot(
            2,
            5,
            row_span=4,
            column_span=4,
            x=replace(x, line_visible=False),
            y=replace(y, line_visible=False),
            legend=False,
        )
        draw_lobule(
            lobule,
            zone_positions(ZONES),
            scale=scale,
            thirds=True,
            anatomy=True,
            labels=True,
        )
        # the lines of the cells run below the square, as in the matplotlib figure
        _cells(panel("C  Cells of a zone", 0, 9, 6, 4, bottom=_CELLS_BOTTOM))
        _study(panel("D  Groups simulated", 6, 0, 2, _COLUMNS))
        return chart

    geometry = import_core().figure_geometry(build(None).to_json())
    rects = {
        str(plot["id"]): (float(plot["rect"]["width"]), float(plot["rect"]["height"]))
        for plot in geometry["plots"]
    }
    return build(rects)
