"""The app of the machine perfusion model: its pages, scenarios, scans and figures.

The page `explorer` answers what a perfusion does to the liver and its
perfusate over the 6 h of the protocol, and how a setting of the circuit or of
the donor changes it: every readout of the model in one grid of small panels,
the lobule map of the zones next to them, and the technical drawing of the
circuit as the control panel, without study data, so a reader explores the
model over the whole range of its knobs and scans a setting at its key values.
The page `study` answers how the model compares with the study at its
conditions: the small panels of the readouts with study data, each with the
group mean and SD of the condition of the scenario. The page `data` answers
how the model compares with all data: every figure of the experiments of the
study and of the literature (`FlowRate`, `DonorGroups`, `OxygenUptake`), each
simulation against its study data, simulated in the page as a live figure of
sbmlsim. The composed charts of the experiments are no live figures: the
overview of the model is the information figure of the app, and the lobule map
of the explorer is the interactive form of the zones and the lobulus.

The model object takes the app by reference (`app=".app:APP"` of `MODEL`,
resolved where the app is needed, `MODEL.load_app()`), so the package builds no
app at its import. The app is built on `panels.py`, which the factory writes
into the flat SBML of the model: the panels, the map and the live figures the
pages name, the setup drawing of the definition with its knobs (`SETUP`, the
figure of the app) and the conditions of the experiments, the scenarios of the
explorer and the study page.

A panel declares at most sixteen knobs (`sbmlsim.panel.MAX_KNOBS`), and the
explorer and the study page have nine: the knobs of the drawing and of the
model (`panels.py`).

The scenarios are the conditions of the experiments (`panels.CONDITIONS`): the
five groups of the flow study and the four donors, labelled by the legend text
of their experiment. A scenario sets every knob of the page, so switching from
a donor to a group sets the donor back to the young male of the fit.

The explorer scans every main setting of the perfusion, one at a time, every
panel and the zone curves a curve per value: the flow per g, the temperature
(below about 20 °C an extrapolation of the model, `panels.RANGES`), the pO2 of
the inflow, the oxygen carrier and the warm ischemia time at their key values
(`panels.KEY_VALUES`, named stops of their knobs), and the protocols of the
medium changes, the choices of their knob.

The information figure is the overview of the model (`experiments/overview.py`),
which the factory writes next to the model (`INFORMATION_FIGURE`).
"""

from typing import Final

from pkpdsim.perfusion.setup import FLOW_PER_G
from sbmlsim.panel import App, AppPage, PageScan, Scenario

from pkdb_models.misc.machine_perfusion import (
    MACHINE_PERFUSION_PATH,
    MODEL_BASE_PATH,
    RELEASE,
    RELEASE_YEAR,
)
from pkdb_models.misc.machine_perfusion.models.definition import DEFINITION
from pkdb_models.misc.machine_perfusion.panels import (
    CARRIER,
    CONDITIONS,
    EXPLORER_PANELS,
    FIGURES,
    INFLOW_PO2,
    KEY_VALUES,
    MAPS,
    MEDIUM,
    SETUP,
    STUDY_PANELS,
    TEMPERATURE,
    WARM_ISCHEMIA,
)

__all__ = [
    "APP",
    "DATA",
    "EXPLORER",
    "INFORMATION_FIGURE",
    "PAGES",
    "PANEL_IDS",
    "SCANS",
    "SCENARIOS",
    "STUDY",
    "STUDY_PANEL_IDS",
]

#: the overview of the model, which the factory writes next to the model, the
#: path below the folder of the package (the root of its project)
INFORMATION_FIGURE: Final = (
    (MODEL_BASE_PATH / f"{DEFINITION.sid}_overview.svg")
    .relative_to(MACHINE_PERFUSION_PATH)
    .as_posix()
)

#: the scenarios of the page, the conditions of the experiments
SCENARIOS: Final = tuple(
    Scenario(id=c.id, label=c.label, values=c.state) for c in CONDITIONS
)

#: the scans of the explorer, see the module; the scan of the medium changes
#: runs the choices of its knob, its protocols
SCANS: Final = (
    *(
        PageScan(knob=knob, values=KEY_VALUES[knob])
        for knob in (FLOW_PER_G, TEMPERATURE, INFLOW_PO2, CARRIER)
    ),
    PageScan(knob=MEDIUM),
    PageScan(knob=WARM_ISCHEMIA, values=KEY_VALUES[WARM_ISCHEMIA]),
)

#: the ids of the small panels of the readouts of the explorer, in the order of
#: the grid
PANEL_IDS: Final[tuple[str, ...]] = tuple(EXPLORER_PANELS)

#: the ids of the small panels of the study page, in the order of the grid
STUDY_PANEL_IDS: Final[tuple[str, ...]] = tuple(STUDY_PANELS)

#: the explorer: the readouts and the map under the drawing, the scenarios and
#: the scans, without study data
EXPLORER: Final = AppPage(
    id="explorer",
    title="Explorer",
    panels=(*PANEL_IDS, *MAPS),
    scenarios=SCENARIOS,
    size="small",
    figure=True,
    shown=(*PANEL_IDS, *MAPS),
    scan=SCANS,
)

#: the study page: the readouts with study data under the drawing and the
#: scenarios, the data of the condition of a scenario
STUDY: Final = AppPage(
    id="study",
    title="Study",
    panels=STUDY_PANEL_IDS,
    scenarios=SCENARIOS,
    size="small",
    figure=True,
    shown=STUDY_PANEL_IDS,
)

#: the data page: the live figures of the experiments against their data, of
#: the regular size, since a figure of the study has two to twelve plots, which
#: a column of the small size does not hold
DATA: Final = AppPage(id="data", title="Data", panels=tuple(FIGURES))

#: the pages of the app
PAGES: Final[tuple[AppPage, ...]] = (EXPLORER, STUDY, DATA)

#: the app of the model: the explorer and the study page under the setup
#: drawing of the circuit, whose regions open the knobs, and the data page. The panels, the
#: map and the live figures (`panels.py`) live in the SBML of the model, which
#: the factory writes them into, so the model passes no `panels`: they would
#: win over the annotation
APP: Final = App(
    title="Machine perfusion",
    subtitle="Rat liver in normothermic machine perfusion",
    pages=PAGES,
    figure=SETUP.figure,
    information_figure=INFORMATION_FIGURE,
    citation=RELEASE.citation(RELEASE_YEAR, markdown=False),
    doi=RELEASE.doi,
    # the licenses of the parts of the release (`Project.default_app_licenses`),
    # which the factory checks against the data license of the release
    licenses=RELEASE.app_licenses,
)
