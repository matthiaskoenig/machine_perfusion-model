"""Rat liver perfusions with and without an oxygen carrier, from the literature.

The study of the package (`experiments/flow_rate.py`) perfuses the livers without an
oxygen carrier, so its livers are limited by the oxygen which the perfusate carries in
solution. Published rat liver perfusions at 37 degC with erythrocytes show what a carrier
changes:

- Izamis 2013 (PLoS ONE 8:e69758, PMID 23922793): livers of Lewis rats, fresh (n=11)
  or after 1 h of warm ischemia (n=7), 5 h at 1.8 ml/min/g, 18 to 20 % erythrocytes:
  the oxygen uptake (Figure 1A, digitized, `data/README.md`).
- Claussen 2020 (PLoS ONE 15:e0235635, PMID 32614897): Wistar rats, portal single
  vessel perfusion after cold storage (sNEVLP, n=4), 6 h at 1 ml/min/g, 20 %
  hematocrit: the oxygen uptake of the Results.
- Dondossola 2019 (J Clin Med 8:1918, PMID 31717387): Sprague-Dawley rats after 16 min
  of warm and 30 min of cold ischemia, 2 h at 30 ml/min and 37 degC with DMEM alone
  (n=5) or with human erythrocytes at a hematocrit of 14 % (n=4): the oxygen delivery
  and uptake, the bile and the ATP of the tissue, the same perfusion with and without
  the carrier.
- Dondossola 2024 (Sci Rep 14:6040, PMID 38472309): Sprague-Dawley rats without warm
  ischemia, 4 h at 30 ml/min and 37 degC with the acellular carrier Oxyglobin (bovine
  hemoglobin, 5.5 g/dl, about 22 % as met-hemoglobin), 100 ml with an exchange of 20
  ml/h (n=5): the oxygen delivery and uptake over time, the outflow pO2, the bile and the
  ATP of the tissue. The group of 12 h is not simulated yet: the oxidation of the fatty
  acids of the cells is a fuel beyond the glycogen, and the 12 h would test it
  (TODO.md).
- Tolboom 2009 (Transplantation 87:170, PMID 19155970): Lewis rats, fresh (the control
  group of Tolboom 2007) or after 1 h of warm ischemia (n=6), 1.84 ml/min/g at 37.5 degC
  with rat erythrocytes at a hematocrit of 17.8 % and dialysis, an inlet pO2 of 128
  mmHg: the oxygen uptake over 5 to 6 h and the cumulative bile.
- Nösser 2020 (Tissue Eng Part A 26:57, PMID 31364485): Wistar rats, livers of 14.2 g,
  1.0 ml/min/g with rat erythrocytes at 21 or 37 degC, 80 ml at a hematocrit of 6.7 %
  without dialysis (set-ups B1, B2) or 100 ml at 13.6 % with dialysis (C1, C2), an
  inflow pO2 of 441 mmHg (n=4): the bile rate at 3 and 6 h, medians. The dialysis is not
  modelled, the 9 and 12 h are left out (the oxidative substrate, as above).

A perfusate carries the oxygen in solution (the solubility of the model, its temperature
dependence included) and bound to hemoglobin (`Hb_T`, 0 without a carrier, the Hill curve
`HB_P50`, `HB_n`, `models/reperfusion.py`). Both Izamis 2013 and Claussen 2020 dialyze the
perfusate against a reservoir (`RESERVOIR`), so the small molecules see the whole volume.
The liver weights are not given (`LIVER_MASS`); the rates per gram do not depend on them.
"""

from dataclasses import dataclass
from typing import ClassVar, override

import pandas as pd
from pkpdsim.metadata import DataType, Dosing, Health, Route, SamplingSite, Tissue
from pkpdsim.perfusion import ids
from sbmlsim import Q
from sbmlsim.data import DataSet
from sbmlsim.fit import FitData, FitMapping
from sbmlsim.plot import Axis, Figure, Plot
from sbmlsim.simulation import Simulation

from pkdb_models.misc.machine_perfusion.experiments.base_experiment import (
    MachinePerfusionSimulationExperiment,
    group_rows,
)
from pkdb_models.misc.machine_perfusion.experiments.palette import (
    DONOR_CONTROL,
    DONOR_FEMALE,
    DONOR_OLD,
)
from pkdb_models.misc.machine_perfusion.fitting.mapping_collections import (
    PerfusionMappingMetaData,
)
from pkdb_models.misc.machine_perfusion.models.definition import CIRCUIT, volume
from pkdb_models.misc.machine_perfusion.models.reperfusion import (
    ATP_PER_MASS,
    BILE_RATE_PER_MASS,
    DO2,
    VO2_PER_MASS,
)

__all__ = ["ARMS", "ARMS_CARRIER", "CARRIERS", "HEME_IZAMIS", "OxygenUptake"]

#: μmol of O2 per ml of O2 at standard conditions, the ideal gas of 22.414 l/mol
UMOL_PER_ML = 44.6

#: the solubility of oxygen of the model at 37 degC (mM/kPa, the parameter database)
ALPHA = 0.009464

#: the pO2 of the perfusate of Izamis 2013, about 500 mmHg (kPa, Discussion)
PO2_IZAMIS = 66.7

HEME_IZAMIS = 0.14 / 1.8 * UMOL_PER_ML - ALPHA * PO2_IZAMIS
"""The heme of the perfusate of Izamis 2013 (mM).

The oxygen delivery of the Results (0.14 ml/min/g at 1.8 ml/min/g, 3.47 mM) less the
dissolved oxygen, the hemoglobin saturated at the pO2 of the study.
"""

#: the heme of the perfusate of Dondossola 2019: 4.4 g/dl hemoglobin (Table 1), a heme
#: of 16.1 g/mmol (mM)
HEME_DONDOSSOLA = 44.0 / 16.125

#: the P50 of human erythrocytes (kPa), the 26.6 mmHg of normal human blood, for the
#: human erythrocytes of Dondossola 2019; the rat P50 is the default of the model
P50_HUMAN = 3.55

#: the heme of the Oxyglobin of Dondossola 2024 (mM): 5.5 g/dl (Supplementary Table 1),
#: of which about 22 % is met-hemoglobin (14 % at the priming, 29 % at 4 h), which binds
#: no oxygen
HEME_OXYGLOBIN = 55.0 * (1.0 - 0.22) / 16.125

#: the P50 of Oxyglobin (kPa), 34 mmHg as the product information states it (not read
#: in a primary source); its Hill coefficient is not known, the model keeps that of rat
#: blood
P50_OXYGLOBIN = 4.53

#: the inflow pO2 of Dondossola 2024 (kPa), 261 to 293 mmHg at 4 h (Supplementary
#: Table 1)
PO2_DONDOSSOLA_2024 = 37.0


#: the heme of a perfusate of rat erythrocytes (mM) at a hematocrit (%), a hemoglobin
#: of 33 g/dl of the erythrocytes (the mean corpuscular hemoglobin concentration)
def heme_of_hematocrit(hematocrit: float) -> float:
    """Get the heme (mM) of a hematocrit (%) of rat erythrocytes."""
    return hematocrit / 100.0 * 330.0 / 16.125


#: the inlet pO2 of Tolboom 2009 (kPa), 128.4 mmHg (Results)
PO2_TOLBOOM = 17.1

#: the inflow pO2 of Nösser 2020 (kPa), 441 mmHg at the start (Results)
PO2_NOSSER = 58.8

#: the liver weight of Nösser 2020 (g), 14.15 +- 2.66 g (Methods)
LIVER_MASS_NOSSER = 14.15

#: the bile acids of rat plasma (mM), an estimate of the order of magnitude (no value
#: of rat plasma was read, TODO.md); a perfusate with a fraction of plasma (Izamis 2013
#: and Tolboom 2009 25 %, Claussen 2020 10 %) carries that fraction of it
RAT_PLASMA_BILE_ACIDS = 0.02

#: the taurocholate of the perfusate of Dondossola 2024 (mM): sodium taurocholate 0.2
#: mg/ml (Supplementary Table 2) at 537.7 g/mol
TAUROCHOLATE_DONDOSSOLA_2024 = 0.2 / 537.7 * 1000.0

#: the total volume which the small molecules see (l): the perfusate and the
#: dialysate of Izamis 2013 (55 to 60 ml and 450 ml); the dialysate of Claussen 2020
#: is not given, taken as the same
RESERVOIR = 0.5

#: the mass of the liver (g), not given by the studies, for a rat of 200 to 350 g
LIVER_MASS = 10.0

#: the mass of the livers of Dondossola 2019 (g), rats of 240 to 330 g at 3.65 % of the
#: body weight (the median liver to body weight of the flow study)
LIVER_MASS_DONDOSSOLA = 10.5

#: the volume of the tubing of the circuit (inflow and outflow, `CIRCUIT`), which a
#: perfusate fills besides the reservoir
TUBING = volume(CIRCUIT.tubing_in) + volume(CIRCUIT.tubing_out)

#: the time of a sample of 0 h (hr, 2 min): a sample of the running perfusion; the
#: uptake of the model at the very start is the filling of its cells with oxygen
FIRST_SAMPLE = 2.0 / 60.0

#: the floor of the SD: 10 % of a value (the discrepancies of the digitization and
#: of the model of the carrier) and the rounding of Claussen 2020 to 0.01 ml/min/g
_RELATIVE_FLOOR = 0.1
_ROUNDING_SD = 0.01 * UMOL_PER_ML


@dataclass(frozen=True)
class Arm:
    """A group of a study of the oxygen uptake."""

    key: str
    study: str
    source: str
    label: str
    flow: float
    wit: float
    temperature: float
    end: float
    heme: float
    po2: float
    text: str
    color: str
    p50: float | None = None
    reservoir: float = RESERVOIR
    mass: float = LIVER_MASS
    observed: tuple[Observed, ...] = ()
    exchange: float = 0.0
    bile_acids: float = 0.0


@dataclass(frozen=True)
class Observed:
    """An observable of a group with a carrier: its table, label and time offset (min)."""

    carrier: str
    source: str
    prefix: str
    offset: float = 0.0
    count: int | None = None
    cumulative: bool = False
    """Whether the values are the means of the intervals which end at their times.

    The cumulative value at the end of an interval is the sum of the means of the
    intervals before times their widths, which is what the measurement is (the bile
    which was collected over an interval), and the observable is the cumulative one
    of the model: a mean over an interval and the value of a model at a time are
    only the same where the model is flat over the interval.
    """


@dataclass(frozen=True)
class Carrier:
    """An observable of the groups of Dondossola 2019 with and without a carrier."""

    key: str
    selection: str
    factor: float
    unit: str
    title: str


#: the rewarming of Dondossola 2019 (min): the flow rises from 5 to 30 ml/min in the
#: first 30 min, the normothermic phase of the simulations starts after it; the times
#: of Figure 7 are those of the perfusion
REWARMING = 30.0

CARRIERS: tuple[Carrier, ...] = (
    Carrier("do2", DO2, UMOL_PER_ML * 1e-3, "mmole/min", "Oxygen delivery"),
    Carrier("bile", ids.BILE, 1000.0, "μl", "Cumulative bile"),
    Carrier("atp", ATP_PER_MASS, 1e-3, "mmole/kg", "ATP of the tissue"),
    Carrier("vo2", ids.VO2, UMOL_PER_ML * 1e-3, "mmole/min", "Oxygen uptake"),
    Carrier("po2_out", ids.po2(ids.OUTFLOW), 0.133322, "kPa", "Outflow pO₂"),
    Carrier("vo2_mass", VO2_PER_MASS, UMOL_PER_ML, "mmole/min/kg", "O₂ uptake per g"),
    Carrier("bile_mass", ids.BILE_PER_MASS, 1.0, "μl/g", "Cumulative bile per g"),
    Carrier("bile_rate", BILE_RATE_PER_MASS, 1.0 / 60.0, "μl/min/g", "Bile rate per g"),
)
"""The observables, the factor from the unit of the table into that of the model."""

CARRIER_BY_KEY: dict[str, Carrier] = {carrier.key: carrier for carrier in CARRIERS}

SITES: dict[str, tuple[Tissue, SamplingSite]] = {
    ids.po2(ids.OUTFLOW): (Tissue.PERFUSATE, SamplingSite.OUTFLOW)
}
"""The tissue and the sampling site of an observable which is a sample.

The outflow pO2 is a sample of the perfusate which leaves the liver; every
other observable of a study with a carrier is a quantity of the whole organ
(its uptake, its delivery, its bile, the ATP of its tissue), which no sample
measures (`Tissue.NONE`, `SamplingSite.NOT_APPLICABLE`).
"""

_OBSERVED_2019: tuple[Observed, ...] = (
    Observed("do2", "Table2", "do2"),
    Observed("vo2", "Fig7B", "vo2", REWARMING),
    Observed("bile", "Table2", "bile"),
    Observed("atp", "Table2", "atp"),
)
"""The observables of Dondossola 2019; the times of Figure 7 are those of the perfusion."""

_OBSERVED_2024: tuple[Observed, ...] = (
    Observed("do2", "Fig1", "do2"),
    Observed("vo2", "Fig1", "vo2"),
    Observed("po2_out", "TabS1", "po2_out"),
    Observed("bile", "Text", "bile_cum"),
    Observed("atp", "Fig4A", "atp"),
)
"""The observables of Dondossola 2024, times from the start of the normothermia."""

_OBSERVED_TOLBOOM: tuple[Observed, ...] = (
    Observed("vo2_mass", "Fig1", "our", count=11),
    Observed("bile_mass", "Fig1", "bile_cum", count=11),
)
"""The observables of Tolboom 2009, the bile in mg/g taken as μl/g.

The figure gives the SE; the controls (fresh livers, 6 h of perfusion) are 11 livers
(Results), the warm ischemic livers 6 (their count in the table).
"""

_OBSERVED_NOSSER: tuple[Observed, ...] = (
    Observed("bile_mass", "Fig4", "bile", cumulative=True),
)
"""The bile of Nösser 2020 in mg/h/g, taken as μl/h/g.

The bile is collected over every 3 h, so the value at 3 and 6 h is the mean of the
interval before. The mean of an interval is the cumulative bile at its end
(`Observed.cumulative`): the model secretes the initial bile salts of its cells over
the first hours, so its rate at the middle of an interval is far from its mean over
the interval.
"""

ARMS: tuple[Arm, ...] = (
    Arm(
        "izamis_fresh", "Izamis2013", "Fig1A", "our_fresh", 1.8, 0.0, 37.5, 5.0,
        HEME_IZAMIS, PO2_IZAMIS, "fresh (Izamis 2013)", DONOR_CONTROL,
        bile_acids=0.25 * RAT_PLASMA_BILE_ACIDS,
    ),
    Arm(
        "izamis_wi", "Izamis2013", "Fig1A", "our_wi", 1.8, 60.0, 37.5, 5.0,
        HEME_IZAMIS, PO2_IZAMIS, "1 h warm ischemia (Izamis 2013)", DONOR_FEMALE,
        bile_acids=0.25 * RAT_PLASMA_BILE_ACIDS,
    ),
    Arm(
        "claussen", "Claussen2020", "Text", "our_snevlp", 1.0, 0.0, 37.0, 6.0,
        HEME_IZAMIS, PO2_IZAMIS, "cold stored (Claussen 2020)", DONOR_OLD,
        bile_acids=0.1 * RAT_PLASMA_BILE_ACIDS,
    ),
)  # fmt: skip
"""The groups with the uptake, the warm ischemia in min and the end in h."""

ARMS_CARRIER: tuple[Arm, ...] = (
    Arm(
        "dondossola_dmem", "Dondossola2019", "Table2", "dmem",
        30.0 / LIVER_MASS_DONDOSSOLA, 16.0, 37.0, 2.0, 0.0, 72.0,
        "no carrier (DMEM)", DONOR_OLD, reservoir=0.1, mass=LIVER_MASS_DONDOSSOLA,
        observed=_OBSERVED_2019,
    ),
    Arm(
        "dondossola_blood", "Dondossola2019", "Table2", "blood",
        30.0 / LIVER_MASS_DONDOSSOLA, 16.0, 37.0, 2.0, HEME_DONDOSSOLA, 59.5,
        "human erythrocytes", DONOR_FEMALE, P50_HUMAN, 0.1, LIVER_MASS_DONDOSSOLA,
        observed=_OBSERVED_2019,
    ),
    Arm(
        "dondossola24_4h", "Dondossola2024", "", "nmp4h", 30.0 / 15.1, 0.0, 37.0, 4.0,
        HEME_OXYGLOBIN, PO2_DONDOSSOLA_2024, "Oxyglobin, 4 h", DONOR_CONTROL,
        P50_OXYGLOBIN, 0.1, 15.1, _OBSERVED_2024, 0.2, TAUROCHOLATE_DONDOSSOLA_2024,
    ),
    Arm(
        "tolboom_control", "Tolboom2009", "", "control", 1.84, 0.0, 37.5, 6.0,
        heme_of_hematocrit(17.8), PO2_TOLBOOM, "fresh (Tolboom 2009)", DONOR_CONTROL,
        observed=_OBSERVED_TOLBOOM, bile_acids=0.25 * RAT_PLASMA_BILE_ACIDS,
    ),
    Arm(
        "tolboom_wi", "Tolboom2009", "", "wi", 1.84, 60.0, 37.5, 5.0,
        heme_of_hematocrit(17.8), PO2_TOLBOOM, "1 h warm ischemia (Tolboom 2009)",
        DONOR_FEMALE, observed=_OBSERVED_TOLBOOM,
        bile_acids=0.25 * RAT_PLASMA_BILE_ACIDS,
    ),
    Arm(
        "nosser_b1", "Nosser2020", "", "B1", 1.0, 0.0, 21.0, 6.0,
        heme_of_hematocrit(6.7), PO2_NOSSER, "21 °C, Hct 6.7 % (B1)", DONOR_OLD,
        None, 0.08, LIVER_MASS_NOSSER, _OBSERVED_NOSSER,
    ),
    Arm(
        "nosser_b2", "Nosser2020", "", "B2", 1.0, 0.0, 37.0, 6.0,
        heme_of_hematocrit(6.7), PO2_NOSSER, "37 °C, Hct 6.7 % (B2)", DONOR_FEMALE,
        None, 0.08, LIVER_MASS_NOSSER, _OBSERVED_NOSSER,
    ),
    Arm(
        "nosser_c1", "Nosser2020", "", "C1", 1.0, 0.0, 21.0, 6.0,
        heme_of_hematocrit(13.6), PO2_NOSSER, "21 °C, Hct 13.6 % (C1)", DONOR_CONTROL,
        None, 0.1, LIVER_MASS_NOSSER, _OBSERVED_NOSSER,
    ),
    Arm(
        "nosser_c2", "Nosser2020", "", "C2", 1.0, 0.0, 37.0, 6.0,
        heme_of_hematocrit(13.6), PO2_NOSSER, "37 °C, Hct 13.6 % (C2)", DONOR_FEMALE,
        None, 0.1, LIVER_MASS_NOSSER, _OBSERVED_NOSSER,
    ),
)  # fmt: skip
"""The groups with and without a carrier, the pO2 and the heme of their perfusates.

Dondossola 2019: the pO2 and Hb of Table 1; the warm ischemia of both groups is 16 min
(from the end of the flush in situ to the cold storage, Results). Dondossola 2024: the
liver weight at the start is the weight at the end plus its loss during the perfusion
(14.2 + 0.9 g, Results), the exchange of 20 ml/h of the 100 ml is an
hourly change of 20 %. The cold storage of either study is not modelled.
"""


class OxygenUptake(MachinePerfusionSimulationExperiment):
    """Rat liver perfusions of the literature with and without an oxygen carrier."""

    selections: ClassVar = (
        "time",
        VO2_PER_MASS,
        ids.VO2,
        DO2,
        ATP_PER_MASS,
        ids.BILE,
        ids.po2(ids.OUTFLOW),
        ids.BILE_PER_MASS,
        BILE_RATE_PER_MASS,
    )

    @override
    def datasets(self) -> dict[str, DataSet]:
        dsets: dict[str, DataSet] = {}
        for arm in ARMS:
            df = self.load_dataframe(arm.source, arm.study)
            dsets[f"our_{arm.key}"] = DataSet.from_df(
                self._uptake_rows(df, arm), self.ureg
            )
        for arm in ARMS_CARRIER:
            for observed in arm.observed:
                df = self.load_dataframe(observed.source, arm.study)
                rows = self._carrier_rows(df, observed, arm)
                dsets[f"{observed.carrier}_{arm.key}"] = DataSet.from_df(
                    rows, self.ureg
                )
        return dsets

    @staticmethod
    def _uptake_rows(df: pd.DataFrame, arm: Arm) -> pd.DataFrame:
        """Get the rows of an uptake in μmol/min/g, with the floor of the SD."""
        rows = group_rows(df, arm.label).copy()
        rows["time"] = rows["time"].where(rows["time"] > 0, FIRST_SAMPLE)
        rows["mean"] = rows["mean"] * UMOL_PER_ML
        rows["sd"] = (rows["sd"] * UMOL_PER_ML).fillna(_ROUNDING_SD)
        rows["sd"] = rows["sd"].clip(lower=_RELATIVE_FLOOR * rows["mean"])
        rows["unit"] = "μmol/min/g"
        return rows

    @staticmethod
    def _carrier_rows(df: pd.DataFrame, observed: Observed, arm: Arm) -> pd.DataFrame:
        """Get the values of a group in the unit of the model, the SD of its SEM.

        A table gives the SD or the SEM; without either the SD is the floor of 10 %.
        The time of a sample at the start is that of the first sample.
        """
        carrier = CARRIER_BY_KEY[observed.carrier]
        rows = group_rows(df, f"{observed.prefix}_{arm.label}").copy()
        per_hour = 60.0 if rows["time_unit"].iloc[0] == "min" else 1.0
        rows["time"] = rows["time"] - observed.offset * per_hour / 60.0
        rows = rows[(rows["time"] >= 0) & (rows["time"] <= arm.end * per_hour)].copy()
        rows["mean"] = pd.to_numeric(rows["mean"], errors="coerce").fillna(
            pd.to_numeric(rows["median"], errors="coerce")
        )
        if observed.cumulative:
            hours = rows["time"] / per_hour
            widths = hours.diff().fillna(hours)
            rows["mean"] = (rows["mean"] * widths).cumsum()
        rows["time"] = rows["time"].clip(lower=FIRST_SAMPLE * per_hour)
        count = pd.to_numeric(rows["count"], errors="coerce")
        if observed.count is not None:
            count = count.fillna(float(observed.count))
        count = count.fillna(1.0)
        rows["count"] = count.astype(int)
        sd = pd.to_numeric(rows["sd"], errors="coerce")
        se = pd.to_numeric(rows["se"], errors="coerce") * count.pow(0.5)
        rows["mean"] = rows["mean"] * carrier.factor
        rows["sd"] = (sd.fillna(se) * carrier.factor).fillna(0.0)
        rows["sd"] = rows["sd"].clip(lower=_RELATIVE_FLOOR * rows["mean"].abs())
        rows["unit"] = carrier.unit
        return rows

    @override
    def simulations(self) -> dict[str, Simulation]:
        sims: dict[str, Simulation] = {}
        for arm in (*ARMS, *ARMS_CARRIER):
            mass = Q(arm.mass, "g")
            condition = self.perfusion_changes(
                Q(arm.flow, "ml/min/g") * mass, mass, Q(arm.temperature, "degC")
            )
            changes = {
                **condition,
                "WIT": Q(arm.wit, "min"),
                "V_res": Q(arm.reservoir, "l") - TUBING,
                "Hb_T": Q(arm.heme, "mM"),
                "pO2_target": Q(arm.po2, "kPa"),
                "tca_fresh": Q(arm.bile_acids, "mM"),
            }
            if arm.p50 is not None:
                changes["HB_P50"] = Q(arm.p50, "kPa")
            exchanges = (
                self.medium_changes(
                    [float(h) for h in range(1, int(arm.end))], arm.exchange, "hr"
                )
                if arm.exchange
                else []
            )
            sims[arm.key] = Simulation(
                end=arm.end, time_unit="hr", preinit_changes=changes, changes=exchanges
            )
        return sims

    def _metadata(
        self,
        arm: Arm,
        sampled: tuple[Tissue, SamplingSite] = (
            Tissue.NONE,
            SamplingSite.NOT_APPLICABLE,
        ),
    ) -> PerfusionMappingMetaData:
        """Get the metadata of a mapping of a group, see `SITES` for `sampled`."""
        tissue, site = sampled
        return PerfusionMappingMetaData(
            tissue=tissue,
            route=Route.EX_VIVO,
            dosing=Dosing.PERFUSION,
            health=Health.HEALTHY,
            data_type=DataType.MEAN,
            sampling_site=site,
            flow=f"{arm.flow:g} ml/min/g",
            medium_changes=int(arm.end) - 1 if arm.exchange else 0,
            temperature=f"{arm.temperature:g} degC",
        )

    def _mapping(self, dataset: str, arm: Arm, selection: str) -> FitMapping:
        """Get the mapping of a dataset on the observable of the simulation of a group."""
        return FitMapping(
            self,
            reference=FitData(
                self,
                dataset=dataset,
                xid="time",
                yid="mean",
                yid_sd="mean_sd",
                count="count",
            ),
            observable=FitData(self, task=f"task_{arm.key}", xid="time", yid=selection),
            metadata=self._metadata(
                arm, SITES.get(selection, (Tissue.NONE, SamplingSite.NOT_APPLICABLE))
            ),
        )

    @override
    def fit_mappings(self) -> dict[str, FitMapping]:
        mappings = {
            f"fm_our_{arm.key}": self._mapping(f"our_{arm.key}", arm, VO2_PER_MASS)
            for arm in ARMS
        }
        for arm in ARMS_CARRIER:
            for observed in arm.observed:
                key = f"{observed.carrier}_{arm.key}"
                selection = CARRIER_BY_KEY[observed.carrier].selection
                mappings[f"fm_{key}"] = self._mapping(key, arm, selection)
        return mappings

    @override
    def figures(self) -> dict[str, Figure]:
        return self.figures_by_sid(
            self._uptake_figure(),
            self._carrier_figure(
                "carrier",
                "Perfusion with and without erythrocytes (Dondossola 2019)",
                "Dondossola2019",
            ),
            self._carrier_figure(
                "oxyglobin",
                "Perfusion with Oxyglobin for 4 h (Dondossola 2024)",
                "Dondossola2024",
            ),
            self._carrier_figure(
                "warm_ischemia",
                "Fresh and warm ischemic livers with erythrocytes (Tolboom 2009)",
                "Tolboom2009",
            ),
            self._carrier_figure(
                "temperature",
                "Bile at 21 and 37 °C with erythrocytes (Nösser 2020)",
                "Nosser2020",
            ),
        )

    def _uptake_figure(self) -> Figure:
        """Get the figure of the oxygen uptake with a carrier."""
        figure = Figure(
            experiment=self,
            sid="oxygen_uptake",
            name="Oxygen uptake of perfused rat livers with a carrier",
            num_rows=1,
            num_cols=1,
            settings={"legend_position": "outside"},
        )
        plot = figure.create_plots(xaxis=Axis("time", unit="hr"), legend=True)[0]
        plot.set_yaxis("O₂ uptake", unit="mmole/min/kg")
        for arm in ARMS:
            self._add(plot, f"our_{arm.key}", arm, VO2_PER_MASS)
        return figure

    def _carrier_figure(self, sid: str, name: str, study: str) -> Figure:
        """Get the figure of the groups of a study with a carrier, a plot per observable.

        The plots of the observables in rows of two, which share the groups of
        the study: one legend per row, right of the row (`legend_scope`), so
        two plots and their legend fit the width of a figure and a plot does not
        take a row of its own.
        """
        arms = [arm for arm in ARMS_CARRIER if arm.study == study]
        keys = [
            c.key for c in CARRIERS if any(o.carrier == c.key for o in arms[0].observed)
        ]
        columns = min(len(keys), 2)
        figure = Figure(
            experiment=self,
            sid=sid,
            name=name,
            num_rows=-(-len(keys) // columns),
            num_cols=columns,
            settings={"legend_position": "outside", "legend_scope": "row"},
        )
        # a plot per observable, the last row of an odd number of them half
        plots = [
            Plot(sid=f"{sid}__plot{k}", xaxis=Axis("time", unit="hr"), legend=True)
            for k in range(len(keys))
        ]
        figure.add_plots(plots)
        for plot, key in zip(plots, keys, strict=True):
            carrier = CARRIER_BY_KEY[key]
            # the observable is the axis, the study the name of the figure: one
            # title, the renderer has one size of the titles
            plot.set_yaxis(carrier.title, unit=carrier.unit)
            for arm in arms:
                self._add(plot, f"{key}_{arm.key}", arm, carrier.selection)
        return figure

    @staticmethod
    def _add(plot: Plot, dataset: str, arm: Arm, selection: str) -> None:
        """Add the data and the simulation of a group to a plot."""
        plot.add_data(
            dataset=dataset,
            xid="time",
            yid="mean",
            yid_sd="mean_sd",
            label=arm.text,
            color=arm.color,
            marker="o",
            linestyle="",
        )
        plot.add_data(
            task=f"task_{arm.key}",
            xid="time",
            yid=selection,
            label=f"sim: {arm.text}",
            color=arm.color,
        )
