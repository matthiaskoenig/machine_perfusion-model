"""The panels, the lobule map and the live figures of the machine perfusion app.

The parts of the app (`app.py`) which simulate, declared as data, which the
factory writes into the flat SBML of the model (`models/factory.py`): the small
panels of the readouts and the lobule map of the page `explorer`, the small
panels of the readouts with their study data of the page `study`, the live
figures of the page `data`, the conditions of the experiments they are drawn
at and the knobs they share, from the setup drawing of the definition. The
module imports the definition and the experiments, so the package does not
import it: the model object takes the app by reference (`app=".app:APP"`),
which `app.py` builds on this module.

The knobs are those of the drawing of the definition and its flat model
(`SETUP`, `pkpdsim.perfusion.drawing.setup_figure`, the knobs of its regions
with their targets, units and ranges) and the knobs of the model at the
reservoir, the oxygenator and the liver (`MODEL_KNOBS`, appended to the knobs
of their region), each at the conditions (`page_knobs`, which sets the default
of every knob, so no default of the drawing, read from the flat model of the
previous run of the factory, reaches the page). The factory writes the same
drawing next to the model for the archive (`<sid>_setup.svg`,
`<sid>_setup.json`), which a test checks. A region of the drawing opens its
knobs and prints the value of one of them beside its part:

- `pump`: the flow per g of liver, 0 to 5 ml/min/g (the range of the drawing,
  above the 1 to 3 ml/min/g of the study), from which the pump flow `Q_pump` is
  computed with the liver weight (`SETUP.derived`); stops at the 1, 2 and
  3 ml/min/g of the groups;
- `heat_exchanger`: the temperature `T`, 1 °C (a cold storage on ice) to the
  37 °C of the study, from a hypothermic to a normothermic perfusion (the page
  narrows the 4 to 40 °C of the drawing, `RANGES`); the temperature dependence
  was fitted near the body temperature, so below about 20 °C the model
  extrapolates, which the page notes beneath the drawing (`EXTRAPOLATION`);
- `reservoir`: the perfusate volume `V_res`, 40 to 1000 ml (480 ml in the
  study), and the medium changes, a protocol of none, one change at 3 h (+MC) or
  changes at 2 h and 4 h (+2MC), each replacing the fraction of the reservoir of
  the study (`MEDIUM_CHANGE_FRACTION`, 250 of 480 ml) by fresh perfusate as the
  experiments do (`pkpdsim.perfusion.medium_change`): changes of a formula of the
  state (`PanelChange.formula`) which belong to the choice of their protocol
  (`PanelChange.at`), since a knob sets a number and not the number and the
  times of changes;
- `oxygenator`: the pO2 of the inflow `pO2_target`, 0 to 95 kPa (50 kPa in the
  study, carbogen at most 95 kPa), and the oxygen carrier, the heme of the
  perfusate `Hb_T`, 0 to 10 mM: the study and the model are free of a carrier
  (0 mM, the default and a stop), the perfusions of the literature with
  erythrocytes or Oxyglobin (`experiments/oxygen_uptake.py`) carry 1.4 mM
  (Nösser 2020, a hematocrit of 6.7 %) to 3.6 mM (Tolboom 2009, 17.8 %), and
  the range reaches above the about 9 mM of whole blood, the range of the
  carrier knob of the live figures;
- `liver`: the liver weight `M_li`, 3 to 20 g (the range of the drawing, which
  holds the 8.5 to 20 g of the medians of the groups and donors), the warm
  ischemia time `WIT`, 0 to 90 min (the means of the groups and donors are 21 to
  36 min; the range reaches three times the ischemia of the study, and every
  value of it simulates), and the donor: the young male of the fitted model,
  the young female and the old male, whose factors on the bile secretion
  (`f_bile_donor`) and on the rate of the necrosis (`f_nec_donor`), parameters
  of the model, are those of `experiments/donors.py:DONORS`, computed from the
  donor knob (`PanelSimulation.derived`); the fitted constants stay free for the
  draws of the fit, which the panels draw as bands.

The donor is one choice knob of its two factors, the donor (sex and age) of the
design of the app. Every range knob has named stops at the values of the
conditions (which a series of study data names in its `at`) and starts at the
condition `q3_mc1`, the optimized protocol of the study (3 ml/min/g with a
medium change at 3 h), so the study page opens on study data.

The conditions are those of the experiments: the five groups of the flow study
(`experiments/flow_rate.py:GROUPS`, the median liver weight and the mean warm
ischemia time of their animals, `FlowRate.liver_weights` and
`FlowRate.warm_ischemia`) and the four donors (`experiments/donors.py:DONORS`
at 3 ml/min/g with the change at 3 h, `DonorGroups.liver_weight` and
`DonorGroups.warm_ischemia`), labelled by the legend text of their experiment;
they are the scenarios of the explorer and the study page. The study data of a
condition (the group mean and SD of `data/FlowRateNMP`, the rows of the animals
have no mean and are no points) are drawn only at its state, on the study page.

The explorer draws the model alone, every readout without study data
(`EXPLORER_PANELS`), so a reader explores the whole range of the knobs and the scans of
the page; the study page draws the same readouts with the study data of every
condition (`STUDY_PANELS`, `study_<readout>`, the readouts with data); `PANELS`
are both. Every
panel of the readouts and the lobule map share the knobs of the pages and one
simulation: the 6 h of the protocol, the pump flow of the drawing, the
factors of the donor (`f_bile_donor`, `f_nec_donor` of the model) and the medium
changes of every protocol (`medium_change` of the definition), each of its
choice of the knob.

Every readout draws the band of the adopted fit (`UNCERTAINTY`): the draws of
the fitted parameters, which the SBML carries with their distributions, as in
the hctz app. The donor sets factors on the fitted constants and not their
values, so the fitted constants are drawn for every donor. The lobule map draws
no band.

The readouts are those the experiments compare with data, in their units: the
outflow ALT, AST and LDH (μkat/l), potassium, glucose, lactate and bicarbonate
(mM) and pH, the pO2 of the inflow (the data) and of the outflow, the oxygen
uptake per g (μmol/min/g), the cumulative bile per g (μl/g), and the dead cells
and the positive area of the nuclear HMGB1 of the periportal and the
pericentral thirds (%, the living fraction by `DEAD_PERCENT` and the fraction
of the area by `AREA_PERCENT`). The oxygen uptake and the bile have no study
data on the study page: the experiments derive theirs (the oxygen the inflow
delivers, the bile of the hours summed per animal), which a series of the
tables does not express; the data page draws them with the live figures.
Lactate was not measured.

The map is the lobule of `pkpdsim.zonation.maps.lobule_map_panel` with the rows
of the lobulus figure of the study (`FlowRate.charts()["lobulus"]`): the pO2 of
the sinusoid, the ATP of the cells, the damage signal, the dead cells and the
positive area of the nuclear HMGB1 of every zone, by the same conversions; a
click on a zone draws its time courses.

The live figures of the page `data` answer how the model compares with the
data: every figure of the figure model of the experiments of the flow study
(`FlowRate`, 13), of the donors (`DonorGroups`, 1) and of the literature
(`OxygenUptake`, 5), each simulation against its study data, declared by
reference (`sbmlsim.panel.ExperimentFigure`: the experiment and the key of its
figure) and derived where the app is built, from a run of the experiment
(`sbmlsim.live`), in the order of the page. A live figure draws the output of
its experiment (no grid of `points`), so at the defaults of its knobs it is the
static figure, to the bit.

A knob of a live figure sets its target in every simulation of the figure and
reproduces the experiment at its default, so it is a value every group of the
figure shares, at the value of the experiment; `sbmlsim.live.live_figures`
refuses every other (`tests/test_machine_perfusion.py`,
`REFUSED_KNOBS`). The candidates were the temperature, the perfusate volume, the
pO2 of the inflow, the oxygen carrier (`Hb_T`, the heme of the perfusate) and
the warm ischemia time. The factors of the donor are no knob of a figure: the
donor of the explorer sets them (`TODO.md`, App). The knobs of each figure:

- the figures of the flow study and of the donors share the temperature
  (37 °C), the perfusate volume (480 ml), the pO2 of the inflow (50 kPa) and
  the oxygen carrier (none), the values of the study, as knobs of the page
  (`STUDY_KNOBS`); the warm ischemia time, the liver weight and the flow (the
  pump flow) are values of the groups and the donors, each its own, so they
  are refused; the portal vein pressure is data alone and has no knob;
- the figures of the literature are perfusions of other values, so each has
  knobs of its own at the values of its groups, named by the figure
  (`OxygenUptake_<figure>_<kind>`): the uptake with erythrocytes
  (Izamis 2013, Claussen 2020) the volume, the pO2 and the carrier, not the
  warm ischemia time (fresh and 1 h) or the temperature (37 and 37.5 °C);
  Dondossola 2019 the volume, the warm ischemia time and the temperature, not
  the pO2 or the carrier (the arms with and without erythrocytes); Dondossola
  2024 (Oxyglobin) the volume, the pO2, the carrier, the warm ischemia time and
  the temperature; Tolboom 2009 the volume, the pO2, the carrier and the
  temperature (37.5 °C), not the warm ischemia time;
  Nösser 2020 the pO2 and the warm ischemia time, not the volume, the carrier
  or the temperature (its four set-ups).

The knob of the temperature is in °C, which a live figure converts into the
unit of the model with its offset (sbmlsim 0.64), as a panel does.
"""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Final

from pkpdsim.perfusion import SetupBindings, ids, medium_change
from pkpdsim.perfusion.drawing import setup_figure
from pkpdsim.perfusion.setup import FLOW_PER_G, SetupFigure
from pkpdsim.zonation.maps import lobule_map_panel
from sbmlsim import Q
from sbmlsim.panel import (
    Choice,
    ColorScaleSpec,
    ExperimentFigure,
    Knob,
    LinearConversion,
    MapPanel,
    MapReadout,
    Panel,
    PanelChange,
    PanelCurve,
    PanelData,
    PanelSimulation,
    PanelUncertainty,
)

from pkdb_models.misc.machine_perfusion import MODEL_PATH
from pkdb_models.misc.machine_perfusion.experiments.donors import (
    DONORS as DONOR_GROUPS,
)
from pkdb_models.misc.machine_perfusion.experiments.flow_rate import HMGB1_PERCENT
from pkdb_models.misc.machine_perfusion.experiments.oxygen_uptake import (
    ARMS,
    ARMS_CARRIER,
    TUBING,
)
from pkdb_models.misc.machine_perfusion.models.definition import (
    DEFINITION,
    MEDIUM_CHANGE_FRACTION,
    ZONES,
)
from pkdb_models.misc.machine_perfusion.models.reperfusion import (
    BILE_DONOR,
    DAMP,
    HMGB1,
    HMGB1_AREA,
    NECROSIS_DONOR,
    VO2_PER_MASS,
)

__all__ = [
    "CARRIER",
    "CONDITIONS",
    "DONOR",
    "DONORS",
    "EXPLORER_PANELS",
    "EXTRAPOLATION",
    "FIGURES",
    "INFLOW_PO2",
    "KEY_VALUES",
    "KNOBS",
    "MAP",
    "MAPS",
    "MAP_SIMULATION",
    "MEDIUM",
    "MODEL_KNOBS",
    "PANELS",
    "PROTOCOLS",
    "RANGES",
    "READOUTS",
    "SETUP",
    "SETUP_BINDINGS",
    "SETUP_CREDIT",
    "SETUP_TITLE",
    "SIMULATION",
    "START",
    "STUDY_KNOBS",
    "STUDY_PANELS",
    "STUDY_PREFIX",
    "TEMPERATURE",
    "UNCERTAINTY",
    "VOLUME",
    "WARM_ISCHEMIA",
    "WEIGHT",
    "Condition",
    "page_knobs",
]

NBSP: Final = " "

#: the ids of the knobs of the drawing and of the model
TEMPERATURE: Final = "temperature"
VOLUME: Final = "perfusate_volume"
MEDIUM: Final = "medium_changes"
INFLOW_PO2: Final = "inflow_po2"
CARRIER: Final = "carrier"
WEIGHT: Final = "liver_weight"
WARM_ISCHEMIA: Final = "warm_ischemia"
DONOR: Final = "donor"

#: the id of the lobule map of the explorer
MAP: Final = "lobule"

#: the protocols of the medium changes: the value of the choice, its label and
#: the times of its changes (hr), the protocols of `MEDIUM_CHANGES` of the flow
#: study and `MEDIUM_CHANGE_HOURS` of the donors
PROTOCOLS: Final[tuple[tuple[float, str, tuple[float, ...]], ...]] = (
    (0.0, "none", ()),
    (1.0, f"at 3{NBSP}h", (3.0,)),
    (2.0, f"at 2 and 4{NBSP}h", (2.0, 4.0)),
)

#: the donors: the value of the choice, its label and the key of the donor of
#: `experiments/donors.py:DONORS` whose factors it sets; the first is the model
#: as it is fitted, both factors 1
DONORS: Final[tuple[tuple[float, str, str], ...]] = (
    (0.0, "young male", "young_male"),
    (1.0, "young female", "young_female"),
    (2.0, "old male", "old_male"),
)

#: the values of the study which no condition varies, the values of the model:
#: the temperature (°C), the perfusate volume (ml), the pO2 of the inflow (kPa)
#: and the heme of the perfusate (mM)
STUDY_TEMPERATURE: Final = 37.0
STUDY_VOLUME: Final = 480.0
STUDY_PO2: Final = 50.0
STUDY_CARRIER: Final = 0.0

#: the key values of the main settings, which the explorer scans (`app.SCANS`)
#: and every page names as stops of their knobs: the flow per g at the three
#: flows of the study and 4 ml/min/g; the temperature at 4 °C (hypothermic),
#: 10, 20 and 30 °C (subnormothermic) and the 37 °C of the study; the pO2 of the
#: inflow at 20 kPa, the 50 kPa of the study and 80 kPa, near the carbogen; the
#: oxygen carrier at none (the study), the 1.4 mM of Nösser 2020 and the 3.6 mM
#: of Tolboom 2009; the warm ischemia time at none, 15 min, the 30 min of the
#: study and 60 min. The medium changes, a choice knob, scan their protocols
KEY_VALUES: Final[Mapping[str, tuple[float, ...]]] = {
    FLOW_PER_G: (1.0, 2.0, 3.0, 4.0),
    TEMPERATURE: (4.0, 10.0, 20.0, 30.0, 37.0),
    INFLOW_PO2: (20.0, 50.0, 80.0),
    CARRIER: (0.0, 1.4, 3.6),
    WARM_ISCHEMIA: (0.0, 15.0, 30.0, 60.0),
}

#: the ranges of the knobs of the page which differ from those of the drawing:
#: the temperature from 1 °C, a cold storage on ice, to the 37 °C of the study
#: (the drawing has 4 to 40 °C). The temperature dependence of the model (the
#: Arrhenius factor of its rates, the diffusion and the solubility of oxygen)
#: was fitted near the body temperature, the study at 37 °C and the coldest
#: data the bile of Nösser 2020 at 21 °C, so below about 20 °C the model
#: extrapolates (`EXTRAPOLATION`, the note of the explorer)
RANGES: Final[Mapping[str, tuple[float, float]]] = {TEMPERATURE: (1.0, 37.0)}


@dataclass(frozen=True)
class Condition:
    """The condition of a simulation of an experiment, a scenario of the app.

    Attributes:
        id: the key of the simulation of its experiment, the id of the scenario.
        label: the legend text of its experiment.
        series: the label of its study data, at most 16 characters, so the label
            and the curve of a panel of two curves (`, pericentral`) read on a
            phone.
        data: the key of the condition in the labels of the tables.
        donor_table: whether its data are in the tables of the donors.
        flow: the flow per g of liver (ml/min/g).
        weight: the median liver weight of its animals (g).
        wit: the mean warm ischemia time of its animals (min).
        donor: the value of the donor knob.
        medium: the value of the knob of the medium changes.
    """

    id: str
    label: str
    series: str
    data: str
    donor_table: bool
    flow: float
    weight: float
    wit: float
    donor: float
    medium: float

    @property
    def state(self) -> dict[str, float]:
        """Get the value of every knob of the page at the condition."""
        return {
            FLOW_PER_G: self.flow,
            TEMPERATURE: STUDY_TEMPERATURE,
            VOLUME: STUDY_VOLUME,
            MEDIUM: self.medium,
            INFLOW_PO2: STUDY_PO2,
            CARRIER: STUDY_CARRIER,
            WEIGHT: self.weight,
            WARM_ISCHEMIA: self.wit,
            DONOR: self.donor,
        }


#: the conditions of the experiments, the groups of the flow study and the
#: donors, with the weights and the warm ischemia times of the tables of their
#: animals (`FlowRate.liver_weights`, `FlowRate.warm_ischemia`,
#: `DonorGroups.liver_weight`, `DonorGroups.warm_ischemia`, which a test checks)
CONDITIONS: Final[tuple[Condition, ...]] = (
    Condition(
        "q1", f"1{NBSP}ml/min/g", f"1{NBSP}ml/min/g", "flow1", False,
        1.0, 18.4, 31.666666666666668, 0.0, 0.0,
    ),
    Condition(
        "q2", f"2{NBSP}ml/min/g", f"2{NBSP}ml/min/g", "flow2", False,
        2.0, 15.2, 36.333333333333336, 0.0, 0.0,
    ),
    Condition(
        "q3", f"3{NBSP}ml/min/g", f"3{NBSP}ml/min/g", "flow3", False,
        3.0, 15.0, 33.0, 0.0, 0.0,
    ),
    Condition(
        "q3_mc1", f"3{NBSP}ml/min/g + MC", f"3{NBSP}ml/min/g + MC", "flow3_MC",
        False, 3.0, 10.0, 31.0, 0.0, 1.0,
    ),
    Condition(
        "q3_mc2", f"3{NBSP}ml/min/g + 2MC", f"3{NBSP}ml/min/g + 2MC", "flow3_2MC",
        False, 3.0, 8.5, 35.333333333333336, 0.0, 2.0,
    ),
    Condition(
        "young_male", "Young male (control)", "young male", "control",
        True, 3.0, 10.05, 29.5, 0.0, 1.0,
    ),
    Condition(
        "young_female", "Young female (scenario)", "young female",
        "female", True, 3.0, 8.5, 31.5, 1.0, 1.0,
    ),
    Condition(
        "old_male", "Old male (scenario)", "old male", "old", True,
        3.0, 20.0, 32.4, 2.0, 1.0,
    ),
    Condition(
        "short_wit", "Young male, short ischemia", "young male, sWIT",
        "swit", True, 3.0, 10.0, 21.166666666666668, 0.0, 1.0,
    ),
)  # fmt: skip

#: the condition the page starts at, the optimized protocol of the study
START: Final = "q3_mc1"


def _stops(values: Sequence[float], unit: str) -> tuple[Choice, ...]:
    """Get the named stops of a range knob at values, each once, ascending."""
    return tuple(
        Choice(label=f"{float(f'{value:.4g}'):g}{NBSP}{unit}", value=value)
        for value in sorted(set(values))
    )


def page_knobs(setup: SetupFigure) -> tuple[Knob, ...]:
    """Get the knobs of the page, the knobs of the drawing at the conditions.

    Every knob starts at the condition `START`, and every range knob gets the
    named stops of the conditions and of the key values (`KEY_VALUES`); a knob
    without stops keeps its declaration.
    A knob of `RANGES` takes its range instead of that of the drawing.
    """
    start = next(c for c in CONDITIONS if c.id == START).state
    stops = {
        FLOW_PER_G: _stops(
            [*(c.flow for c in CONDITIONS), *KEY_VALUES[FLOW_PER_G]], "ml/min/g"
        ),
        TEMPERATURE: _stops([STUDY_TEMPERATURE, *KEY_VALUES[TEMPERATURE]], "°C"),
        VOLUME: (Choice(label=f"480{NBSP}ml", value=STUDY_VOLUME),),
        INFLOW_PO2: _stops([STUDY_PO2, *KEY_VALUES[INFLOW_PO2]], "kPa"),
        CARRIER: (
            Choice(label=f"none, 0{NBSP}mM", value=STUDY_CARRIER),
            *_stops([v for v in KEY_VALUES[CARRIER] if v != STUDY_CARRIER], "mM"),
        ),
        WEIGHT: _stops([c.weight for c in CONDITIONS], "g"),
        WARM_ISCHEMIA: _stops(
            [*(c.wit for c in CONDITIONS), *KEY_VALUES[WARM_ISCHEMIA]], "min"
        ),
    }
    return tuple(
        Knob.model_validate(
            {
                **knob.model_dump(),
                **(
                    {"min": RANGES[knob.id][0], "max": RANGES[knob.id][1]}
                    if knob.id in RANGES
                    else {}
                ),
                "default": start[knob.id],
                "choices": stops.get(knob.id, knob.choices),
            }
        )
        for knob in setup.knobs
    )


#: the knobs of the model which the drawing opens next to its own, by the
#: region: the medium changes at the reservoir, the oxygen carrier at the
#: oxygenator, the warm ischemia time and the donor at the liver (see the module)
MODEL_KNOBS: Final[Mapping[str, tuple[Knob, ...]]] = {
    "reservoir": (
        Knob(
            id=MEDIUM,
            label="medium changes",
            kind="choice",
            choices=tuple(Choice(label=label, value=v) for v, label, _ in PROTOCOLS),
            default=0.0,
        ),
    ),
    "oxygenator": (
        Knob(
            id=CARRIER,
            label="oxygen carrier (heme)",
            icon="oxygen",
            target="Hb_T",
            unit="mM",
            min=0.0,
            max=10.0,
            default=STUDY_CARRIER,
        ),
    ),
    "liver": (
        Knob(
            id=WARM_ISCHEMIA,
            label="warm ischemia time",
            icon="clock",
            target="WIT",
            unit="min",
            min=0.0,
            max=90.0,
            default=30.0,
        ),
        Knob(
            id=DONOR,
            label="donor",
            kind="choice",
            choices=tuple(Choice(label=label, value=v) for v, label, _ in DONORS),
            default=0.0,
        ),
    ),
}

#: the note of the temperature range, see `RANGES`
EXTRAPOLATION: Final = (
    "The temperature dependence was fitted near body temperature: below about "
    f"20{NBSP}°C the model extrapolates."
)

#: the title and the credit of the setup drawing, which the app shows beneath
#: the drawing, the control panel of the knobs, so it carries the note of the
#: temperature range next to the knob it is about
SETUP_TITLE: Final = "Perfusion circuit"
SETUP_CREDIT: Final = (
    f"The circuit of the study, drawn by pkpdsim.perfusion. {EXTRAPOLATION}"
)

#: the bindings of the setup drawing to the knobs of the model: the tint of the
#: perfusate by the oxygen carrier and the marker of the protocols with changes
SETUP_BINDINGS: Final = SetupBindings(
    carrier=CARRIER,
    medium=MEDIUM,
    changes=tuple(v for v, _, hours in PROTOCOLS if hours),
)

#: the setup drawing of the definition, the figure of the app, with the knobs of
#: the model appended to the knobs of the drawing of their region; the drawing
#: follows the knobs (pkpdsim 0.62.0): the heat exchanger, the inflow, the pump
#: and the reservoir by themselves, the tint of the perfusate by the oxygen
#: carrier and the marker of the medium changes by the protocols with changes
SETUP: Final = setup_figure(
    DEFINITION,
    MODEL_PATH,
    title=SETUP_TITLE,
    credit=SETUP_CREDIT,
    knobs=MODEL_KNOBS,
    bindings=SETUP_BINDINGS,
)

#: the knobs of the explorer and the study page, of every panel and of the map,
#: in the order of the regions
KNOBS: Final = page_knobs(SETUP)

#: the end of the simulation, the 6 h of the protocol in the minutes of the model
END: Final = 360.0

_OUT, _IN = ids.OUTFLOW, ids.INFLOW
_PP, _PC = ids.PERIPORTAL, ids.PERICENTRAL

#: a fraction of the area in percent, `100 * area`, a conversion as the dead
#: cells, so both thirds draw their axis in `%` (a unit conversion of the
#: service would name it `percent`)
AREA_PERCENT: Final = LinearConversion(factor=100.0, unit="dimensionless")

#: the dead cells of a living fraction in percent, `100 * (1 - alive)`
DEAD_PERCENT: Final = LinearConversion(
    factor=-100.0, offset=100.0, unit="dimensionless"
)


@dataclass(frozen=True)
class Series:
    """The study data of a curve: the quantity of the labels of its tables.

    Attributes:
        table: the table of the flow study, `FlowRateNMP_<table>`.
        quantity: the quantity of its labels, `<quantity>_<group>`.
        donor_table: the table of the donors, none for no data of the donors.
        donor_quantity: the quantity of its labels, `<quantity>_donor_<donor>`.
    """

    table: str
    quantity: str
    donor_table: str | None = None
    donor_quantity: str | None = None


@dataclass(frozen=True)
class Readout:
    """A small panel of the explorer and the study page: a readout and its data.

    Attributes:
        id: the id of the panel.
        title: the readout and its site.
        y_label: the label of the value axis.
        curves: the curves, each with its study data, none for no data.
    """

    id: str
    title: str
    y_label: str
    curves: tuple[tuple[PanelCurve, Series | None], ...]


def _conc(quantity: str, site: str) -> str:
    """Get the selection of the concentration of a quantity at a site."""
    return f"[{ids.species(quantity, site)}]"


#: the readouts of the explorer and the study page, in the order of the grid
READOUTS: Final[tuple[Readout, ...]] = (
    Readout("alt", "ALT (outflow)", "ALT activity", (
        (PanelCurve(id=ids.activity("alt", _OUT), label="outflow", unit="μkat/l"),
         Series("Enzymes", "alt", "DonorEnzymes", "alt")),
    )),
    Readout("ast", "AST (outflow)", "AST activity", (
        (PanelCurve(id=ids.activity("ast", _OUT), label="outflow", unit="μkat/l"),
         Series("Enzymes", "ast", "DonorEnzymes", "ast")),
    )),
    Readout("ldh", "LDH (outflow)", "LDH activity", (
        (PanelCurve(id=ids.activity("ldh", _OUT), label="outflow", unit="μkat/l"),
         Series("Enzymes", "ldh", "DonorEnzymes", "ldh")),
    )),
    Readout("potassium", "Potassium (outflow)", "potassium", (
        (PanelCurve(id=_conc("k", _OUT), label="outflow", unit="mM"),
         Series("BloodGas", "k", "DonorBloodGas", "k")),
    )),
    Readout("glucose", "Glucose (outflow)", "glucose", (
        (PanelCurve(id=_conc("glc", _OUT), label="outflow", unit="mM"),
         Series("Enzymes", "glc", "DonorEnzymes", "glucose")),
    )),
    Readout("lactate", "Lactate (outflow)", "lactate", (
        (PanelCurve(id=_conc("lac", _OUT), label="outflow", unit="mM"), None),
    )),
    Readout("bicarbonate", "Bicarbonate (outflow)", "bicarbonate", (
        (PanelCurve(id=_conc("hco3", _OUT), label="outflow", unit="mM"),
         Series("BloodGas", "hco3", "DonorBloodGas", "hco3")),
    )),
    Readout("ph", "pH (outflow)", "pH", (
        (PanelCurve(id=ids.ph(_OUT), label="outflow", unit="dimensionless"),
         Series("BloodGas", "ph", "DonorBloodGas", "ph")),
    )),
    Readout("po2", "pO₂ (inflow, outflow)", "pO₂", (
        (PanelCurve(id=ids.po2(_IN), label="inflow", unit="kPa"),
         Series("BloodGas", "po2", "DonorBloodGas", "po2_inflow")),
        (PanelCurve(id=ids.po2(_OUT), label="outflow", unit="kPa"), None),
    )),
    Readout("vo2", "Oxygen uptake", "oxygen uptake per g", (
        (PanelCurve(id=VO2_PER_MASS, label="liver", unit="μmol/min/g"), None),
    )),
    Readout("bile", "Bile, cumulative", "bile per g", (
        (PanelCurve(id=ids.BILE_PER_MASS, label="liver", unit="μl/g"), None),
    )),
    Readout("necrosis", "Necrosis (thirds)", "dead cells", (
        (PanelCurve(id=ids.alive(_PP), label="periportal", unit="%",
                    conversion=DEAD_PERCENT),
         Series("Histology", "necrosis_periportal")),
        (PanelCurve(id=ids.alive(_PC), label="pericentral", unit="%",
                    conversion=DEAD_PERCENT),
         Series("Histology", "necrosis_pericentral")),
    )),
    Readout("hmgb1", "Nuclear HMGB1 (thirds)", "HMGB1+ area", (
        (PanelCurve(
            id=f"{HMGB1_AREA}_{_PP}", label="periportal", unit="%",
            conversion=AREA_PERCENT,
        ),
         Series("HMGB1", "hmgb1_periportal", "DonorHMGB1", "hmgb1_periportal")),
        (PanelCurve(
            id=f"{HMGB1_AREA}_{_PC}", label="pericentral", unit="%",
            conversion=AREA_PERCENT,
        ),
         Series("HMGB1", "hmgb1_pericentral", "DonorHMGB1", "hmgb1_pericentral")),
    )),
)  # fmt: skip


def _data(curve: PanelCurve, series: Series, *, named: bool) -> tuple[PanelData, ...]:
    """Get the study data of a curve, a series per condition with data.

    A series is labelled by its condition, and by its curve as well in a panel
    of the data of several curves (`named`), e.g. the thirds of the lobulus.
    """
    out = []
    for condition in CONDITIONS:
        if condition.donor_table:
            if series.donor_table is None or series.donor_quantity is None:
                continue
            table = series.donor_table
            label = f"{series.donor_quantity}_donor_{condition.data}"
        else:
            table, label = series.table, f"{series.quantity}_{condition.data}"
        out.append(
            PanelData(
                id=f"{curve.id.strip('[]')}__{condition.id}",
                label=(
                    f"{condition.series}, {curve.label}" if named else condition.series
                ),
                curve=curve.id,
                dataset=f"FlowRateNMP_{table}",
                x="time",
                y="mean",
                yerr="mean_sd",
                sel={"label": label},
                at=condition.state,
            )
        )
    return tuple(out)


#: the band of every readout: the draws of the parameters the adopted fit
#: estimated, which the SBML carries as their distributions, as in the hctz app;
#: a draw is one run of the model at the knobs of the reader, so it is the
#: uncertainty of the fit and no variability of the livers. A page asks for 8
#: draws and at most 16: with 4 the 90 % band of the glucose, the bicarbonate,
#: the pH and the lactate missed the nominal curve for up to 44 % of the 6 h
#: (all 4 draws on one side), with 8 only the bile for 6 % of the time and the
#: periportal HMGB1 do, which 64 draws leave outside as well (its draws are
#: skewed, `HMGB1X_k` and `HMGB1R_Km_ros` lie at their bounds, see TODO.md). A change of the scenario
#: redraws the panels in 3.8 to 4.5 s with 8 draws, 2.5 to 2.8 s with 4 and 4.8
#: to 6.8 s with 16, the first load in 5.8 s (sbmlsim-web 0.14.1, sbmlsim-core
#: 0.67.0, plain headless Chrome on a desktop of 12 cores under a load of 25 to
#: 30, 2026-12-04; no panel failed; hctz asks for 16 and at most 64).
#: The lobule map draws no band (a map runs no draws).
UNCERTAINTY: Final = PanelUncertainty(draws=8, max_draws=16, level=0.9, seed=0)


def _factor(attribute: str) -> str:
    """Get a factor of the donors, a piecewise function of the donor knob.

    The factor of `experiments/donors.py:DONORS` of the donor of every choice,
    that of the young male of the fit otherwise (1).
    """
    by_key = {donor.key: donor for donor in DONOR_GROUPS}
    pieces = ", ".join(
        f"{float(getattr(by_key[key], attribute))!r}, {DONOR} == {value!r}"
        for value, _, key in DONORS[1:]
    )
    fitted = float(getattr(by_key[DONORS[0][2]], attribute))
    return f"piecewise({pieces}, {fitted!r})"


def _simulation() -> PanelSimulation:
    """Get the simulation of every panel: the 6 h, its derived targets and changes.

    The pump flow of the drawing (`SETUP.derived`), the factors of the donor
    (`f_bile_donor`, `f_nec_donor` of the model, which `DonorGroups` sets as
    well), the medium changes of every protocol (`medium_change` of the
    definition at the times of the protocol, in the minutes of the model), each
    of its choice, and the band of the draws of the fit (`UNCERTAINTY`).
    """
    derived = {
        **SETUP.derived,
        BILE_DONOR: _factor("bile_factor"),
        NECROSIS_DONOR: _factor("necrosis_factor"),
    }
    formulas = medium_change(DEFINITION, MEDIUM_CHANGE_FRACTION)
    changes = tuple(
        PanelChange(
            time=60.0 * hours, target=target, formula=formula, at={MEDIUM: value}
        )
        for value, _, times in PROTOCOLS
        for hours in times
        for target, formula in formulas.items()
    )
    return PanelSimulation(
        end=END,
        points=360,
        x_unit="hr",
        derived=derived,
        changes=changes,
        uncertainty=UNCERTAINTY,
    )


def _measured(readout: Readout) -> int:
    """Get the number of curves of a readout with study data."""
    return sum(series is not None for _, series in readout.curves)


def _panel(readout: Readout, *, study: bool) -> Panel:
    """Get the small panel of a readout, of the explorer or of the study page.

    The panel of the explorer draws the model alone, the panel of the study page
    (`study_<id>`) the study data of every condition as well.
    """
    measured = _measured(readout)
    return Panel(
        id=f"{STUDY_PREFIX}{readout.id}" if study else readout.id,
        title=readout.title,
        y_label=readout.y_label,
        knobs=KNOBS,
        curves=tuple(curve for curve, _ in readout.curves),
        data=tuple(
            data
            for curve, series in readout.curves
            if study and series is not None
            for data in _data(curve, series, named=measured > 1)
        ),
        simulation=SIMULATION,
    )


def _zones(quantity: str, *, cell: bool = False) -> tuple[str, ...]:
    """Get the concentration of a quantity in every zone, the targets of a map."""
    return tuple(f"[{t}]" for t in ids.zone_targets(quantity, ZONES, cell=cell))


def _map() -> MapPanel:
    """Get the lobule map of the rows of the lobulus figure of the study."""
    zones = [ids.zone_id(k) for k in range(1, ZONES + 1)]
    readouts = (
        MapReadout(
            id="po2",
            label="pO₂ (sinusoid)",
            unit="kPa",
            targets=tuple(ids.po2(z) for z in zones),
            scale=ColorScaleSpec(name="blues"),
        ),
        MapReadout(
            id="atp",
            label="ATP (cells)",
            unit="mM",
            targets=_zones("atp", cell=True),
            scale=ColorScaleSpec(name="viridis", low=0.0),
        ),
        MapReadout(
            id="damp",
            label="damage signal",
            unit="μM",
            targets=_zones(DAMP),
            scale=ColorScaleSpec(name="purd", low=0.0),
        ),
        MapReadout(
            id="dead",
            label="dead cells",
            unit="%",
            targets=tuple(ids.alive(z) for z in zones),
            scale=ColorScaleSpec(name="reds", low=0.0),
            conversion=DEAD_PERCENT,
        ),
        MapReadout(
            id="hmgb1",
            label="nuclear HMGB1",
            unit="%",
            targets=_zones(HMGB1, cell=True),
            scale=ColorScaleSpec(name="purples", low=0.0),
            conversion=LinearConversion(factor=HMGB1_PERCENT, unit="mM"),
        ),
    )
    return lobule_map_panel(
        MAP,
        "Lobule",
        readouts=readouts,
        simulation=MAP_SIMULATION,
        knobs=KNOBS,
        n=ZONES,
    )


#: the simulation of every panel
SIMULATION: Final = _simulation()

#: the simulation of the map, that of the panels without the band, which a map
#: does not draw; a run of a state is shared with the panels all the same
#: (`sbmlsim.serve.runner`, the uncertainty is not part of its key)
MAP_SIMULATION: Final = SIMULATION.model_copy(update={"uncertainty": None})

#: the prefix of the ids of the panels of the study page
STUDY_PREFIX: Final = "study_"

#: the small panels of the readouts of the explorer by their id, without data
EXPLORER_PANELS: Final[dict[str, Panel]] = {
    r.id: _panel(r, study=False) for r in READOUTS
}

#: the small panels of the readouts of the study page by their id
#: (`study_<readout>`), the readouts with study data, each with the data of
#: every condition which measured it
STUDY_PANELS: Final[dict[str, Panel]] = {
    f"{STUDY_PREFIX}{r.id}": _panel(r, study=True) for r in READOUTS if _measured(r)
}

#: the small panels of the readouts by their id, of the explorer and the study
#: page, which the factory writes into the model
PANELS: Final[dict[str, Panel]] = {**EXPLORER_PANELS, **STUDY_PANELS}

#: the lobule map by its id
MAPS: Final[dict[str, MapPanel]] = {MAP: _map()}


#: the knobs of the flow study and the donors on the data page, shared by their
#: figures: the temperature, the perfusate volume, the pO2 of the inflow and the
#: oxygen carrier of the explorer (37 °C, 480 ml, 50 kPa and none, the values
#: of the study)
STUDY_KNOBS: Final[tuple[Knob, ...]] = tuple(
    knob for knob in KNOBS if knob.id in (TEMPERATURE, VOLUME, INFLOW_PO2, CARRIER)
)

#: the knob of the explorer whose label, target, unit and range a knob of a
#: figure of the literature takes, by its kind
_LITERATURE_KNOBS: Final[dict[str, str]] = {
    "volume": VOLUME,
    "po2": INFLOW_PO2,
    "carrier": CARRIER,
    "wit": WARM_ISCHEMIA,
    "temperature": TEMPERATURE,
}

_ARMS: Final = {arm.key: arm for arm in (*ARMS, *ARMS_CARRIER)}


def _literature_knobs(
    figure: str, arm: str, kinds: tuple[str, ...]
) -> tuple[Knob, ...]:
    """Get the knobs of a figure of the literature at the values of its groups.

    Each knob is the knob of the explorer of its kind (`_LITERATURE_KNOBS`, its
    label, target, unit and range, widened to the value of the group where it
    lies outside) at the value of the group `arm` of the figure
    (every group of the figure has it, which `sbmlsim.live.live_figures`
    checks), with a stop there, and is a knob of the figure alone, named by the
    id of the live figure (`OxygenUptake_<figure>_<kind>`), since the figures of
    the literature are perfusions of other values.
    """
    group = _ARMS[arm]
    values = {
        "volume": (Q(group.reservoir, "l") - TUBING).m_as("ml"),
        "po2": group.po2,
        "carrier": group.heme,
        "wit": group.wit,
        "temperature": group.temperature,
    }
    explorer = {knob.id: knob for knob in KNOBS}
    knobs = []
    for kind in kinds:
        knob = explorer[_LITERATURE_KNOBS[kind]]
        value = float(values[kind])
        label = f"{float(f'{value:.3g}'):g}{NBSP}{knob.unit}"
        assert knob.min is not None and knob.max is not None, knob.id
        knobs.append(
            Knob.model_validate(
                {
                    **knob.model_dump(),
                    "id": f"OxygenUptake_{figure}_{kind}",
                    # the range of the explorer holds the value of the group,
                    # e.g. the 37.5 °C of Tolboom 2009 above the 37 °C of the page
                    "min": min(value, knob.min),
                    "max": max(value, knob.max),
                    "default": value,
                    "choices": (Choice(label=label, value=value),),
                }
            )
        )
    return tuple(knobs)


#: the title, the question and the knobs of every live figure of the data page
#: by its experiment and the key of its figure, see the module
_FIGURE_DECLARATIONS: Final[dict[tuple[str, str], tuple[str, str, tuple[Knob, ...]]]] = {
    ("FlowRate", "alt"): (
        "ALT", "The ALT of the outflow in the groups of the flow study", STUDY_KNOBS,
    ),
    ("FlowRate", "ast"): (
        "AST", "The AST of the outflow in the groups of the flow study", STUDY_KNOBS,
    ),
    ("FlowRate", "ldh"): (
        "LDH", "The LDH of the outflow in the groups of the flow study", STUDY_KNOBS,
    ),
    ("FlowRate", "glc"): (
        "Glucose", "The glucose of the outflow in the groups of the flow study",
        STUDY_KNOBS,
    ),
    ("FlowRate", "k"): (
        "Potassium", "The potassium of the outflow in the groups of the flow study",
        STUDY_KNOBS,
    ),
    ("FlowRate", "hco3"): (
        "Bicarbonate",
        "The bicarbonate of the outflow in the groups of the flow study",
        STUDY_KNOBS,
    ),
    ("FlowRate", "ph"): (
        "pH", "The pH of the outflow in the groups of the flow study", STUDY_KNOBS,
    ),
    ("FlowRate", "po2"): (
        "pO₂", "The pO₂ of the inflow and the outflow in the groups of the flow study",
        STUDY_KNOBS,
    ),
    ("FlowRate", "bile"): (
        "Bile", "The bile per g, hourly and cumulative, in the groups of the flow study",
        STUDY_KNOBS,
    ),
    ("FlowRate", "vo2"): (
        "Oxygen uptake",
        "The oxygen uptake per g in the groups of the flow study; the data are the "
        "oxygen delivered by the inflow",
        STUDY_KNOBS,
    ),
    ("FlowRate", "pv"): (
        "Portal vein pressure",
        "The pressure the flow study measured, which the model does not simulate",
        (),
    ),
    ("FlowRate", "hmgb1"): (
        "Nuclear HMGB1",
        "The retained nuclear HMGB1 of the thirds of the lobulus in the flow study",
        STUDY_KNOBS,
    ),
    ("FlowRate", "necrosis"): (
        "Necrosis",
        "The dead cells of the thirds of the lobulus in the flow study",
        STUDY_KNOBS,
    ),
    ("DonorGroups", "timecourses"): (
        "Donors",
        "The young males of the fit, the young females and the old males, every "
        "readout of the study",
        STUDY_KNOBS,
    ),
    ("OxygenUptake", "oxygen_uptake"): (
        "Oxygen uptake with erythrocytes",
        "Fresh, warm ischemic and cold stored livers (Izamis 2013, Claussen 2020)",
        _literature_knobs("oxygen_uptake", "izamis_fresh", ("volume", "po2", "carrier")),
    ),
    ("OxygenUptake", "carrier"): (
        "With and without erythrocytes",
        "The same perfusion with and without a carrier (Dondossola 2019)",
        _literature_knobs(
            "carrier", "dondossola_dmem", ("volume", "wit", "temperature")
        ),
    ),
    ("OxygenUptake", "oxyglobin"): (
        "Oxyglobin",
        "Four hours with the acellular carrier Oxyglobin (Dondossola 2024)",
        _literature_knobs(
            "oxyglobin",
            "dondossola24_4h",
            ("volume", "po2", "carrier", "wit", "temperature"),
        ),
    ),
    ("OxygenUptake", "warm_ischemia"): (
        "Warm ischemia with erythrocytes",
        "Fresh and warm ischemic livers with erythrocytes (Tolboom 2009)",
        _literature_knobs(
            "warm_ischemia",
            "tolboom_control",
            ("volume", "po2", "carrier", "temperature"),
        ),
    ),
    ("OxygenUptake", "temperature"): (
        "Bile at two temperatures",
        "The bile of livers with erythrocytes, cold and warm (Nösser 2020)",
        _literature_knobs("temperature", "nosser_b1", ("po2", "wit")),
    ),
}  # fmt: skip


def _figures() -> dict[str, ExperimentFigure]:
    """Get the live figures of the data page by their id, in the order of the page."""
    return {
        f"{experiment}_{key}": ExperimentFigure(
            id=f"{experiment}_{key}",
            title=title,
            subtitle=subtitle,
            experiment=experiment,
            figure=key,
            knobs=knobs,
        )
        for (experiment, key), (title, subtitle, knobs) in _FIGURE_DECLARATIONS.items()
    }


#: the live figures of the data page by their id
FIGURES: Final[dict[str, ExperimentFigure]] = _figures()
