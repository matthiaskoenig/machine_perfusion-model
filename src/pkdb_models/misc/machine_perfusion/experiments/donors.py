"""The donor groups of the study: sex, age and the warm ischemia time.

The second part of the study (the dissertation of Chen 2024, chapter 5.1.4, the
manuscript) perfused livers at the optimized protocol, 3 ml/min/g with half of the
perfusate changed at 3 h, of four donor groups: young males after about 30 min of
warm ischemia (the control), young females (30 min), young males after a short warm
ischemia (sWIT, 20 min) and old males (30 min). Their time courses are the tables
`.FlowRateNMP_Donor<source>.tsv` (`data/convert_donors.py`): ALT, AST, LDH and glucose
hourly, HCO3, K, pH and the pO2 of the inflow and the outflow at 0, 1, 3 and 5 h, the
hourly bile per g and the nuclear HMGB1 of both zones at 2, 4 and 6 h. Every donor is
simulated at the median liver weight before the perfusion and the mean warm ischemia
time of its animals (`.FlowRateNMP_DonorIndividuals.tsv`).

The young males of both warm ischemia times differ only by the warm ischemia, a
mechanism of the model (`models/reperfusion.py`), so their time courses are fit data.
The females and the old males are scenarios, no fit: the factors of `DONORS` (bile
secretion and rate of necrosis) are set by hand, and their data are drawn as
validation. A donor sets its factors on the parameters of the donor of the model
(`f_bile_donor`, `f_nec_donor`, 1 for the young males of the fit), which multiply
the fitted constants, so a run over the draws of the fit draws them for every donor.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import ClassVar, override

import numpy as np
from pkpdsim.metadata import DataType, Dosing, Health, Route, SamplingSite, Tissue
from pkpdsim.perfusion import ids
from sbmlsim import Q
from sbmlsim.data import DataSet
from sbmlsim.fit import FitData, FitMapping
from sbmlsim.plot import Axis, Figure, Plot
from sbmlsim.plot.chart import Chart
from sbmlsim.result.scan import ScanResult
from sbmlsim.simulation import Simulation
from sbmlsim.units import Quantity

from pkdb_models.misc.machine_perfusion.data.convert_donors import GROUP_TEXT
from pkdb_models.misc.machine_perfusion.experiments.base_experiment import (
    MachinePerfusionSimulationExperiment,
    animal_rows,
    delivered_oxygen_rows,
    group_rows,
)
from pkdb_models.misc.machine_perfusion.experiments.flow_rate import bile_tables
from pkdb_models.misc.machine_perfusion.experiments.lobulus import (
    Column,
    Row,
    band_text,
    lobulus_figure,
)
from pkdb_models.misc.machine_perfusion.experiments.palette import (
    DONOR_CONTROL,
    DONOR_FEMALE,
    DONOR_OLD,
    DONOR_SHORT_WIT,
)
from pkdb_models.misc.machine_perfusion.fitting.mapping_collections import (
    PerfusionMappingMetaData,
)
from pkdb_models.misc.machine_perfusion.models.definition import (
    MEDIUM_CHANGE_FRACTION,
    ZONES,
)
from pkdb_models.misc.machine_perfusion.models.reperfusion import (
    BILE_DONOR,
    HMGB1_AREA,
    NECROSIS_DONOR,
    VO2_PER_MASS,
)

__all__ = ["DONORS", "Donor", "DonorGroups"]

STUDY = "FlowRateNMP"
"""The study with the liver and body weights of the animals."""

FLOW = Q(3.0, "ml/min/g")
"""The flow per g of liver of the optimized protocol of the manuscript."""

MEDIUM_CHANGE_HOURS = (3.0,)
"""The medium change of the optimized protocol of the manuscript."""

END = 6.0
"""The end of a perfusion (h)."""


@dataclass(frozen=True)
class Donor:
    """A donor group.

    Attributes:
        key: the key of its simulation.
        text: the donor in a legend.
        color: the colour of the manuscript.
        data: the key of the group in the labels of the tables, e.g. `control`.
        bile_factor: the factor of the bile secretion (`BILE_Vmax`, `BSEP_Vmax`).
        necrosis_factor: the factor of the rate of the necrosis `NEC_k`.
        fitted: whether its data are fit data.
    """

    key: str
    text: str
    color: str
    data: str
    bile_factor: float = 1.0
    necrosis_factor: float = 1.0
    fitted: bool = False


DONORS: tuple[Donor, ...] = (
    Donor("young_male", "Young male (control)", DONOR_CONTROL, "control", fitted=True),
    Donor(
        "young_female",
        "Young female (scenario)",
        DONOR_FEMALE,
        "female",
        bile_factor=1.3,
        necrosis_factor=0.5,
    ),
    Donor("old_male", "Old male (scenario)", DONOR_OLD, "old", bile_factor=0.44),
    Donor(
        "short_wit",
        "Young male, short ischemia",
        DONOR_SHORT_WIT,
        "swit",
        fitted=True,
    ),
)
"""The donors, in the order of the legends (the factors: `TODO.md`, scenarios)."""

#: the time courses of the donors: the quantity of the labels, the table, the
#: observable, the tissue, the sampling site, the floor of the SD
_OBSERVED: tuple[tuple[str, str, str, Tissue, SamplingSite, float], ...] = (
    ("alt", "DonorEnzymes", ids.activity("alt", ids.OUTFLOW), Tissue.PERFUSATE,
     SamplingSite.OUTFLOW, 0.0),
    ("ast", "DonorEnzymes", ids.activity("ast", ids.OUTFLOW), Tissue.PERFUSATE,
     SamplingSite.OUTFLOW, 0.0),
    ("ldh", "DonorEnzymes", ids.activity("ldh", ids.OUTFLOW), Tissue.PERFUSATE,
     SamplingSite.OUTFLOW, 0.0),
    ("glucose", "DonorEnzymes", "[glc_out]", Tissue.PERFUSATE, SamplingSite.OUTFLOW,
     0.0),
    ("hco3", "DonorBloodGas", "[hco3_out]", Tissue.PERFUSATE, SamplingSite.OUTFLOW,
     0.0),
    ("k", "DonorBloodGas", "[k_out]", Tissue.PERFUSATE, SamplingSite.OUTFLOW, 0.0),
    ("ph", "DonorBloodGas", ids.ph(ids.OUTFLOW), Tissue.PERFUSATE,
     SamplingSite.OUTFLOW, 0.0),
    ("po2_inflow", "DonorBloodGas", ids.po2(ids.INFLOW), Tissue.PERFUSATE,
     SamplingSite.INFLOW, 0.0),
    ("hmgb1_periportal", "DonorHMGB1", f"{HMGB1_AREA}_{ids.PERIPORTAL}", Tissue.NONE,
     SamplingSite.NOT_APPLICABLE, 1.0),
    ("hmgb1_pericentral", "DonorHMGB1", f"{HMGB1_AREA}_{ids.PERICENTRAL}",
     Tissue.NONE, SamplingSite.NOT_APPLICABLE, 1.0),
)  # fmt: skip

_OUT = ids.OUTFLOW
_ZONE_IDS: tuple[str, ...] = tuple(ids.zone_id(k) for k in range(1, ZONES + 1))
_CONC = "[{}]"


def _conc(quantity: str, site: str) -> str:
    """Get the selection of the concentration of a quantity at a site."""
    return _CONC.format(ids.species(quantity, site))


_ROWS: tuple[Row, ...] = (
    Row(
        "pO₂ (sinusoid)",
        "kPa",
        "Blues",
        tuple(ids.po2(z) for z in _ZONE_IDS),
    ),
    Row(
        "ATP (cells)",
        "mM",
        "viridis",
        tuple(_conc("atp", ids.cell_site(z)) for z in _ZONE_IDS),
        lower=0.0,
    ),
    Row(
        "Necrosis (dead cells)",
        "%",
        "Reds",
        tuple(ids.alive(z) for z in _ZONE_IDS),
        source_unit="dimensionless",
        transform=lambda alive: 100.0 * (1.0 - alive),
        lower=0.0,
    ),
)

#: the panels of the timecourses: the label, the unit, the selection and the dataset
#: (the oxygen uptake per g of liver, `VO2 / M_li`, in μmol/min/g)
_PANELS: tuple[tuple[str, str, str, str | None], ...] = (
    ("ALT (outflow)", "μkat/l", ids.activity("alt", _OUT), "alt_donor"),
    ("AST (outflow)", "μkat/l", ids.activity("ast", _OUT), "ast_donor"),
    ("LDH (outflow)", "μkat/l", ids.activity("ldh", _OUT), "ldh_donor"),
    ("Glucose (outflow)", "mM", _conc("glc", _OUT), "glucose_donor"),
    ("Bicarbonate (outflow)", "mM", _conc("hco3", _OUT), "hco3_donor"),
    ("pH (outflow)", "dimensionless", ids.ph(_OUT), "ph_donor"),
    ("Potassium (outflow)", "mM", _conc("k", _OUT), "k_donor"),
    # no data: the outflow samples of the blood gas are no hepatic venous pO2, see
    # `data/README.md` and the uptake of `delivered_oxygen_rows`
    ("pO₂ (outflow)", "kPa", ids.po2(_OUT), None),
    ("Cumulative bile", "μl/g", ids.BILE_PER_MASS, "bile_cum_donor"),
    (
        "Nuclear HMGB1, pericentral",
        "%",
        f"{HMGB1_AREA}_{ids.PERICENTRAL}",
        "hmgb1_pericentral_donor",
    ),
    (
        "Nuclear HMGB1, periportal",
        "%",
        f"{HMGB1_AREA}_{ids.PERIPORTAL}",
        "hmgb1_periportal_donor",
    ),
    ("Oxygen uptake", "μmol/min/g", VO2_PER_MASS, "vo2_donor"),
)


class DonorGroups(MachinePerfusionSimulationExperiment):
    """Young male, young female and old male livers at the optimized protocol."""

    #: the selections of the lobulus (`charts`); the data of the figures and
    #: of the fit mappings are selections by themselves
    selections: ClassVar[Sequence[str]] = (
        "time",
        *(s for row in _ROWS for s in row.selections),
    )

    def _individuals(self, donor: Donor, measurement: str) -> list[float]:
        """Get a measurement of the animals of a donor group."""
        df = self.load_dataframe("DonorIndividuals", STUDY)
        rows = df[
            (df["measurement_type"] == measurement)
            & (df["group"] == GROUP_TEXT[donor.data])
        ]
        return [float(v) for v in rows["value"].dropna()]

    def liver_weight(self, donor: Donor) -> Quantity:
        """Get the median liver weight before the perfusion of a donor group."""
        return Q(float(np.median(self._individuals(donor, "liver weight"))), "g")

    def warm_ischemia(self, donor: Donor) -> Quantity:
        """Get the mean warm ischemia time of a donor group."""
        return Q(float(np.mean(self._individuals(donor, "warm ischemia time"))), "min")

    def _condition(self, donor: Donor) -> dict[str, Quantity | float]:
        """Get the condition of a donor: the flow, its liver, ischemia and factors."""
        weight = self.liver_weight(donor)
        condition = dict(
            self.perfusion_changes(FLOW * weight, weight, self.temperature)
        )
        condition["WIT"] = self.warm_ischemia(donor)
        # the factors of the donor on the fitted constants, which stay free for
        # the draws of a run
        condition[BILE_DONOR] = Q(donor.bile_factor, "dimensionless")
        condition[NECROSIS_DONOR] = Q(donor.necrosis_factor, "dimensionless")
        return condition

    @override
    def datasets(self) -> dict[str, DataSet]:
        dsets: dict[str, DataSet] = {}
        tables = {
            source: self.load_dataframe(source, STUDY)
            for source in {source for _, source, *_ in _OBSERVED} | {"DonorBile"}
        }
        for donor in DONORS:
            for key, source, _, _, _, floor in _OBSERVED:
                label = f"{key}_donor_{donor.data}"
                rows = group_rows(tables[source], label).copy()
                if floor:
                    rows["sd"] = rows["sd"].clip(lower=floor)
                dsets[label] = DataSet.from_df(rows, self.ureg)
            dsets[f"vo2_donor_{donor.data}"] = DataSet.from_df(
                delivered_oxygen_rows(
                    group_rows(
                        tables["DonorBloodGas"], f"po2_inflow_donor_{donor.data}"
                    ),
                    FLOW.m_as("ml/min/g"),
                ),
                self.ureg,
            )
            bile = f"bile_per_g_donor_{donor.data}"
            rate, cumulative = bile_tables(
                group_rows(tables["DonorBile"], bile),
                animal_rows(tables["DonorBile"], bile),
            )
            dsets[f"bile_rate_donor_{donor.data}"] = DataSet.from_df(rate, self.ureg)
            dsets[f"bile_cum_donor_{donor.data}"] = DataSet.from_df(
                cumulative, self.ureg
            )
        return dsets

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        """Get the mappings of the young males of both warm ischemia times.

        The females and the old males are scenarios with factors set by hand, their
        data are no fit data.
        """
        quantities = [
            (key, f"{key}_donor", selection, tissue, site)
            for key, _, selection, tissue, site, _ in _OBSERVED
        ]
        quantities.append(
            (
                "bile",
                "bile_cum_donor",
                ids.BILE_PER_MASS,
                Tissue.BILE,
                SamplingSite.NOT_APPLICABLE,
            )
        )
        quantities.append(
            (
                "vo2",
                "vo2_donor",
                VO2_PER_MASS,
                Tissue.NONE,
                SamplingSite.NOT_APPLICABLE,
            )
        )
        mappings: dict[str, FitMapping] = {}
        for donor in DONORS:
            if not donor.fitted:
                continue
            for key, dataset, selection, tissue, site in quantities:
                mappings[f"fm_{key}_{donor.key}"] = FitMapping(
                    self,
                    reference=FitData(
                        self,
                        dataset=f"{dataset}_{donor.data}",
                        xid="time",
                        yid="mean",
                        yid_sd="mean_sd",
                        count="count",
                    ),
                    observable=FitData(
                        self, task=f"task_{donor.key}", xid="time", yid=selection
                    ),
                    metadata=PerfusionMappingMetaData(
                        tissue=tissue,
                        route=Route.EX_VIVO,
                        dosing=Dosing.PERFUSION,
                        health=Health.HEALTHY,
                        data_type=DataType.MEAN,
                        sampling_site=site,
                        flow=f"{FLOW.m_as('ml/min/g'):g} ml/min/g",
                        medium_changes=len(MEDIUM_CHANGE_HOURS),
                        temperature=f"{self.temperature.m_as('degC'):g} degC",
                    ),
                )
        return mappings

    @override
    def simulations(self) -> dict[str, Simulation]:
        return {
            donor.key: Simulation(
                end=END,
                time_unit="hr",
                preinit_changes=self._condition(donor),
                changes=self.medium_changes(
                    MEDIUM_CHANGE_HOURS, MEDIUM_CHANGE_FRACTION, "hr"
                ),
                # one grid: the bands of a run over the draws are over the times
                steps=360,
            )
            for donor in DONORS
        }

    @override
    def figures(self) -> dict[str, Figure]:
        return self.figures_by_sid(self._timecourses_figure())

    @override
    def charts(self) -> dict[str, Chart]:
        """Get the lobulus of the donors, a map the figure model does not draw."""
        return {"lobulus": self._lobulus_figure()}

    def _result(self, donor: Donor) -> ScanResult:
        """Get the result of a donor."""
        return self.results[f"task_{donor.key}"]

    def _timecourses_figure(self) -> Figure:
        """Get the timecourses of the donors with their data (mean and SD).

        A panel per readout, the simulation of every donor, its data and the
        medium change at 3 h, a dotted grey rule over the curves and the data
        (`above`), which the curves of the donors would hide. The panel of the
        pO2 of the outflow, which has no data and room above its curves, carries
        the legend: the donors, the medium change and the data, whose entry is a
        grey marker for the data of every donor. The data of a donor is one
        element, its markers and error bars, so a live figure has one curve of
        it. The fonts are those of the renderer, so the twelve panels fit the
        figure.
        """
        figure = Figure(
            experiment=self,
            sid="timecourses",
            name="Donors at 3 ml/min/g with a medium change at 3 h: young males "
            "fitted, females and old males scenarios" + band_text(self.uncertainty),
            num_rows=3,
            num_cols=4,
            width=17.0,
            height=11.0,
            settings=_TIMECOURSE_SETTINGS,
        )
        for k, (label, unit, selection, dataset) in enumerate(_PANELS):
            keyed = dataset is None
            plot = Plot(
                sid=f"timecourses__plot{k}",
                xaxis=Axis(name="Perfusion time [h]", unit="hr", min=0.0, max=END),
                yaxis=Axis(
                    name=_axis_label(label, unit),
                    unit=unit,
                    min=0.0 if selection == VO2_PER_MASS else None,
                ),
                legend=keyed,
            )
            figure.add_subplot(plot, row=k // 4 + 1, col=k % 4 + 1)
            for donor in DONORS:
                plot.add_data(
                    task=f"task_{donor.key}",
                    xid="time",
                    yid=selection,
                    label=donor.text if keyed else None,
                    color=donor.color,
                    linewidth=2.0,
                )
            if keyed:
                # the entry of the data, which this panel does not draw
                plot.legend_entry(_DATA_TEXT, yerr=True, marker="o")
                continue
            # the data over the curves of every donor
            for donor in DONORS:
                plot.add_data(
                    dataset=f"{dataset}_{donor.data}",
                    xid="time",
                    yid="mean",
                    yid_sd="mean_sd",
                    label=None,
                    color=donor.color,
                    marker="o",
                    linestyle="",
                )
        figure.rule(
            MEDIUM_CHANGE_HOURS[0],
            unit="hr",
            label=_CHANGE_TEXT,
            color="#999999",
            linestyle=":",
            linewidth=1.0,
            above=True,
        )
        return figure

    def _lobulus_figure(self) -> Chart:
        """Get the oxygen, the ATP and the necrosis of the donors at 6 h on the lobulus."""
        columns = [
            Column(
                donor.text, donor.color, self._result(donor), END, run=self.uncertainty
            )
            for donor in DONORS
        ]
        return lobulus_figure(
            columns,
            _ROWS,
            "Lobulus of the donors at 6 h",
        )


_CHANGE_TEXT = "Medium change"
"""The entry of the legend of the medium change."""

_DATA_TEXT = "Data, mean ± SD"
"""The entry of the legend of the data of every donor."""

#: the settings of the timecourses: the fonts of the renderer (title 16, labels
#: 13, ticks 11) and a smaller legend, outside of its panel
_TIMECOURSE_SETTINGS: dict[str, float | str] = {
    "fig_titlesize": 16.0,
    "axes_titlesize": 16.0,
    "axes_labelsize": 13.0,
    "axes_labelweight": "normal",
    "xtick_labelsize": 11.0,
    "ytick_labelsize": 11.0,
    "legend_fontsize": 9.0,
    "legend_position": "outside",
}


def _axis_label(label: str, unit: str) -> str:
    """Get the label of an axis with its unit."""
    return label if unit == "dimensionless" else f"{label} [{unit}]"
