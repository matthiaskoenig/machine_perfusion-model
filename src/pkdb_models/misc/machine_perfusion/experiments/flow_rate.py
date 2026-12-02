"""The simulation experiment of the rat liver NMP flow study (`data/FlowRateNMP`).

The livers of rats after circulatory death were perfused for 6 h at a portal
flow of 1, 2 or 3 ml/min per g of liver, the livers at 3 ml/min/g with none,
one or two changes of half of the perfusate (the protocol in
`data/README.md`). The experiment has a simulation per group, the groups share
every parameter of the model and differ by their flow, their medium changes
and the median liver weight of their animals (`TabIndividuals`, the weight
after the perfusion) and the mean warm ischemia time of their animals, at the
temperature of the definition, 6 h; the total flow of the pump is the flow per g
times the median liver weight.

The times of the medium changes are those of the protocol: one change at 3 h
(+MC) and changes at 2 h and 4 h (+2MC), each replacing half of the perfusate,
`MEDIUM_CHANGE_FRACTION` of the reservoir (`MEDIUM_CHANGES`).

The data are compared with the observer of their sampling site: the study
samples the perfusate at the outflow of the liver, so ALT, AST, LDH, glucose,
HCO3, K and pH are compared at the outflow, the pO2 at the inflow (the
workbook names the inflow for every group; the blood gases were taken at the
inflow and the outflow). The bile is hourly per gram of liver: the volume of
the hour before a time, drawn at the middle of its hour as a rate against the
simulated bile rate per gram, and cumulative, the sum of the hours of every
animal against the simulated bile per gram (a state of the model, exact at
every time, so the fit compares the cumulative bile). The portal pressure has
no observer, its figure shows the data. HMGB1, the positive area of the
immunostaining in the periportal and pericentral thirds of the lobulus, and the
necrosis of the histology (the grade of the modified Suzuki score as the middle
of its class, `data/README.md`) are drawn against the retained nuclear HMGB1 and
the dead fraction of the cells of the thirds.

The fit mappings (`fit_mappings`) compare the group mean and SD of every
observable of every group with the observer of its sampling site
(`Observable.site`) in the simulation of the group, the bile its cumulative
volume per gram; the metadata name the flow, the medium changes and the
temperature of the group (`fitting.mapping_collections.PerfusionMappingMetaData`).
HMGB1 and the necrosis of the histology are fitted in the thirds of the lobulus, a
positive area of the retained nuclear HMGB1 (about 20 % of the area of a normal
liver) and a semi-quantitative grade (the middle of its class) with a floor of the
SD (`_THIRDS_SD_FLOOR`), as a living fraction.

Every figure of an observable has a panel of the flows (1, 2 and 3 ml/min/g)
and a panel of the 3 ml/min/g groups with none, one and two medium changes; a
group has one colour in every figure, the data are the mean and SD of the
group, and the medium changes are marked by
the states before and after each change on the simulated curve (the data of
the portal pressure at the times of the changes). The figure `zones` shows
the oxygen, the ATP and the living fraction over the zones of the liver at
1, 3 and 6 h, and the retained nuclear HMGB1 and the dead fraction against the
HMGB1 and the necrosis of the histology at 2, 4 and 6 h.
"""

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from types import MappingProxyType
from typing import ClassVar, override

import numpy as np
import pandas as pd
from pkpdsim.metadata import (
    DataType,
    Dosing,
    Health,
    Route,
    SamplingSite,
    Tissue,
)
from pkpdsim.pbpk.units import HOUR
from pkpdsim.perfusion import ids
from pkpdsim.sbml.values import Value, unit_text
from pkpdsim.zonation.figures import ZoneColumn, ZoneProfile, zone_profiles
from sbmlsim import Q
from sbmlsim.data import Data, DataSet
from sbmlsim.fit import FitData, FitMapping
from sbmlsim.plot import Axis, Figure, Plot
from sbmlsim.plot.chart import Chart, ChartPlot, LineType
from sbmlsim.simulation import Simulation

from pkdb_models.misc.machine_perfusion.experiments.base_experiment import (
    MachinePerfusionSimulationExperiment,
    animal_rows,
    delivered_oxygen_rows,
    group_rows,
)
from pkdb_models.misc.machine_perfusion.experiments.lobulus import (
    Column,
    Row,
    band_text,
    lobulus_figure,
    zone_column,
)
from pkdb_models.misc.machine_perfusion.experiments.overview import (
    model_overview_figure,
)
from pkdb_models.misc.machine_perfusion.experiments.palette import (
    FLOW_1,
    FLOW_2,
    FLOW_3,
    FLOW_3_MC1,
    FLOW_3_MC2,
)
from pkdb_models.misc.machine_perfusion.fitting.mapping_collections import (
    PerfusionMappingMetaData,
)
from pkdb_models.misc.machine_perfusion.models.definition import (
    MEDIUM_CHANGE_FRACTION,
    PROTOCOL,
    ZONES,
)
from pkdb_models.misc.machine_perfusion.models.reperfusion import (
    DAMP,
    HMGB1,
    HMGB1_AREA,
    REPERFUSION,
    VO2_PER_MASS,
)

__all__ = [
    "GROUPS",
    "HMGB1_PERCENT",
    "MEDIUM_CHANGES",
    "OBSERVABLES",
    "FlowRate",
    "Group",
    "Observable",
]

STUDY = "FlowRateNMP"
"""The key of the study in the data (provisional, `data/README.md`)."""

_CHANGE_NOTE = (
    "the times of the medium changes of the protocol, once at 3 h (+MC) or "
    f"twice at 2 h and 4 h (+2MC), {PROTOCOL}, chapters 3 and 4.2.1"
)

MEDIUM_CHANGES: Mapping[str, tuple[Value, ...]] = MappingProxyType(
    {
        "q3_mc1": (Value(3.0, HOUR, "ModelChoice", _CHANGE_NOTE),),
        "q3_mc2": (
            Value(2.0, HOUR, "ModelChoice", _CHANGE_NOTE),
            Value(4.0, HOUR, "ModelChoice", _CHANGE_NOTE),
        ),
    }
)
"""The times of the medium changes by simulation, of the protocol."""


@dataclass(frozen=True)
class Group:
    """A group of the study.

    Attributes:
        key: the key of its simulation, e.g. `q3_mc1`.
        name: the group in the tables, e.g. `3ml/min+MC`.
        data: the key of the group in the labels of the tables, `flow3_MC`.
        flow: the portal flow per g of liver (ml/min/g); the total flow of
            the pump is this flow times the liver weight.
        text: the group in a legend, `3 ml/min/g + MC`.
        color: the colour of the group in every figure.
    """

    key: str
    name: str
    data: str
    flow: float
    text: str
    color: str

    @property
    def changes(self) -> tuple[Value, ...]:
        """Get the times of the medium changes of the group."""
        return MEDIUM_CHANGES.get(self.key, ())


GROUPS: tuple[Group, ...] = (
    Group("q1", "1ml/min", "flow1", 1.0, "1 ml/min/g", FLOW_1),
    Group("q2", "2ml/min", "flow2", 2.0, "2 ml/min/g", FLOW_2),
    Group("q3", "3ml/min", "flow3", 3.0, "3 ml/min/g", FLOW_3),
    Group("q3_mc1", "3ml/min+MC", "flow3_MC", 3.0, "3 ml/min/g + MC", FLOW_3_MC1),
    Group("q3_mc2", "3ml/min+2MC", "flow3_2MC", 3.0, "3 ml/min/g + 2MC", FLOW_3_MC2),
)
"""The groups of the study, in the order of the legends."""

_BY_KEY: Mapping[str, Group] = MappingProxyType({g.key: g for g in GROUPS})

PANELS: tuple[tuple[str, ...], ...] = (
    ("q1", "q2", "q3"),
    ("q3", "q3_mc1", "q3_mc2"),
)
"""The panels of a figure by their groups: the flows of 1, 2 and 3 ml/min/g and
the medium changes at 3 ml/min/g; the legend of the groups names the condition."""


@dataclass(frozen=True)
class Observable:
    """An observable of the study with its data.

    Attributes:
        key: the quantity in the labels of the tables and the id of the
            figure, e.g. `alt`.
        source: the table of the data, e.g. `Enzymes`.
        label: the label of the axis.
        unit: the unit of the axis.
        selection: the observer of the site of the data.
        site: the sampling site of the data, the site of `selection`.
        others: observers of other sites, drawn dashed.
        other_sites: the sites of `others`, for the title.
    """

    key: str
    source: str
    label: str
    unit: str
    selection: str
    site: SamplingSite
    others: tuple[str, ...] = ()
    other_sites: str = ""

    @property
    def title(self) -> str:
        """Get the title of the figure."""
        dashed = f", dashed {self.other_sites}" if self.others else ""
        return f"{self.label} ({self.site.value}{dashed})"


_RES, _IN, _OUT = ids.RESERVOIR, ids.INFLOW, ids.OUTFLOW


def _conc(quantity: str, site: str) -> str:
    """Get the selection of the concentration of a perfusate quantity at a site."""
    return f"[{ids.species(quantity, site)}]"


OBSERVABLES: tuple[Observable, ...] = (
    Observable(
        "alt", "Enzymes", "ALT activity", "μkat/l", ids.activity("alt", _OUT),
        SamplingSite.OUTFLOW, (ids.activity("alt", _RES),), "reservoir",
    ),
    Observable(
        "ast", "Enzymes", "AST activity", "μkat/l", ids.activity("ast", _OUT),
        SamplingSite.OUTFLOW, (ids.activity("ast", _RES),), "reservoir",
    ),
    Observable(
        "ldh", "Enzymes", "LDH activity", "μkat/l", ids.activity("ldh", _OUT),
        SamplingSite.OUTFLOW, (ids.activity("ldh", _RES),), "reservoir",
    ),
    Observable(
        "glc", "Enzymes", "Glucose", "mM", _conc("glc", _OUT),
        SamplingSite.OUTFLOW, (_conc("glc", _RES),), "reservoir",
    ),
    Observable(
        "k", "BloodGas", "Potassium", "mM", _conc("k", _OUT), SamplingSite.OUTFLOW,
        (_conc("k", _RES),), "reservoir",
    ),
    Observable(
        "hco3", "BloodGas", "Bicarbonate", "mM", _conc("hco3", _OUT),
        SamplingSite.OUTFLOW,
        (_conc("hco3", _RES),), "reservoir",
    ),
    Observable(
        "ph", "BloodGas", "pH", "dimensionless", ids.ph(_OUT),
        SamplingSite.OUTFLOW,
        (ids.ph(_RES),), "reservoir",
    ),
    Observable(
        "po2", "BloodGas", "pO₂", "kPa", ids.po2(_IN), SamplingSite.INFLOW,
        (ids.po2(_OUT),), "outflow",
    ),
)  # fmt: skip
"""The observables with data at a site of the circuit, the fit mappings but the bile."""


#: the times of the profiles over the zones (hr) and of HMGB1
PROFILE_TIMES: tuple[float, ...] = (1.0, 3.0, 6.0)
HMGB1_TIMES: tuple[float, ...] = (2.0, 4.0, 6.0)
_TIME_STYLES: tuple[LineType, ...] = ("dotted", "dashed", "solid")
_HMGB1_MARKERS: Mapping[float, str] = MappingProxyType(
    {2.0: "square", 4.0: "diamond", 6.0: "circle"}
)


#: the number of bands a measured row of the lobulus map holds (`Row.measured`)
_BANDS = 3


@dataclass(frozen=True)
class _Third:
    """A measured third of the lobulus.

    Attributes:
        key: the third in the labels of the tables, e.g. `periportal`.
        site: the observer of the mean of the third.
        text: the name of the third in a title or a label.
        band: the band of the lobulus map the third is measured in, 0
            periportal to `_BANDS - 1` pericentral.
    """

    key: str
    site: str
    text: str
    band: int

    @property
    def middle(self) -> float:
        """Get the middle of the third along the lobulus, 0 portal to 1 central."""
        return (self.band + 0.5) / _BANDS


#: the thirds of the lobulus of HMGB1 with the observers of their means; the
#: midzonal third (band 1) is not curated, the day it is it is added here and
#: reaches the profiles, the frame and the map of the thirds alike
_THIRDS: tuple[_Third, ...] = (
    _Third("periportal", ids.PERIPORTAL, "Periportal", 0),
    _Third("pericentral", ids.PERICENTRAL, "Pericentral", _BANDS - 1),
)

_ZONE_IDS: tuple[str, ...] = tuple(ids.zone_id(k) for k in range(1, ZONES + 1))

#: the nuclear HMGB1 of the cells of the zones
_HMGB1_CELLS: tuple[str, ...] = tuple(_conc(HMGB1, ids.cell_site(z)) for z in _ZONE_IDS)

#: the damage signal of the sinusoid of the zones
_DAMP_ZONES: tuple[str, ...] = tuple(_conc(DAMP, z) for z in _ZONE_IDS)

#: the factor of the concentration of the nuclear HMGB1 to its positive area in
#: percent, the area of a normal liver over the content of the cells
HMGB1_PERCENT: float = (
    100.0 * REPERFUSION["HMGB1_area"][0].value / REPERFUSION["HMGB1_content"][0].value
)

#: the profiles over the zones: the label, the unit and the selection by zone
_PROFILES: tuple[tuple[str, str, tuple[str, ...]], ...] = (
    ("pO₂ (sinusoid)", "kPa", tuple(ids.po2(z) for z in _ZONE_IDS)),
    ("ATP (cells)", "mM", tuple(_conc("atp", ids.cell_site(z)) for z in _ZONE_IDS)),
    ("Living fraction", "dimensionless", tuple(ids.alive(z) for z in _ZONE_IDS)),
)

#: the hours of a sample of the bile: the volume of the hour before its time
_BILE_HOURS = 1.0

#: the end of a perfusion (h)
_END = 6.0

#: the measurements of the thirds of the lobulus: the key and the name
_THIRDS_DATA: tuple[tuple[str, str], ...] = (
    ("necrosis", "Necrosis (HE)"),
    ("hmgb1", "HMGB1+"),
)

#: the floor of the SD of a mean of the thirds in the fit, in percent, of the
#: positive area of HMGB1 and of the necrosis (no SD of 0 of a group without
#: positive cells of an animal, a semi-quantitative grade: middles of its classes)
_THIRDS_SD_FLOOR: tuple[float, float] = (1.0, 5.0)


def _dead_percent(alive: np.ndarray) -> np.ndarray:
    """Get the percent of dead cells of the living fraction of the zones."""
    return 100.0 * (1.0 - alive)


def _hmgb1_percent(hmgb1: np.ndarray) -> np.ndarray:
    """Get the positive area in percent of the nuclear HMGB1 of the cells."""
    return HMGB1_PERCENT * hmgb1


@dataclass(frozen=True)
class _Simulated:
    """The simulation a measurement of the thirds of the lobulus is drawn against.

    Attributes:
        text: the simulated quantity in a label, e.g. `dead cells`.
        selections: the selection of the quantity by zone.
        unit: the unit of the selections.
        transform: the quantity of a zone in percent.
    """

    text: str
    selections: tuple[str, ...]
    unit: str
    transform: Callable[[np.ndarray], np.ndarray]


#: the simulation of every measurement of the thirds (`_THIRDS_DATA`): the
#: retained nuclear HMGB1 of the stain, the dead cells of the necrosis
_SIMULATED: Mapping[str, _Simulated] = MappingProxyType(
    {
        "hmgb1": _Simulated("retained", _HMGB1_CELLS, "mM", _hmgb1_percent),
        "necrosis": _Simulated(
            "dead cells", _PROFILES[2][2], "dimensionless", _dead_percent
        ),
    }
)


def _thirds_label(key: str, text: str) -> str:
    """Get the label of a measurement of the thirds and the simulation it is drawn against."""
    return f"{text}, {_SIMULATED[key].text}"


#: the rows of the figure of the zones: the profiles at the times of the figure
#: and the simulation of every measurement of the thirds at the times of the
#: measurements
_ZONE_PROFILES: tuple[ZoneProfile, ...] = (
    *(ZoneProfile(label, unit, selections) for label, unit, selections in _PROFILES),
    *(
        ZoneProfile(
            _thirds_label(key, text),
            "%",
            _SIMULATED[key].selections,
            times=HMGB1_TIMES,
            transform=_SIMULATED[key].transform,
            source_unit=_SIMULATED[key].unit,
        )
        for key, text in _THIRDS_DATA
    ),
)

#: the rows of the gradients on the lobulus
_LOBULUS_ROWS: tuple[Row, ...] = (
    Row("pO₂ (sinusoid)", "kPa", "Blues", _PROFILES[0][2]),
    Row("ATP (cells)", "mM", "viridis", _PROFILES[1][2], lower=0.0),
    Row(
        "Damage signal (sinusoid)",
        "μM",
        "PuRd",
        _DAMP_ZONES,
        source_unit="mM",
        transform=lambda damp: 1000.0 * damp,
        lower=0.0,
    ),
    Row(
        "Necrosis (dead cells)",
        "%",
        "Reds",
        _PROFILES[2][2],
        source_unit="dimensionless",
        transform=_dead_percent,
        lower=0.0,
    ),
)


class FlowRate(MachinePerfusionSimulationExperiment):
    """The rat liver NMP flow study: 6 h at 1, 2 and 3 ml/min/g, with medium changes.

    The simulation of a group is its key (`GROUPS`); a group with medium
    changes has a second simulation `<key>_changes` with the output at the
    times of its changes only, the markers of the changes in the figures.
    """

    #: the selections of the profiles over the zones (`charts()`)
    selections: ClassVar[Sequence[str]] = (
        "time",
        VO2_PER_MASS,
        *(s for _, _, profile in _PROFILES for s in profile),
        *_HMGB1_CELLS,
        *_DAMP_ZONES,
    )

    @override
    def datasets(self) -> dict[str, DataSet]:
        dsets: dict[str, DataSet] = {}
        tables = {
            source: self.load_dataframe(source, STUDY)
            for source in (
                "Enzymes",
                "BloodGas",
                "Bile",
                "Pressure",
                "HMGB1",
                "Histology",
            )
        }
        quantities = [(o.source, o.key) for o in OBSERVABLES] + [
            ("Pressure", "pv"),
            ("HMGB1", "hmgb1_periportal"),
            ("HMGB1", "hmgb1_pericentral"),
            ("Histology", "necrosis_periportal"),
            ("Histology", "necrosis_pericentral"),
        ]
        for source, quantity in quantities:
            df = tables[source]
            for group in GROUPS:
                label = f"{quantity}_{group.data}"
                dsets[label] = self._dataset(group_rows(df, label))
        for (key, source), floor in zip(
            (("hmgb1", "HMGB1"), ("necrosis", "Histology")),
            _THIRDS_SD_FLOOR,
            strict=True,
        ):
            for third in _THIRDS:
                for group in GROUPS:
                    label = f"{key}_{third.key}_{group.data}"
                    rows = group_rows(tables[source], label).copy()
                    rows = rows[rows["sd"].notna()]
                    rows["sd"] = rows["sd"].clip(lower=floor)
                    if key == "necrosis":
                        # the normalized residual of the fit needs a mean above 0
                        rows["mean"] = 100.0 - rows["mean"]
                    dsets[f"fit_{label}"] = self._dataset(rows)
        for group in GROUPS:
            label = f"pv_{group.data}"
            if group.changes:
                rows = group_rows(tables["Pressure"], label)
                minutes = [
                    Q(t.value, unit_text(t.unit)).m_as("min") for t in group.changes
                ]
                dsets[f"{label}_changes"] = self._dataset(
                    rows[np.isin(rows["time"], minutes)]
                )
            dsets[f"vo2_{group.data}"] = self._dataset(
                delivered_oxygen_rows(
                    group_rows(tables["BloodGas"], f"po2_{group.data}"), group.flow
                )
            )
            bile = f"bile_per_g_{group.data}"
            rate, cumulative = bile_tables(
                group_rows(tables["Bile"], bile), animal_rows(tables["Bile"], bile)
            )
            dsets[f"bile_rate_{group.data}"] = self._dataset(rate)
            dsets[f"bile_cum_{group.data}"] = self._dataset(cumulative)
        return dsets

    def liver_weights(self) -> dict[str, float]:
        """Get the median liver weight of every group (g), by the group of the table.

        The weight after the perfusion of `TabIndividuals`, of the animals with
        a weight.

        Raises:
            ValueError: for a weight which is not in g.
        """
        df = self.load_dataframe("TabIndividuals", STUDY)
        weights = df[df["measurement_type"] == "liver weight"].dropna(subset=["value"])
        if set(weights["unit"]) != {"g"}:
            raise ValueError(f"The liver weights are in g, not {set(weights['unit'])}.")
        return {
            str(group): float(values.median())
            for group, values in weights.groupby("group")["value"]
        }

    def warm_ischemia(self) -> dict[str, float]:
        """Get the mean warm ischemia time of every group (min), by the group of the table.

        Raises:
            ValueError: for a time which is not in min.
        """
        df = self.load_dataframe("TabIndividuals", STUDY)
        times = df[df["measurement_type"] == "warm ischemia time"].dropna(
            subset=["value"]
        )
        if set(times["unit"]) != {"min"}:
            raise ValueError(f"The warm ischemia is in min, not {set(times['unit'])}.")
        return {
            str(group): float(values.mean())
            for group, values in times.groupby("group")["value"]
        }

    def _dataset(self, df: pd.DataFrame) -> DataSet:
        """Get a dataset of the rows of a table."""
        return DataSet.from_df(df, self.ureg)

    def _changes(self, group: Group) -> list[float]:
        """Get the times of the medium changes of a group (hr)."""
        return [Q(t.value, unit_text(t.unit)).m_as("hr") for t in group.changes]

    @override
    def simulations(self) -> dict[str, Simulation]:
        weights = self.liver_weights()
        ischemia = self.warm_ischemia()
        sims: dict[str, Simulation] = {}
        for group in GROUPS:
            weight = Q(weights[group.name], "g")
            condition = {
                **self.perfusion_changes(
                    Q(group.flow, "ml/min/g") * weight, weight, self.temperature
                ),
                "WIT": Q(ischemia[group.name], "min"),
            }
            times = self._changes(group)
            changes = self.medium_changes(times, MEDIUM_CHANGE_FRACTION, "hr")
            sims[group.key] = Simulation(
                end=6.0,
                time_unit="hr",
                preinit_changes=condition,
                changes=changes,
                steps=360,
            )
            if times:
                # the states before and after every change, the markers
                sims[f"{group.key}_changes"] = Simulation(
                    end=6.0,
                    time_unit="hr",
                    preinit_changes=condition,
                    changes=changes,
                    times=times,
                )
        return sims

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        """Get the fit mappings: every group and observable, the mean and SD.

        A mapping compares the group mean and SD of an observable with the
        observer of its sampling site (`Observable.site`) in the simulation of
        the group, the bile (collected from the bile duct, no sampling site)
        its cumulative volume per gram of liver; the simulations of the
        markers of the medium changes (`<key>_changes`) are no mappings. Not
        fitted: the hourly bile (fitted as its cumulative volume), the portal
        pressure (no observer). HMGB1 is the positive area of the nuclear stain
        against the retained HMGB1 of the thirds, the necrosis of the histology the
        grade of the Suzuki score as a living fraction (100 - grade) against the living
        fraction of the thirds, both without the animals without an SD and with a floor of the SD
        (`_THIRDS_SD_FLOOR`).
        """
        mappings: dict[str, FitMapping] = {}
        quantities: list[tuple[str, str, str, Tissue, SamplingSite | None]] = [
            (o.key, o.key, o.selection, Tissue.PERFUSATE, o.site) for o in OBSERVABLES
        ]
        quantities.append(("bile", "bile_cum", ids.BILE_PER_MASS, Tissue.BILE, None))
        quantities.append(
            (
                "vo2",
                "vo2",
                VO2_PER_MASS,
                Tissue.NONE,
                SamplingSite.NOT_APPLICABLE,
            )
        )
        for third in _THIRDS:
            quantities += [
                (
                    f"hmgb1_{third.site}",
                    f"fit_hmgb1_{third.key}",
                    f"{HMGB1_AREA}_{third.site}",
                    Tissue.NONE,
                    SamplingSite.NOT_APPLICABLE,
                ),
                (
                    f"necrosis_{third.site}",
                    f"fit_necrosis_{third.key}",
                    ids.alive(third.site),
                    Tissue.NONE,
                    SamplingSite.NOT_APPLICABLE,
                ),
            ]
        for key, dataset, selection, tissue, site in quantities:
            for group in GROUPS:
                mappings[f"fm_{key}_{group.key}"] = FitMapping(
                    self,
                    reference=FitData(
                        self,
                        dataset=f"{dataset}_{group.data}",
                        xid="time",
                        yid="mean",
                        yid_sd="mean_sd",
                        count="count",
                    ),
                    observable=FitData(
                        self, task=f"task_{group.key}", xid="time", yid=selection
                    ),
                    metadata=PerfusionMappingMetaData(
                        tissue=tissue,
                        route=Route.EX_VIVO,
                        dosing=Dosing.PERFUSION,
                        health=Health.HEALTHY,
                        data_type=DataType.MEAN,
                        sampling_site=site,
                        flow=f"{group.flow:g} ml/min/g",
                        medium_changes=len(group.changes),
                        temperature=f"{self.temperature.m_as('degC'):g} degC",
                    ),
                )
        return mappings

    @override
    def figures(self) -> dict[str, Figure]:
        figures = [self._observable_figure(o) for o in OBSERVABLES]
        figures += [
            self._bile_figure(),
            self._uptake_figure(),
            self._pressure_figure(),
            self._thirds_figure(
                "hmgb1",
                "Nuclear HMGB1, the retained positive area",
                "HMGB1+",
                lambda site: f"{HMGB1_AREA}_{site}",
                "sim: retained nuclear HMGB1",
            ),
            self._thirds_figure(
                "necrosis",
                "Necrosis of the histology",
                "Necrosis",
                self._dead_fraction,
                "sim: dead cells",
            ),
        ]
        return self.figures_by_sid(*figures)

    def _figure(self, sid: str, name: str, rows: int = 1) -> tuple[Figure, list[Plot]]:
        """Get a figure with the panels of the flows and of the medium changes.

        The name of the figure is its only title: the renderer has one size of
        the titles, and the condition of a panel is the legend of its groups
        (`PANELS`).
        """
        figure = Figure(
            experiment=self,
            sid=sid,
            name=name,
            num_rows=rows,
            num_cols=len(PANELS),
            settings={"legend_position": "outside"},
        )
        plots = figure.create_plots(xaxis=Axis("time", unit="hr"), legend=True)
        return figure, plots

    def _add_data(self, plot: Plot, label: str, group: Group) -> None:
        """Add the mean and SD of a group."""
        n = int(np.nanmax(self._datasets[label]["count"]))
        plot.add_data(
            dataset=label,
            xid="time",
            yid="mean",
            yid_sd="mean_sd",
            label=f"{group.text} (n={n})",
            color=group.color,
            marker="o",
            linestyle="",
            markersize=7,
        )

    def _add_simulation(
        self,
        plot: Plot,
        group: Group,
        y: str | Callable[[str], Data],
        others: Sequence[str] = (),
    ) -> None:
        """Add the simulation of a group, other sites dashed, the changes marked.

        Args:
            plot: the plot.
            group: the group.
            y: the selection of the observer, or the function of the selections
                of a task (by the id of the task) for a derived quantity.
            others: the selections of other sites, drawn dashed.
        """
        task = f"task_{group.key}"
        if isinstance(y, str):
            plot.add_data(
                task=task,
                xid="time",
                yid=y,
                label=f"Sim {group.text}",
                color=group.color,
                linewidth=2.0,
            )
        else:
            self.add_function(plot, task, y(task), f"Sim {group.text}", group.color)
        # the other sites have no legend entry, a band of a run over the draws has
        for other in () if self.uncertainty is not None else others:
            plot.add_data(
                task=task,
                xid="time",
                yid=other,
                label=None,
                color=group.color,
                linewidth=1.2,
                linestyle="--",
            )
        # the states of a change are markers of one curve, a run over the draws
        # draws bands, which have no markers
        if group.changes and self.uncertainty is None:
            changes = f"task_{group.key}_changes"
            _add_changes(
                plot,
                group,
                x=Data("time", task=changes),
                y=Data(y, task=changes) if isinstance(y, str) else y(changes),
            )

    def _observable_figure(self, o: Observable) -> Figure:
        """Get the figure of an observable with data at a site of the circuit."""
        title = o.title if self.uncertainty is None else f"{o.label} ({o.site.value})"
        figure, plots = self._figure(o.key, title)
        for plot, keys in zip(plots, PANELS, strict=True):
            plot.set_yaxis(o.label, unit=o.unit, min=None if o.key == "ph" else 0)
            for key in keys:
                group = _BY_KEY[key]
                self._add_simulation(plot, group, o.selection, o.others)
                self._add_data(plot, f"{o.key}_{group.data}", group)
        return figure

    def _bile_rate(self, task: str) -> Data:
        """Get the simulated bile rate per gram of liver of a task."""
        mass = ids.mass(self.definition.organ.key)
        return Data(
            index=f"bile_rate_per_mass_{task}",
            function=f"{ids.BILE_RATE} / {mass}",
            variables={
                ids.BILE_RATE: Data(ids.BILE_RATE, task=task),
                mass: Data(mass, task=task),
            },
        )

    def _bile_figure(self) -> Figure:
        """Get the figure of the bile per gram of liver, hourly and cumulative."""
        figure, plots = self._figure(
            "bile",
            "Bile per gram of liver, hourly (at the middle of the hour) and cumulative",
            rows=2,
        )
        for k, plot in enumerate(plots):
            hourly = k < len(PANELS)
            if hourly:
                plot.set_yaxis("Bile rate", unit="μl/g/hr", min=0)
            else:
                plot.set_yaxis("Bile, cumulative", unit="μl/g", min=0)
            for key in PANELS[k % len(PANELS)]:
                group = _BY_KEY[key]
                if hourly:
                    self._add_simulation(plot, group, self._bile_rate)
                    self._add_data(plot, f"bile_rate_{group.data}", group)
                else:
                    self._add_simulation(plot, group, ids.BILE_PER_MASS)
                    self._add_data(plot, f"bile_cum_{group.data}", group)
        return figure

    def _uptake_figure(self) -> Figure:
        """Get the figure of the oxygen uptake per gram of liver.

        The data are the oxygen which the inflow delivers, which the livers take up:
        the outflow samples of the blood gas are no hepatic venous pO2, see
        `delivered_oxygen_rows` and `data/README.md`.
        """
        figure, plots = self._figure(
            "vo2",
            "Oxygen uptake per gram of liver; the data are the oxygen delivered by the "
            "inflow",
        )
        for plot, keys in zip(plots, PANELS, strict=True):
            plot.set_yaxis("Oxygen uptake", unit="mmole/min/kg", min=0)
            for key in keys:
                group = _BY_KEY[key]
                self._add_simulation(plot, group, VO2_PER_MASS)
                self._add_data(plot, f"vo2_{group.data}", group)
        return figure

    def _pressure_figure(self) -> Figure:
        """Get the figure of the portal pressure, data only.

        The medium changes are marked on the group data at their times, drawn
        with the SD of the data, so the markers lie above the points of the
        group.
        """
        figure, plots = self._figure("pv", "Portal vein pressure (data)")
        for plot, keys in zip(plots, PANELS, strict=True):
            plot.set_yaxis("Portal pressure", unit="mmHg", min=0)
            for key in keys:
                group = _BY_KEY[key]
                self._add_data(plot, f"pv_{group.data}", group)
            for key in keys:
                group = _BY_KEY[key]
                if group.changes:
                    dataset = f"pv_{group.data}_changes"
                    _add_changes(
                        plot,
                        group,
                        x=Data("time", dataset=dataset),
                        y=Data("mean", dataset=dataset),
                        yerr=Data("mean_sd", dataset=dataset),
                    )
        return figure

    def _dead_fraction(self, site: str) -> Callable[[str], Data]:
        """Get the function of the dead fraction of the cells of a site by task."""
        alive = ids.alive(site)

        def dead(task: str) -> Data:
            return Data(
                index=f"dead_{site}_{task}",
                function=f"1 - {alive}",
                variables={alive: Data(alive, task=task)},
            )

        return dead

    def _thirds_figure(
        self,
        key: str,
        title: str,
        label: str,
        y: Callable[[str], str | Callable[[str], Data]],
        simulated: str,
    ) -> Figure:
        """Get the figure of a measurement of the thirds against the simulation.

        Args:
            key: the key of the measurement, the id of the figure.
            title: the name of the figure.
            label: the measurement of the axis, with the third of its row.
            y: the selection or function of the task of the simulation of a site.
            simulated: the simulation, in the name of the figure.
        """
        figure, plots = self._figure(key, f"{title} ({simulated})", len(_THIRDS))
        for k, plot in enumerate(plots):
            third = _THIRDS[k // len(PANELS)]
            name = f"{label}, {third.key}"
            plot.set_yaxis(name, unit="%", min=0)
            if plot.yaxis is not None:
                # the unit as a sign: pint names it `percent`
                plot.yaxis.name = f"{name} [%]"
            for group_key in PANELS[k % len(PANELS)]:
                group = _BY_KEY[group_key]
                self._add_simulation(plot, group, y(third.site))
                self._add_data(plot, f"{key}_{third.key}_{group.data}", group)
        return figure

    @override
    def charts(self) -> dict[str, Chart]:
        """Get the overview of the model, the zones of the liver and the lobulus.

        The figure of the zones is the grid of the engine
        (`pkpdsim.zonation.figures.zone_profiles`): a column per group and a
        row per quantity, the oxygen, the ATP and the living fraction at 1, 3
        and 6 h and the dead cells at 2, 4 and 6 h, with the mean and SD of
        HMGB1 and of the necrosis of the histology in the periportal and
        pericentral thirds at the middle of their third (`_thirds_frame`). A
        line is the colour of its group and the style of its time, and a run
        over the draws fills the band of every line. Every figure is a chart
        of sbmlsim.
        """
        zones = zone_profiles(
            self._zone_columns(),
            _ZONE_PROFILES,
            times=PROFILE_TIMES,
            data=self._thirds_frame(),
            time_unit="hr",
        )
        zones.title = (
            "The zones of the liver from periportal (0) to pericentral (1)"
            + band_text(self.uncertainty)
        )
        return {
            "overview": model_overview_figure(),
            "zones": zones,
            "lobulus": self._lobulus_groups_figure(),
            "lobulus_mc": self._lobulus_medium_change_figure(),
        }

    def _zone_columns(self) -> list[ZoneColumn]:
        """Get the column of every group of the figure of the zones."""
        return [
            zone_column(
                self.results[f"task_{group.key}"],
                _ZONE_PROFILES,
                times=PROFILE_TIMES,
                run=self.uncertainty,
                time_unit="hr",
                label=group.text,
                color=group.color,
            )
            for group in GROUPS
        ]

    def _thirds_frame(self) -> pd.DataFrame:
        """Get the measured thirds of the lobulus as the data of the figure of the zones.

        A row per group, measurement, third and time: the mean of the third of
        a group at the middle of its third, with its SD, in the column of the
        group. The three times of a third stand a little apart, so that they
        are told apart; a measurement of one animal has no SD, whose row
        carries a zero (a NaN would reach the limits of the axis of the row,
        which the data enter as the value plus its error).
        """
        rows: list[dict[str, float | str]] = []
        for group in GROUPS:
            for key, text in _THIRDS_DATA:
                for third in _THIRDS:
                    df = self._datasets[f"{key}_{third.key}_{group.data}"]
                    middle = third.middle
                    for _, data in df.iterrows():
                        time = float(data["time"])
                        if time not in HMGB1_TIMES:
                            continue
                        sd = float(data["mean_sd"])
                        rows.append(
                            {
                                "label": _thirds_label(key, text),
                                "time": time,
                                "position": middle + (time - HMGB1_TIMES[1]) * 0.02,
                                "value": float(data["mean"]),
                                "sd": sd if np.isfinite(sd) else 0.0,
                                "column": group.text,
                            }
                        )
        return pd.DataFrame(rows)

    def _lobulus_groups_columns(self) -> list[Column]:
        """Get the columns of the lobulus of the groups, a group at 6 h each."""
        return [
            Column(
                group.text,
                group.color,
                self.results[f"task_{group.key}"],
                _END,
                run=self.uncertainty,
            )
            for group in GROUPS
        ]

    def _lobulus_groups_rows(self) -> tuple[Row, ...]:
        """Get the rows of the lobulus of the groups: the simulated and the measured."""
        by_label = {group.text: group for group in GROUPS}
        return (
            *_LOBULUS_ROWS,
            *(
                self._thirds_row(key, text, cmap, by_label)
                for (key, text), cmap in zip(
                    _THIRDS_DATA, ("Oranges", "Purples"), strict=True
                )
            ),
        )

    def _lobulus_groups_figure(self) -> Chart:
        """Get the gradients of every group at 6 h on the lobulus."""
        return lobulus_figure(
            self._lobulus_groups_columns(),
            self._lobulus_groups_rows(),
            "Gradients of the lobulus at 6 h",
        )

    def _lobulus_medium_change_figure(self) -> Chart:
        """Get the gradients at 3 ml/min/g, with and without a change, by time."""
        groups = (_BY_KEY["q3"], _BY_KEY["q3_mc1"])
        styles = dict(zip(PROFILE_TIMES, _TIME_STYLES, strict=True))
        columns = [
            Column(
                f"{group.text}\n{hours:g} h",
                group.color,
                self.results[f"task_{group.key}"],
                hours,
                style=styles[hours],
                run=self.uncertainty,
            )
            for group in groups
            for hours in PROFILE_TIMES
        ]
        entries: list[tuple[str, str, LineType]] = [
            *((f"{hours:g} h", "0.3", styles[hours]) for hours in PROFILE_TIMES),
            *((group.text, group.color, "solid") for group in groups),
        ]
        return lobulus_figure(
            columns,
            _LOBULUS_ROWS,
            "Medium change at 3 h: 3 ml/min/g with and without the change",
            profile_legend=entries,
        )

    def _thirds_row(
        self, key: str, text: str, cmap: str, groups: Mapping[str, Group]
    ) -> Row:
        """Get the row of a measurement of the thirds at 6 h, its mean on the zones."""

        def measured(column: Column) -> np.ndarray:
            group = groups[column.label]
            values = np.full(_BANDS, np.nan)
            for third in _THIRDS:
                df = self._datasets[f"{key}_{third.key}_{group.data}"]
                values[third.band] = float(df.loc[df["time"] == _END, "mean"].iloc[0])
            return values

        def points(ax: ChartPlot, column: Column) -> None:
            self._thirds_points(ax, groups[column.label], key, times=(_END,))

        simulated = _SIMULATED[key]
        return Row(
            f"{text} (data), {simulated.text} (sim)",
            "%",
            cmap,
            simulated.selections,
            source_unit=simulated.unit,
            transform=simulated.transform,
            lower=0.0,
            map_label=f"{text} [%]\ngrey: not measured",
            measured=measured,
            extra=points,
        )

    def _thirds_points(
        self,
        ax: ChartPlot,
        group: Group,
        key: str,
        times: Sequence[float] = HMGB1_TIMES,
    ) -> None:
        """Draw a measurement of the thirds of a group, the mean and SD by time."""
        for third in _THIRDS:
            df = self._datasets[f"{key}_{third.key}_{group.data}"]
            middle = third.middle
            for _, row in df.iterrows():
                t = float(row["time"])
                if t not in times:
                    continue
                sd = float(row["mean_sd"])
                ax.curve(
                    [middle + (t - HMGB1_TIMES[1]) * 0.02],
                    [row["mean"]],
                    yerr=[sd] if np.isfinite(sd) else None,
                    marker=_HMGB1_MARKERS[t],
                    size=7,
                    color=group.color,
                    marker_edge="black",
                    line="none",
                    error_cap=3,
                )


def _add_changes(
    plot: Plot, group: Group, x: Data, y: Data, yerr: Data | None = None
) -> None:
    """Add the markers of the medium changes of a group to a plot."""
    plot.curve(
        x=x,
        y=y,
        yerr=yerr,
        label=_change_label(group),
        color=group.color,
        marker="v",
        markersize=10,
        markeredgecolor="black",
        linestyle="",
    )


def _change_label(group: Group) -> str:
    """Get the legend label of the markers of the medium changes of a group."""
    times = ", ".join(f"{t.value:g} h" for t in group.changes)
    return f"Medium change{'s' if len(group.changes) > 1 else ''} ({times})"


def bile_tables(
    groups: pd.DataFrame, rows: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Get the bile per gram of a group as a rate and cumulative.

    The bile of a time is the volume of the hour before it (μl/g): as a rate
    (μl/g/hr) at the middle of its hour, and cumulative, the sum of the hours
    of every animal up to the time, with the mean and SD of the animals with
    a value at every hour up to it.

    Args:
        groups: the group rows of the hourly bile per gram.
        rows: the rows of its animals.

    Returns:
        The rate and the cumulative bile, the group rows.

    Raises:
        ValueError: for a bile which is not in μl/g by hours.
    """
    both = pd.concat([groups, rows])
    # the tables write the micro sign (U+00B5), the figures the Greek mu (U+03BC)
    units = {str(unit).replace("\u00b5", "μ") for unit in both["unit"]}
    if units != {"μl/g"} or set(both["time_unit"]) != {"hr"}:
        raise ValueError("The hourly bile per gram is in μl/g at times in hr.")

    def as_rate(df: pd.DataFrame) -> pd.DataFrame:
        out = df.copy()
        out["time"] = out["time"] - _BILE_HOURS / 2.0
        out["unit"] = "μl/g/hr"
        for column in ("value", "mean", "sd"):
            out[column] = out[column] / _BILE_HOURS
        out["comments"] = "the bile of the hour before the time, at its middle"
        return out

    cumulative = rows.sort_values(["individual", "time"]).copy()
    cumulative["value"] = cumulative.groupby("individual")["value"].cumsum(skipna=False)
    cumulative["comments"] = "the bile of the hours up to the time"
    stats = (
        cumulative.dropna(subset=["value"])
        .groupby("time")["value"]
        .agg(["mean", "std", "count"])
    )
    summary = groups.drop_duplicates("time").set_index("time").copy()
    summary = summary.loc[stats.index]
    summary["mean"] = stats["mean"]
    summary["sd"] = stats["std"]
    summary["count"] = stats["count"]
    summary["comments"] = "the bile of the hours up to the time, of the animals"
    summary = summary.reset_index()[groups.columns]
    return as_rate(groups), summary
