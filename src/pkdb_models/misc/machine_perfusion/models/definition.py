"""The definition of the machine perfusion model on the library `pkpdsim.perfusion`.

The rat liver in the circuit of the NMP flow study (`data/FlowRateNMP`, the
protocol in `data/README.md`): the pump drives the perfusate at its total flow
(the flow per g of liver of a group times the weight of the liver) from the
reservoir through the
inflow tubing with the membrane oxygenator, the portal vein (the single inflow
of the rat setup), the liver and the outflow tubing back into the reservoir.
The liver is a chain of `ZONES` zones in series from periportal to
pericentral, so that oxygen, glucose, ATP and the damage form the gradients
along the sinusoid which the periportal and pericentral HMGB1 of the study
show. The damage is the reperfusion injury of `models/reperfusion.py`: what the
hypoxic and the dying cells release into the recirculating perfusate reaches
every zone again and, together with the oxygen gradient, drives the ROS and the
necrosis (the circuit and the core of the library extended). The circuit, the perfusate, the liver and the constants of its cellular
core are the defaults of the parameter database of pkpdsim
(`tables/perfusion.toml`; the experiments set the flow of their group), the
rest assumed (`ModelChoice`, the open questions of the study in `TODO.md`),
but for the perfusate of 500 ml of the protocol, of which the reservoir holds
what the tubing does not (`CIRCUIT`), the medium change of half of it
(`MEDIUM_CHANGE_VOLUME`), the CO2 of the carbogen of the oxygenator, and the
constants which the adopted fit of the study gives (`models/fits.py`): the
constants of the core of `FITTED_CORE` and the glycogen of the cells at the start
(`CORE`); the bicarbonate, potassium and pH of the fresh perfusate are the means of the
groups at 0 h (`PERFUSATE`). The intervals of the
fit are 1D cost scans without re-optimization (`models/fits.py`).

The liver of the model is the whole organ. Its many sinusoids are parallel and
alike, so they are lumped into one chain: every zone has 1/`ZONES` of the cell
and vascular volume of the whole liver (`M_li/rho_li`) and carries the whole
pump flow, and the bile of the zones adds up to the bile of the liver. A
fraction of the liver with the same fraction of the flow and of the perfusate
gives the same concentrations and per gram the same bile
(`tests/test_machine_perfusion.py`), so a flow per g of liver times the liver
weight is the correct inflow. The reservoir, the tubing and the oxygenator are
the devices of the study and do not scale with the liver.

The groups of the study differ only by their flow, their medium changes and
their liver weight; the experiments set them as the condition of a simulation
(`pkpdsim.perfusion.experiment.PerfusionSimulationExperiment`).
"""

import dataclasses

from pkpdsim.perfusion import (
    Circuit,
    CoreParameters,
    LiverOrgan,
    Perfusate,
    PerfusionDefinition,
)
from pkpdsim.sbml.units import OrganUnits, U
from pkpdsim.sbml.values import FrozenMap, Value, fitted, unit_text
from pkpdsim.species import Species
from pkpdsim.templates import creators, terms_of_use
from sbmlsim import Q
from sbmlsim.units import Quantity
from sbmlutils.factory.units import UnitDefinition

from pkdb_models.misc.machine_perfusion.models.fits import SCAN, parameter
from pkdb_models.misc.machine_perfusion.models.reperfusion import (
    BILE_ACIDS,
    DAMP,
    HBO2,
    reperfusion_unit,
)

__all__ = [
    "CIRCUIT",
    "CORE",
    "DEFINITION",
    "FITTED_CORE",
    "MEDIUM_CHANGE_FRACTION",
    "MEDIUM_CHANGE_VOLUME",
    "PERFUSATE",
    "PERFUSATE_VOLUME",
    "PROTOCOL",
    "REPERFUSION_VALUES",
    "TEMPERATURE",
    "ZONES",
    "volume",
]

ZONES = 20
"""The zones of the liver, from periportal to pericentral.

The zones discretize the sinusoid. The injury of the hypoxic front depends on the
zone count: with the sharp threshold of the former model the pericentral living
fraction at 3 ml/min/g was 0.31, 0.21, 0.17 and 0.15 with 10, 15, 20 and 30 zones;
the hypoxia is now a smooth switch and the necrosis follows the injury with a delay,
and 20 zones are the resolution of the fit (a model choice, see TODO.md).
"""

#: the protocol of the study, the source of the values it gives (the source
#: key of the parameter database is `ModelChoice`, since the dissertation is not
#: a source of pkpdsim; the protocol in `data/README.md`)
PROTOCOL = (
    "the protocol of the study: Chen X., Ischemia-reperfusion injury in a rat "
    "model of normothermic oxygenated machine perfusion and liver transplantation, "
    "Dr. med. dissertation, Friedrich-Schiller-Universitaet Jena, 2024"
)

TEMPERATURE = Value(
    37.0,
    OrganUnits.delta_degC,
    "ModelChoice",
    f"the temperature of the normothermic machine perfusion (NMP), {PROTOCOL}, "
    "chapter 4.1.3",
)
"""The temperature of the perfusion."""

PERFUSATE_VOLUME = Value(
    500.0,
    OrganUnits.ml,
    "ModelChoice",
    f"the perfusate of a perfusion, 400 ml of Williams E medium with 100 ml of "
    f"fetal bovine serum, {PROTOCOL}, chapter 4.1.3",
)
"""The volume of the perfusate of the circuit (ml)."""


def volume(value: Value) -> Quantity:
    """Get a volume of the definition as a quantity, in the unit of its value."""
    return Q(value.value, unit_text(value.unit))


def _reservoir() -> Circuit:
    """Get the circuit: the database, the reservoir the perfusate the tubing leaves."""
    circuit = Circuit.default()
    circuit = dataclasses.replace(
        circuit,
        oxygenator_k=fitted(
            parameter("k_oxy", U.per_min),
            notes=f"Fitted (fit NMP); its interval is a {SCAN}. The rate of the "
            "oxygenator is not in the protocol.",
        ),
    )
    tubing = volume(circuit.tubing_in) + volume(circuit.tubing_out)
    reservoir = (volume(PERFUSATE_VOLUME) - tubing).m_as("ml")
    return dataclasses.replace(
        circuit,
        flow=Value(
            circuit.flow.value,
            circuit.flow.unit,
            "ModelChoice",
            f"the total flow of the pump of the model as built "
            f"({circuit.flow.value:g} ml/min, the default of the database); the "
            "experiments set it to the portal flow per g of liver of their group "
            f"(1, 2 or 3 ml/min/g, {PROTOCOL}, chapter 4.2.1) times the liver "
            "weight of the group",
        ),
        reservoir=Value(
            reservoir,
            OrganUnits.ml,
            "ModelChoice",
            f"derived: the perfusate of {PERFUSATE_VOLUME.value:g} ml of the "
            f"protocol ({PROTOCOL}) less the inflow and outflow tubing of the "
            f"circuit ({circuit.tubing_in.value:g} and "
            f"{circuit.tubing_out.value:g} ml, assumed), which the protocol does "
            "not give",
        ),
        pco2_gas=Value(
            5.066,
            OrganUnits.kPa,
            "ModelChoice",
            "the pCO2 of the sweep gas of the oxygenator, carbogen of 95 % O2 and "
            f"5 % CO2 ({PROTOCOL}, chapter 4.1.3), 5 % of 101.325 kPa (a dry gas "
            "at sea level, a model choice)",
        ),
    )


CIRCUIT = _reservoir()
"""The circuit of the study: the parameter database, the reservoir of the protocol.

The reservoir holds the perfusate of the protocol (`PERFUSATE_VOLUME`) less the
tubing, the sweep gas of the oxygenator is the carbogen of the protocol. The
total pump flow `Q_pump` of the build is the 3 ml/min of the database, whose
note says that every experiment sets it to the flow per g of its group times
the liver weight of the group.
"""

MEDIUM_CHANGE_VOLUME = Value(
    250.0,
    OrganUnits.ml,
    "ModelChoice",
    "the perfusate replaced by a medium change, half of the perfusate of "
    f"{PERFUSATE_VOLUME.value:g} ml, with fresh, pre-warmed and pre-equilibrated "
    f"medium, {PROTOCOL}, chapters 3 and 4.2.1",
)
"""The volume of the fresh perfusate of a medium change (ml)."""


MEDIUM_CHANGE_FRACTION: float = (
    volume(MEDIUM_CHANGE_VOLUME) / volume(CIRCUIT.reservoir)
).m_as("dimensionless")
"""The fraction of the reservoir which a medium change replaces, 250 of 480 ml.

Both volumes are quantities, so a volume in another unit gives the same fraction.
"""

FITTED_CORE: tuple[str, ...] = (
    "GLCIM_Vmax",
    "GLGP_Vmax",
    "GLC2PYR_Vmax",
    "ATPU_Vmax",
    "NEC_k",
    "ROSP_Vmax",
    "ALT_content",
    "AST_content",
    "LDH_content",
    "BILE_Vmax",
    "BILE_Km_atp",
    "GLC2PYR_Ki_atp",
)
"""The constants of the cellular core which the adopted fit `NMP` gives."""


_RIDGES: dict[str, str] = {
    "GLCIM_Vmax": "the other capacities of the exchange (saturating)",
    "GLC2PYR_Vmax": "GLC2PYR_Ki_atp",
    "GLC2PYR_Ki_atp": "GLC2PYR_Vmax",
    "HMGB1X_k": "DAMP_Km (only the signal relative to DAMP_Km counts)",
    "DAMP_content": "DAMP_Km (only the signal relative to DAMP_Km counts)",
    "DAMP_Km": "HMGB1X_k and DAMP_content",
    "BILE_Vmax": "BILE_Km_atp",
    "BILE_Km_atp": "BILE_Vmax",
}
"""The fitted constants in a direction which the data leave undetermined, the other side.

The Fisher information of the fit is not of full rank (rank 34 of 35): a capacity of an exchange
which saturates fits at any larger value, the glycolysis, the TCA cycle, the
damage signal, the ROS production and the bile are each a rate against a partner,
so a constant moves along with its partner at almost the same cost
(`models/fits.py`).
"""


def _note(pid: str) -> str:
    """Get the notes of a fitted constant: its interval and its ridge."""
    note = f"Fitted (fit NMP); its interval is a {SCAN}."
    if pid in _RIDGES:
        note += (
            f" On a ridge with {_RIDGES[pid]} which the data leave undetermined "
            "(the Fisher information is not of full rank), so the interval is far too "
            "narrow."
        )
    return note


#: the Michaelis constant of oxygen of the ROS production, 0.05 mM of the IRI model
#: (`pkdb_models/tpm/iri`, version 6, about 5 kPa at 37 degC) of a cell in equilibrium
#: with the plasma times the partition of 2.62 (0.131 mM in the cells), in place of the
#: 0.001 mM of the database:
#: the cells of the zones which the oxygen no longer reaches keep a finite rate, and
#: the integration of the zones around the anoxic front stays tractable
_IRI_KM_O2 = Value(
    0.131,
    U.mM,
    "ModelChoice",
    "derived: the Km of oxygen of the ROS production of the IRI model "
    "(pkdb_models/tpm/iri, version 6), 0.05 mM of a cell in equilibrium with the "
    "plasma, times the partition cells/plasma of 2.62, Kassissia 1992 (PMID 1505920)",
)

#: the K0.5 of the oxygen uptake of rat hepatocytes, 5.6 mmHg (Balis 1999), as the
#: oxygen of the plasma (0.0071 mM at the solubility of the database) in the cells
#: by the partition cells/plasma of 2.62 (Kassissia 1992)
_OXPHOS_KM_O2 = Value(
    0.0186,
    U.mM,
    "ModelChoice",
    "derived: the K0.5 of the oxygen uptake of rat hepatocytes, 5.6 mmHg, Balis 1999, "
    "at the solubility of the database, times the partition cells/plasma of 2.62, "
    "Kassissia 1992 (PMID 1505920)",
)

#: the maximal oxygen uptake of the rat liver, umol/min per g of liver: perfused rat
#: livers with a carrier take up 3.5 to 3.9 umol/min/g in the first hours (Dondossola
#: 2019, Figure 7B, PMID 31717387; Dondossola 2024, Figure 1A, PMID 38472309; Ly 2025,
#: Table 2, PMID 40386942), above the 3.0 umol/min/g of isolated rat hepatocytes (0.43
#: nmol/s per 10^6 cells, Balis 1999, PMID 10935754, at 117 * 10^6 hepatocytes per g,
#: Sohlenius-Sternbeck 2006, PMID 16930941)
VO2_CAPACITY: float = 4.0

#: the volume of the cells per mass of liver of the rat in the library, in l/kg
#: (`LiverOrgan.default`)
_CELLS_PER_MASS: float = 0.69

#: the mitochondrial capacity from the literature, not fitted: the oxidative
#: phosphorylation uses half an oxygen per NADH, so `2 * VO2_CAPACITY` per volume of cells
_OXPHOS_VMAX = Value(
    2.0 * VO2_CAPACITY / _CELLS_PER_MASS,
    U.mmole_per_min_l,
    "ModelChoice",
    "derived: the maximal oxygen uptake of the rat liver, 4.0 umol/min/g, the highest "
    "uptake of perfused rat livers with a carrier (3.5 to 3.9 umol/min/g, Dondossola "
    "2019, 2024, Ly 2025), above the 3.0 of isolated hepatocytes (Balis 1999, "
    "Sohlenius-Sternbeck 2006); two NADH per oxygen, per volume of cells",
)

#: the TCA cycle gives 5 NADH per pyruvate, the capacity which just carries the
#: maximal oxidative phosphorylation, so that the TCA cycle does not cap the uptake below
#: the capacity of the literature
_TCA_VMAX = Value(
    2.0 * VO2_CAPACITY / _CELLS_PER_MASS / 5.0,
    U.mmole_per_min_l,
    "ModelChoice",
    "derived: the capacity which supplies the NADH of the maximal oxidative "
    "phosphorylation (`OXPHOS_Vmax`), 5 NADH per pyruvate",
)

#: the capacity of the lactate export, fixed: it saturates (the cost changes by less
#: than 0.03 % between 100 and 3000 mmol/min/l), the value of the fit
#: NMP_20261110_114430__23a96
_LACEX_VMAX = Value(
    413.0,
    U.mmole_per_min_l,
    "ModelChoice",
    "fixed at the value of the fit NMP_20261110_114430__23a96, saturating: a larger "
    "value fits as well, so the data do not determine it",
)


def _core() -> CoreParameters:
    """Get the constants of the core: the database, the fitted ones of the fit."""
    core = dataclasses.replace(
        CoreParameters.default("liver_rat"),
        OXPHOS_Vmax=_OXPHOS_VMAX,
        TCA_Vmax=_TCA_VMAX,
        LACEX_Vmax=_LACEX_VMAX,
        OXPHOS_Km_o2=_OXPHOS_KM_O2,
        ROSP_Km_o2=_IRI_KM_O2,
    )
    values: dict[str, Value] = {}
    for pid in FITTED_CORE:
        value = getattr(core, pid)
        values[pid] = fitted(parameter(pid, value.unit), notes=_note(pid))
    starts = FrozenMap(
        {
            **core.starts,
            "glyc": fitted(parameter("glyc_start", U.mM), notes=_note("glyc_start")),
        }
    )
    return dataclasses.replace(core, **values, starts=starts)


CORE = _core()
"""The constants of the cellular core of the liver, the fitted ones from the fit.

The Km of oxygen of the ROS production is that of the IRI model (`_IRI_KM_O2`), the
Km and the capacity of the oxidative phosphorylation and the capacity of the TCA cycle
those of rat hepatocytes (`_OXPHOS_KM_O2`, `_OXPHOS_VMAX`, `_TCA_VMAX`), the
constants of `FITTED_CORE` and the
glycogen of the cells at the start are
the values of the adopted fit of the study (`fitting/`, `models/fits.py`), the
others the defaults of the parameter database of pkpdsim.
"""

#: the range of the group means of the study at 0 h (`.FlowRateNMP_BloodGas.tsv`)
#: of the bicarbonate (mM), the potassium (mM) and the pH, with their unit
_START_RANGES: dict[str, tuple[float, float, str]] = {
    "hco3_fresh": (17.1, 18.4, "mM"),
    "k_fresh": (5.70, 6.63, "mM"),
    "pH_fresh": (7.22, 7.39, ""),
}


#: the mean of the group means of the study at 0 h (`.FlowRateNMP_BloodGas.tsv`)
_START_MEANS: dict[str, float] = {
    "hco3_fresh": 17.76,
    "k_fresh": 6.11,
    "pH_fresh": 7.32,
}


def _fresh(pid: str, unit: UnitDefinition) -> Value:
    """Get a constant of the fresh perfusate, the mean of the study at 0 h."""
    low, high, text = _START_RANGES[pid]
    unit_ = f" {text}" if text else ""
    return Value(
        _START_MEANS[pid],
        unit,
        "ModelChoice",
        f"the mean of the group means of the study at 0 h ({low:g} to {high:g}{unit_}, "
        "`.FlowRateNMP_BloodGas.tsv`), not fitted",
    )


PERFUSATE = dataclasses.replace(
    Perfusate.default(),
    hco3=_fresh("hco3_fresh", U.mM),
    k=_fresh("k_fresh", U.mM),
    ph=_fresh("pH_fresh", U.dimensionless),
    tracers=(DAMP, HBO2, BILE_ACIDS),
)
"""The fresh perfusate: the database, the bicarbonate, potassium and pH fitted.

The perfusate carries the damage signal of the liver as an inert quantity of the
library, `DAMP` (`models/reperfusion.py`): it flows through the circuit, comes back
to every zone and is diluted by a medium change; a fresh perfusate has none.

The protocol gives the medium (Williams E with 20 % fetal bovine serum,
`data/README.md`) but not its bicarbonate, potassium and pH (TODO.md). They are the
means of the groups at 0 h (`_START_MEANS`: HCO3 17.76 mM, K 6.11 mM, pH 7.32), the
start of every group and what a medium change brings back; the change of the first
hour (K +1.2 mM, HCO3 -3 mM, pH -0.3) is the course of the model. The rest of the
perfusate are the assumptions of the database.
"""

NOTES = f"""
    The rat liver in the circuit of the normothermic machine perfusion (NMP) flow
    study: the pump flow (1, 2 and 3 ml/min per g of liver in the groups of the
    study), the reservoir of the perfusate of 500 ml, the oxygenator ventilated
    with carbogen and the liver in {ZONES} zones from periportal to
    pericentral, built with the machine perfusion library of pkpdsim
    (`pkpdsim.perfusion`).
    """
"""The description of the model, an indented block as the terms of use."""

_FITTED_REPERFUSION: tuple[str, ...] = (
    "HMGB1R_k",
    "HMGB1R_Km_ros",
    "DAMP_Km",
    "HMGB1X_k",
    "DAMP_content",
    "ROSP_o2",
    "NEC_atp",
    "NEC_tau",
    "WI_k",
    "WI_ox",
    "WI_nec",
    "BSEP_Vmax",
    "REP_Vmax",
    "REP_cap",
    "REP_wi",
    "RET_f",
    "FAO_Vmax",
    "PS_O2",
    "PS_HB",
    "NEC_f_sig",
    "Ea",
)
"""The constants of the reperfusion injury which the adopted fit gives."""

REPERFUSION_VALUES: dict[str, Value] = {
    pid: fitted(parameter(pid, reperfusion_unit(pid)), notes=_note(pid))
    for pid in _FITTED_REPERFUSION
}
"""The fitted constants of the reperfusion injury (`models/reperfusion.py`)."""

DEFINITION = PerfusionDefinition(
    sid="machine_perfusion_liver",
    name="rat liver in a normothermic machine perfusion",
    species=Species.RAT,
    organ=LiverOrgan.default(zones=ZONES, species=Species.RAT),
    circuit=CIRCUIT,
    perfusate=PERFUSATE,
    temperature=TEMPERATURE,
    core=CORE,
    creators=creators,
    notes=NOTES + terms_of_use,
)
"""The rat liver in the circuit of the NMP flow study."""
