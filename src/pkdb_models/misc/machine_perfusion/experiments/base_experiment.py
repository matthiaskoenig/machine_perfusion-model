"""The base of the simulation experiments of the machine perfusion model.

The experiments of the package derive from `MachinePerfusionSimulationExperiment`,
the `PerfusionSimulationExperiment` of pkpdsim with the model object and the
definition of the package: the condition of a simulation is the flow of the
pump, the mass of the liver and the temperature (`perfusion_changes`), its
medium changes are changes of the reservoir at times (`medium_changes`), and the
labels and units of the observables are those of the definition.

The tables of a study have a row per animal (`individual`, `value`) and a row
per group and time (`mean`, `sd`, `count`), both with the label of the
quantity and the group (`<quantity>_<group>`); `group_rows` and `animal_rows`
select them. The oxygen the perfusate delivers, which the livers of the study
take up, is derived from the pO2 of the inflow with `delivered_oxygen_rows`.
"""

from typing import ClassVar

import pandas as pd
from pkpdsim.perfusion.experiment import PerfusionSimulationExperiment
from sbmlsim import Q
from sbmlsim.units import Quantity

from pkdb_models.misc.machine_perfusion import MODEL
from pkdb_models.misc.machine_perfusion.models.definition import (
    DEFINITION,
    TEMPERATURE,
)

__all__ = [
    "O2_SOLUBILITY",
    "MachinePerfusionSimulationExperiment",
    "animal_rows",
    "delivered_oxygen_rows",
    "group_rows",
]

#: the solubility of oxygen of the model at 37 degC (mM/kPa = µmol/ml/kPa, the
#: parameter database of pkpdsim, plasma); the Methods of the study take 0.01056 of
#: water, 10 % more, which the floor of the SD of a derived uptake covers
O2_SOLUBILITY = 0.009464

#: the floor of the SD of a derived uptake, relative to the value: the solubility of
#: the perfusate (water, plasma or saline differ by 10 %) and the extraction, which is
#: almost but not exactly complete
_UPTAKE_SD_FLOOR = 0.1


def group_rows(df: pd.DataFrame, label: str) -> pd.DataFrame:
    """Get the rows of a group of a study table: the mean and SD by time.

    Args:
        df: the table of a source of the study.
        label: the label of the quantity and group, e.g. `alt_flow3_MC`.

    Raises:
        ValueError: if the table has no group row of the label.
    """
    rows = df[(df["label"] == label) & df["individual"].isna()]
    if rows.empty:
        raise ValueError(f"The table has no group rows of the label '{label}'.")
    return rows.sort_values("time").reset_index(drop=True)


def animal_rows(df: pd.DataFrame, label: str) -> pd.DataFrame:
    """Get the rows of the animals of a group of a study table, by animal and time.

    Args:
        df: the table of a source of the study.
        label: the label of the quantity and group, e.g. `alt_flow3_MC`.

    Raises:
        ValueError: if the table has no row of an animal of the label.
    """
    rows = df[(df["label"] == label) & df["individual"].notna()]
    if rows.empty:
        raise ValueError(f"The table has no rows of animals of the label '{label}'.")
    return rows.sort_values(["individual", "time"]).reset_index(drop=True)


def delivered_oxygen_rows(rows: pd.DataFrame, flow: float) -> pd.DataFrame:
    """Get the oxygen a perfusion delivers per g of liver from the pO2 of its inflow.

    The uptake of the livers of the study is the oxygen which the inflow carries,
    `pO2_in * alpha * Q`: the outflow samples of the blood gas are no hepatic venous
    pO2 (`data/README.md`, "The oxygen uptake of the study"), and every rat liver
    perfusion of the literature which measures its outflow extracts 75 to 100 % of the
    dissolved oxygen, with an outflow of 4 to 7 kPa.

    Args:
        rows: the group rows of the pO2 of the inflow of a group (kPa).
        flow: the flow of the perfusion per g of liver (ml/min/g).

    The sample at time 0 is the perfusate before the liver is connected, so it is no
    uptake and is left out.

    Returns:
        The rows after time 0 in µmol/min/g, the SD of the pO2 scaled with the mean and
        a floor of `_UPTAKE_SD_FLOOR`.
    """
    scale = O2_SOLUBILITY * flow
    out = rows[rows["time"] > 0.0].copy()
    for column in ("value", "mean", "median", "sd", "se"):
        if column in out:
            out[column] = scale * out[column]
    out["sd"] = out["sd"].fillna(0.0).clip(lower=_UPTAKE_SD_FLOOR * out["mean"])
    out["measurement_type"] = "oxygen consumption"
    out["unit"] = "µmol/min/g"
    return out


class MachinePerfusionSimulationExperiment(PerfusionSimulationExperiment):
    """The base of the simulation experiments of the machine perfusion model.

    Attributes:
        temperature: the temperature of the perfusions, the `TEMPERATURE` of
            the definition in degC (the unit of the model is `delta_degC`, a
            kelvin step whose number is the temperature in degC, so the
            quantity is the temperature in degC).
    """

    pkpd_model = MODEL
    definition = DEFINITION
    temperature: ClassVar[Quantity] = Q(TEMPERATURE.value, "degC")
