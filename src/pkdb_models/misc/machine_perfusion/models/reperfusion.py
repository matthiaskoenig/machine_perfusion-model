"""The reperfusion injury of the machine perfusion model.

The damage of a perfused liver comes from what the liver itself releases into a
perfusate which recirculates, together with the oxygen gradient along the
sinusoid. The build of the library takes the mechanism as an extension
(`extension`, `pkpdsim.perfusion.PerfusionExtension`): the cells are written
into the cell model of the zones once (`_cells`, the model which every zone
holds as a submodel, so its species and reactions are exposed per zone under
the ids of the perfusion), and the circuit and the zones into the composed
model (`_circuit`). These are the elements of a zone:

- The signal. The stressed cells of a zone release the HMGB1 which left their nuclei
  (below) into the sinusoid, and a dying cell releases its HMGB1 and its other
  content `DAMP_content`. The signal is the inert perfusate quantity `damp` of the
  definition: it flows through the circuit, comes back to every zone and a medium
  change dilutes it, so it scales with the liver per perfusate. It reaches the
  zones again with the recirculating perfusate.
- The oxygen gradient. The oxygen which the zones take up falls along the
  sinusoid and the falling oxygen of the cells turns on the injury, a smooth switch
  `hypoxia = ROSP_o2^n/(ROSP_o2^n + O2^n)` with half of it at `ROSP_o2` (Hill
  coefficient `ROSP_n_o2`). It replaces the ramp of the IRI model (`tpm/iri`, version
  6), whose sharp threshold made the injury depend on the number of zones.
- The stress is the product of both: the ROS production `ROSP` runs at
  `ROSP_Vmax*NADH/(Km + NADH)*O2/(Km + O2)*hypoxia*signal`, `hypoxia` the switch and
  `signal = damp/(DAMP_Km + damp)` the reperfused signal at the zone; it replaces
  the low-oxygen term of the library. The ROS are detoxified by glutathione as in
  the library. The ROS take the nuclear HMGB1 (the readout) but do not kill.
- The oxygen transport. The oxygen is carried dissolved (the solubility of the library,
  which depends on the temperature) and, with a carrier, bound to hemoglobin: `hbo2` is
  an inert perfusate quantity which flows through the circuit and exchanges with the
  dissolved oxygen by the Hill curve of the hemoglobin at every site (`Hb_T`, `HB_P50`,
  `HB_n`; `Hb_T` is 0 in a perfusate without a carrier, as in the study of the package,
  so a perfusion with erythrocytes delivers several times more oxygen, Dondossola 2019,
  PMID 31717387). The uptake into the cells is an exchange with a permeability
  (`PS_O2`), linear in the gradient against the partition `K_O2` of the cells (the
  tracer oxygen of the perfused rat liver is flow-limited and not barrier-limited, with a
  partition cells/plasma of 2.62, Kassissia 1992, PMID 1505920) with a diffusion
  faster at a higher temperature (`k_D_O2`, Grote 1977). It replaces the saturable
  import of the library, whose maximal rate capped the oxygen uptake also at
  plentiful oxygen. The oxygen of the carrier reaches the cells by a path of its own
  (`HBUP`, the permeability `PS_HB`, against the saturation at the oxygen of the cells):
  hemoglobin carries oxygen to the cell surface (facilitated diffusion), so without a
  carrier the dissolved oxygen alone limits the transport, and a liver perfused without
  a carrier extracts only about 75 % of the delivered oxygen while one with
  erythrocytes takes up 2 to 3 times more (Dondossola 2019, Figure 7).
- The readout is the nuclear HMGB1 of the living cells (`hmgb1_<zone>_cell`, the
  content `HMGB1_content`), the marker of the study: the immunostaining counts the
  area of the hepatocyte nuclei with an HMGB1 signal (about 20 % of the area of a
  normal liver; Chen 2024, chapter 4.3), so only HMGB1 in the nucleus is visible. A
  stressed cell moves it out of the nucleus into the cytoplasm (`hmgb1c_<zone>_cell`,
  not visible) at `HMGB1R_k*drive`, the drive `1 - (1 - hypoxia)*(1 - ROS/(Km +
  ROS))`: the ischemia itself moves HMGB1 out of the nucleus (Liu 2011, PMID
  21640719, within 0.5 h of warm ischemia) and so does the oxidative stress of the
  reperfusion (the release of HMGB1 by hypoxic hepatocytes is an active process
  regulated by ROS, Tsung 2007, PMID 17984303; oxidative stress acetylates it and
  shifts it into the cytoplasm, Evankovich 2010, PMID 20937823). The cytoplasmic
  HMGB1 is released into the sinusoid at `HMGB1X_k` and is the signal of the stressed
  cells; a dying cell loses both pools into the sinusoid (the passive release of
  necrosis). The translocation is not reversed within the 6 h of a perfusion (it
  increases up to 24 h after a warm ischemia, Liu 2011).
- The necrosis is a sustained energy failure under the signal, and it takes time. The
  energy deficit `s_atp = NEC_atp^n/(NEC_atp^n + ATP^n)` (Hill coefficient
  `NEC_n_atp`) is 1 when the ATP of the cells is gone; the trigger is
  `s_atp*signal`, so the signal which a medium change dilutes still drives the death.
  The signal also kills cells with their energy, at the part `NEC_f_sig` of the full
  trigger, `signal*(s_atp + NEC_f_sig*(1 - s_atp))`: at a low flow the periportal cells,
  which keep their oxygen, die as well (the study). A cell does not die at once: the
  injury `dmg_<zone>` follows the trigger with the time constant `NEC_tau` (it
  recovers when the trigger goes), and the living fraction dies at `NEC_k*f_T*dmg` (in
  hypoxic hepatocytes the plasma membrane fails after the blebbing, not at the onset
  of the energy failure, Lemasters 1987, PMID 3099216). A stressed cell with its
  energy, as the pericentral cells at 3 ml/min/g which lost their nuclear HMGB1 but
  live, does not die. It replaces the Hill terms of the library and the acidosis of
  the perfusate.
- The donor. The factors `f_bile_donor` on the bile secretion (`BILE_Vmax`,
  `BSEP_Vmax`) and `f_nec_donor` on the rate of the necrosis (`NEC_k`) are 1, the
  young males of the fit; a donor of the scenarios (`experiments/donors.py`) and the
  donor of the app set their own, so the fitted constants stay free for the draws
  of the fit.
- The warm ischemia of the donor. `s_wi` is the ischemic injury at the start of the
  perfusion, `WIT/(WIT + WI_ref)` of the warm ischemia time (below 1, so the
  suppression `1 - WI_ox*s_wi` stays positive at any time) and decaying at `WI_k` once
  the liver is perfused. It suppresses the mitochondria, the TCA cycle and the oxidative phosphorylation (`WI_ox`; the oxygen
  uptake of rat livers after 1 h of warm ischemia recovers within 2 h, Izamis 2013,
  PMID 23922793) and kills cells in the first hours (`WI_nec`; ALT and AST rise in the
  first 3 h, Tolboom 2009, PMID 19155970). The cause in tissue is the succinate
  accumulated in the ischemia (Chouchani 2014, PMID 25383517).
- The bile salts. The perfusate carries bile acids (`tca`, an inert quantity of the
  definition, `tca_fresh` of its perfusate: none in DMEM, the bile acids of plasma or
  serum, the taurocholate a perfusate is given). The cells take them up (NTCP, 20.8
  nmol/s/g and 46 uM, Reichen 1976, PMID 788526; Zimmerli 1989, PMID 2746502) into
  their bile salts (`bsc_<zone>_cell`, `BS_cell0` at the start) and secrete them into
  the bile (BSEP, ATP-dependent, `BSEP_Vmax` fitted against the 105 to 800 nmol/min/g
  of Monte 1993 and Poupon 1988). The bile volume is the bile salt-independent flow
  (`BILE_Vmax`, ATP-dependent) plus the choleresis of the secreted bile salts, 10.6
  ul/umol (De Bandt 1999, PMID 10365811). A perfusate without bile acids empties the
  bile salts of the cells, one with taurocholate keeps the bile up (Dondossola 2024).
- The restoration after the procurement. The cells of a liver which was flushed, stored
  and rewarmed first restore their ions, nucleotides and glycogen: an ATP use
  (`REP_Vmax`) which ends when the restoration (`rep_<zone>`, 1 plus `REP_wi` per
  reference time of warm ischemia at the start) is done (`REP_cap` of ATP in all). With
  a carrier it gives the high oxygen uptake of the first hours, which falls to the
  maintenance (Tolboom 2009, Dondossola 2019, 2024); without a carrier it prolongs the
  hypoxia.
- The succinate of the ischemia. The cells accumulate succinate in the warm ischemia
  (`SUC_wi` per minute, `suc_<zone>_cell`), which the reperfusion oxidizes within
  minutes (`SDH_k`) and which drives ROS by the reverse electron transport (`RET_f`,
  Chouchani 2014, PMID 25383517): the ROS take nuclear HMGB1, whose release raises the
  signal, so the injury grows with the warm ischemia time.
- The fatty acids. The cells oxidize the fatty acids of their triglycerides
  (`fa_<zone>_cell`, 7.3 umol/g of triglycerides, Kinnula 1978, PMID 626089) to NADH
  and ketone bodies, which leave as acids (4 H+ per fatty acid; ketogenesis of the
  perfused rat liver, Krebs 1969, PMID 5822063): the fuel of the mitochondria beyond the
  glycogen and the acid of the perfusate besides the lactate.

The ramps are copied from `pkdb_models/tpm/common/cell.py` (a model imports only
itself). The observers are `hmgb1_area_pp` and `hmgb1_area_pc`, the positive area
of the nuclear HMGB1 of the study (`HMGB1_area` in a normal liver, Chen 2025).
"""

from collections.abc import Mapping

from pkpdsim.perfusion import PerfusionExtension, ids
from pkpdsim.sbml.parameters import value_parameter
from pkpdsim.sbml.units import OrganUnits, U
from pkpdsim.sbml.values import Value
from pkpdsim.zonation.composition import CellPorts
from pkpdsim.zones import third_weights
from sbmlutils.factory import (
    AssignmentRule,
    InitialAssignment,
    Model,
    Parameter,
    RateRule,
    Reaction,
    Species,
)
from sbmlutils.factory.core_elements import KineticLaw
from sbmlutils.factory.units import UnitDefinition
from sbmlutils.metadata import BQB, SBO

__all__ = [
    "ATP_PER_MASS",
    "BILE_DONOR",
    "BILE_RATE_PER_MASS",
    "DAMP",
    "DO2",
    "HBO2",
    "HMGB1",
    "HMGB1_AREA",
    "HMGB1_CYTOPLASM",
    "INJURY",
    "NECROSIS_DONOR",
    "REPERFUSION",
    "RESTORATION",
    "SHARED_BY_LIBRARY",
    "STATES",
    "S_WI",
    "VO2_PER_MASS",
    "constants",
    "extension",
    "reperfusion_unit",
]

DAMP = "damp"
"""The token of the signal in the perfusate, an inert quantity of the definition."""

HMGB1 = "hmgb1"
"""The token of the nuclear HMGB1 of the cells."""

HMGB1_CYTOPLASM = "hmgb1c"
"""The token of the cytoplasmic HMGB1 of the cells, not visible in the staining."""

BILE_ACIDS = "tca"
"""The token of the bile acids (taurocholate) of the perfusate, an inert quantity."""

BILE_SALTS = "bsc"
"""The token of the bile salts of the cells."""

FATTY_ACIDS = "fa"
"""The token of the fatty acids of the cells (their triglycerides)."""

SUCCINATE = "suc"
"""The token of the succinate which the cells accumulated in the ischemia."""


HBO2 = "hbo2"
"""The token of the oxygen bound to hemoglobin in the perfusate, an inert quantity."""

HMGB1_AREA = "hmgb1_area"
"""The id of the positive area of the observers, `hmgb1_area_<site>`."""

F_D = "f_D_o2"
"""The id of the temperature factor of the diffusion of oxygen."""

S_WI = "s_wi"
"""The id of the ischemic injury of the warm ischemia, shared by the zones."""

BILE_DONOR = "f_bile_donor"
"""The id of the factor of the donor on the bile secretion, 1 for the fitted donor."""

NECROSIS_DONOR = "f_nec_donor"
"""The id of the factor of the donor on the rate of the necrosis, 1 for the fitted
donor."""

DO2 = "DO2"
"""The id of the oxygen delivery of the perfusate at the inflow (mmole/min)."""

ATP_PER_MASS = "ATP_per_mass"
"""The id of the ATP of the living cells per mass of liver (mmole/kg = μmol/g)."""

VO2_PER_MASS = "VO2_per_mass"
"""The id of the oxygen uptake per mass of liver (mmole/min/kg = μmol/min/g)."""

_P = SBO.QUANTITATIVE_SYSTEMS_DESCRIPTION_PARAMETER


_VO2_PER_MASS = UnitDefinition("mmole_per_min_kg", "mmole/min/kg")


_PER_K = UnitDefinition("per_K", "1/kelvin")
_MMOLE_PER_KG = UnitDefinition("mmole_per_kg", "mmole/kg")
_UL_PER_MIN_G = UnitDefinition("ul_per_min_g", "μl/min/g")
_L_PER_MMOLE = UnitDefinition("l_per_mmole", "l/mmole")
_MM_PER_MIN = UnitDefinition("mM_per_min", "mmole/l/min")

BILE_RATE_PER_MASS = "bile_rate_per_mass"
"""The bile rate per mass of the organ (μl/min/g)."""


def _v(value: float, unit: UnitDefinition, notes: str) -> Value:
    """Get a constant which is a choice of the model."""
    return Value(value, unit, "ModelChoice", notes)


REPERFUSION: dict[str, tuple[Value, str, str]] = {
    "HMGB1_content": (
        _v(
            1e-3,
            U.mM,
            "the order of magnitude of 10^6 copies of HMGB1 in a hepatocyte of a few pl, "
            "an estimate; it is the scale of the released HMGB1 in the signal, a change of "
            "it moves DAMP_Km and HMGB1X_k",
        ),
        "nuclear HMGB1 of the cells at the start",
        _P,
    ),
    "HMGB1_area": (
        _v(
            0.2,
            U.dimensionless,
            "about 20 % of the area of a normal liver is covered by positive nuclei "
            "(the manuscript of the study, supplement)",
        ),
        "positive area of the nuclear HMGB1 in a normal liver",
        _P,
    ),
    "HMGB1R_k": (
        _v(0.01, U.per_min, "fitted"),
        "rate constant of the translocation of HMGB1 at a saturating drive",
        SBO.KINETIC_CONSTANT,
    ),
    "HMGB1X_k": (
        _v(1e-3, U.per_min, "fitted"),
        "rate constant of the release of cytoplasmic HMGB1 into the sinusoid",
        SBO.KINETIC_CONSTANT,
    ),
    "DAMP_content": (
        _v(0.5, U.mM, "fitted"),
        "content of the signal released by a dying cell",
        _P,
    ),
    "HMGB1R_Km_ros": (
        _v(0.05, U.mM, "fitted"),
        "ROS of the half drive of the translocation of HMGB1",
        SBO.MICHAELIS_CONSTANT,
    ),
    "DAMP_Km": (
        _v(0.002, U.mM, "fitted, a level of the signal in the units of the content"),
        "signal of the half drive of the ROS production",
        SBO.MICHAELIS_CONSTANT,
    ),
    "ROSP_o2": (
        _v(
            0.197,
            U.mM,
            "fitted; the oxygen of half the hypoxia, the middle of the former ramp of "
            "tpm/iri, version 6 (0.05 to 0.1 mM of a cell in equilibrium with the "
            "plasma), times the partition cells/plasma of 2.62, Kassissia 1992 "
            "(PMID 1505920)",
        ),
        "oxygen of half the hypoxia",
        _P,
    ),
    "ROSP_n_o2": (
        _v(
            4.0,
            U.dimensionless,
            "a model choice: the hypoxia goes from 0.1 to 0.9 within a factor of 3 of "
            "the oxygen, about as steep as the former ramp but smooth",
        ),
        "Hill coefficient of the hypoxia",
        _P,
    ),
    "Hb_T": (
        _v(
            0.0,
            U.mM,
            "the heme of the perfusate, 0 without a carrier as in the study of the "
            "package; the experiments set that of their perfusate",
        ),
        "heme of the perfusate",
        _P,
    ),
    "HB_P50": (
        _v(
            4.63,
            OrganUnits.kPa,
            "the P50 of normal rat blood, 34.7 mmHg at pH 7.4 and 37 degC, Quatrini "
            "1993 (PMID 8485927)",
        ),
        "partial pressure of the half saturation of the hemoglobin",
        _P,
    ),
    "HB_n": (
        _v(
            2.88,
            U.dimensionless,
            "the Hill coefficient of normal rat blood at P50, Quatrini 1993 (PMID "
            "8485927)",
        ),
        "Hill coefficient of the hemoglobin",
        _P,
    ),
    "HB_k": (
        _v(
            1000.0,
            U.per_min,
            "fast against the transit of the perfusate (a model choice: the binding "
            "of the erythrocytes is complete within a fraction of a second)",
        ),
        "rate constant of the equilibration of the bound oxygen",
        SBO.KINETIC_CONSTANT,
    ),
    "PS_O2": (
        _v(
            100.0,
            U.per_min,
            "fitted; flow-limited, not barrier-limited, in the perfused rat liver, so "
            "well above the flow per volume of cells, Kassissia 1992 (PMID 1505920)",
        ),
        "permeability of the exchange of oxygen between sinusoid and cells",
        SBO.KINETIC_CONSTANT,
    ),
    "PS_HB": (
        _v(
            100.0,
            U.per_min,
            "fitted; the transport of the oxygen of the carrier to the cells, faster "
            "than that of the dissolved oxygen alone (the facilitated diffusion of "
            "oxygen by hemoglobin)",
        ),
        "permeability of the uptake of the oxygen of the carrier",
        _P,
    ),
    "NEC_f_sig": (
        _v(
            0.1,
            U.dimensionless,
            "fitted; the part of the trigger of necrosis which the signal gives to a cell "
            "with its energy",
        ),
        "trigger of necrosis by the signal alone",
        _P,
    ),
    "K_O2": (
        _v(
            2.62,
            U.dimensionless,
            "the partition coefficient of oxygen between liver cells and plasma of "
            "the perfused rat liver, Kassissia 1992 (PMID 1505920)",
        ),
        "partition of oxygen between cells and plasma",
        _P,
    ),
    "k_D_O2": (
        _v(
            0.0225,
            _PER_K,
            "the oxygen diffusion coefficient of tissue rises by 2.0 to 2.5 %/K "
            "between 20 and 40 degC, Grote 1977",
        ),
        "temperature coefficient of the diffusion of oxygen",
        _P,
    ),
    "WIT": (
        _v(
            30.0,
            U.min,
            "the warm ischemia time of the protocol, about 30 min (Chen 2024); the "
            "experiments set that of their groups",
        ),
        "warm ischemia time of the donor",
        _P,
    ),
    BILE_DONOR: (
        _v(
            1.0,
            U.dimensionless,
            "1 for the young males of the fit; a donor of the scenarios sets its own "
            "(experiments/donors.py, DONORS), so the fitted capacities stay the "
            "fitted ones and are drawn with their uncertainty",
        ),
        "factor of the donor on the bile secretion (BILE_Vmax and BSEP_Vmax)",
        _P,
    ),
    NECROSIS_DONOR: (
        _v(
            1.0,
            U.dimensionless,
            "1 for the young males of the fit; a donor of the scenarios sets its own "
            "(experiments/donors.py, DONORS), so the fitted rate stays the fitted "
            "one and is drawn with its uncertainty",
        ),
        "factor of the donor on the rate of the necrosis (NEC_k)",
        _P,
    ),
    "WI_ref": (
        _v(
            60.0,
            U.min,
            "the warm ischemia of the rat livers of Izamis 2013 (PMID 23922793), the "
            "scale of the injury",
        ),
        "warm ischemia time of the full ischemic injury",
        _P,
    ),
    "WI_k": (
        _v(0.02, U.per_min, "fitted, Izamis 2013 (PMID 23922793), recovery within 2 h"),
        "rate constant of the recovery from the ischemic injury",
        SBO.KINETIC_CONSTANT,
    ),
    "WI_ox": (
        _v(0.7, U.dimensionless, "fitted, Izamis 2013 (PMID 23922793)"),
        "suppression of the TCA cycle and the oxidative phosphorylation by the full ischemic injury",
        _P,
    ),
    "WI_nec": (
        _v(1e-3, U.per_min, "fitted, Tolboom 2009 (PMID 19155970)"),
        "rate constant of the death of cells by the full ischemic injury",
        SBO.KINETIC_CONSTANT,
    ),
    "tca_fresh": (
        _v(
            0.002,
            U.mM,
            "the bile acids of the fresh perfusate of the study, 20 % fetal bovine serum "
            "(an estimate of the order of magnitude, TODO.md); the experiments set those "
            "of their perfusates",
        ),
        "bile acids of the fresh perfusate",
        _P,
    ),
    "NTCP_Vmax": (
        _v(
            1.81,
            U.mmole_per_min_l,
            "the maximal uptake of taurocholate of the perfused rat liver, 20.8 nmol/s/g "
            "(Reichen 1976, PMID 788526), per volume of cells",
        ),
        "maximal uptake of bile acids into the cells (NTCP)",
        SBO.MAXIMAL_VELOCITY,
    ),
    "NTCP_Km": (
        _v(
            0.046,
            U.mM,
            "the Km of the sodium-dependent taurocholate uptake of rat basolateral "
            "liver plasma membranes without albumin, 46 uM (Zimmerli 1989, PMID 2746502)",
        ),
        "Michaelis constant of the uptake of bile acids",
        SBO.MICHAELIS_CONSTANT,
    ),
    "BSEP_Vmax": (
        _v(
            0.5,
            U.mmole_per_min_l,
            "fitted; the maximal biliary secretion of taurocholate of the perfused rat "
            "liver is 105 to 800 nmol/min/g (Monte 1993, PMID 8333538; Poupon 1988, "
            "PMID 3342077), 0.15 to 1.2 per volume of cells",
        ),
        "maximal secretion of bile salts into the bile (BSEP)",
        SBO.MAXIMAL_VELOCITY,
    ),
    "BSEP_Km": (
        _v(0.05, U.mM, "a model choice"),
        "Michaelis constant of the secretion of bile salts",
        SBO.MICHAELIS_CONSTANT,
    ),
    "BS_chol": (
        _v(
            0.0106,
            _L_PER_MMOLE,
            "the choleretic activity of taurocholate in the perfused rat liver, 10.6 "
            "ul/umol (De Bandt 1999, PMID 10365811)",
        ),
        "bile volume per amount of secreted bile salts",
        _P,
    ),
    "BS_cell0": (
        _v(0.05, U.mM, "the bile salts of the rat liver at the start"),
        "bile salts of the cells at the start",
        _P,
    ),
    "REP_Vmax": (
        _v(5.0, U.mmole_per_min_l, "fitted"),
        "maximal ATP use of the restoration after the ischemia",
        SBO.MAXIMAL_VELOCITY,
    ),
    "REP_cap": (
        _v(300.0, U.mM, "fitted; the ATP which the restoration needs in all"),
        "ATP of the restoration after the procurement",
        _P,
    ),
    "REP_wi": (
        _v(0.5, U.dimensionless, "fitted"),
        "additional restoration per reference time of warm ischemia",
        _P,
    ),
    "SUC_wi": (
        _v(
            0.05,
            _MM_PER_MIN,
            "a model choice: succinate accumulates in ischemia (Chouchani 2014, PMID "
            "25383517), no value for the rat liver read",
        ),
        "succinate accumulated per minute of warm ischemia",
        _P,
    ),
    "SDH_k": (
        _v(
            0.5,
            U.per_min,
            "the succinate is oxidized within minutes of the reperfusion",
        ),
        "rate constant of the oxidation of the succinate",
        SBO.KINETIC_CONSTANT,
    ),
    "RET_f": (
        _v(0.1, U.dimensionless, "fitted"),
        "ROS by the reverse electron transport per oxidized succinate",
        _P,
    ),
    "FA_0": (
        _v(
            31.7,
            U.mM,
            "the fatty acids of the triglycerides of the rat liver, 7.3 umol/g "
            "(Kinnula 1978, PMID 626089), three per triglyceride, per volume of cells",
        ),
        "fatty acids of the cells at the start",
        _P,
    ),
    "FAO_Vmax": (
        _v(
            0.05,
            U.mmole_per_min_l,
            "fitted; the ketogenesis of the perfused rat liver with fatty acids is about "
            "1.7 umol/min/g of starved and half of it of fed rats (Krebs 1969, PMID "
            "5822063), 4 ketone bodies per fatty acid",
        ),
        "maximal beta-oxidation of fatty acids",
        SBO.MAXIMAL_VELOCITY,
    ),
    "FAO_Km_fa": (
        _v(5.0, U.mM, "a model choice"),
        "Michaelis constant of the fatty acids of the beta-oxidation",
        SBO.MICHAELIS_CONSTANT,
    ),
    "NEC_atp": (
        _v(0.2, U.mM, "fitted; the ATP of the cells of half the energy deficit"),
        "ATP of half the energy deficit of necrosis",
        _P,
    ),
    "NEC_n_atp": (
        _v(
            4.0,
            U.dimensionless,
            "a model choice, a smooth switch as steep as that of the hypoxia",
        ),
        "Hill coefficient of the energy deficit",
        _P,
    ),
    "Ea": (
        _v(
            30944.8,
            OrganUnits.J_per_mole,
            "fitted; the activation energy of the rates of the core (the library: "
            "30.9 kJ/mol); the oxygen uptake of hemoglobin-free rat livers at 5 to 37 "
            "degC gives about 48 kJ/mol (Fujita 1993, PMID 8239863), the bile at 21 and "
            "37 degC about 45 kJ/mol (Nösser 2020)",
        ),
        "activation energy of the rates",
        _P,
    ),
    "NEC_tau": (
        _v(60.0, U.min, "fitted; a cell dies after its injury, not at once"),
        "time constant of the injury of a cell before necrosis",
        _P,
    ),
}
"""The constants of the mechanism: the value, the name and the SBO term."""


def _deficit(x: str, half: str, n: str) -> str:
    """Get the smooth switch `half^n/(half^n + x^n)`, 1 when `x` is gone."""
    return (
        f"piecewise(1 dimensionless, {x} <= 0 mM, "
        f"power({half}, {n})/(power({half}, {n}) + power({x}, {n})))"
    )


def _state(sid: str, unit: UnitDefinition, name: str) -> Parameter:
    """Get a parameter which an assignment rule sets."""
    return Parameter(sid, 0.0, unit, constant=False, name=name, sboTerm=_P)


def reperfusion_unit(pid: str) -> UnitDefinition:
    """Get the unit of a constant of `REPERFUSION`.

    Raises:
        TypeError: if the unit of the constant is no unit definition.
    """
    unit = REPERFUSION[pid][0].unit
    if not isinstance(unit, UnitDefinition):
        raise TypeError(f"The unit of '{pid}' is no UnitDefinition.")
    return unit


#: the constants of the laws of the library which the mechanism replaces: the
#: necrosis, the production of ROS and the uptake of oxygen are its own, the
#: activation energy of the temperature is fitted here and the bile acids of the
#: fresh perfusate are a constant of the mechanism, so these constants of the
#: library are gone from the cell model and from the liver
GONE = (
    "NEC_atp",
    "NEC_h",
    "NEC_n_h",
    "NEC_n_atp",
    "ROSP_Ki_o2",
    "ROSP_n_o2",
    "O2IM_Vmax",
    "O2IM_Km_o2",
    ids.ACTIVATION_ENERGY,
    f"{BILE_ACIDS}_fresh",
)

#: the constants of the mechanism which the library shares with the zones of
#: itself: those of its necrosis and of its production of ROS whose laws the
#: mechanism replaces with laws of its own (`NEC_atp`, `NEC_n_atp`,
#: `ROSP_n_o2`) and the activation energy of the Arrhenius factor, which the
#: mechanism fits (`Ea`). The library replaces the port of every zone by the
#: parameter of the liver, which is the mechanism's (`_circuit`), so the
#: mechanism does not share them again: an object of the comp package carries
#: one replacement
SHARED_BY_LIBRARY = ("NEC_atp", "NEC_n_atp", "ROSP_n_o2", ids.ACTIVATION_ENERGY)

#: the compartment of the cells of the cell model, the port of the cells of a zone
CELLS = CellPorts().cell

#: the compartment of the perfusate of the cell model, the port of the vascular
#: space of a zone
EXTERNAL = CellPorts().external

#: the volume of the bile of the cells, a state of the cell model
BILE = "Vbile"

#: the ids of the hypoxia, the reperfused signal and the energy deficit of the
#: cells
STATES = ("s_hyp", "s_sig", "s_atp")

#: the id of the injury of the cells, which precedes the necrosis
INJURY = "dmg"

#: the id of the remaining restoration of the cells after the ischemia
RESTORATION = "rep"


def constants(
    values: Mapping[str, Value] | None = None, *, port: bool = False
) -> list[Parameter]:
    """Get the constants of the mechanism as the parameters of a model.

    Args:
        values: the constants of `REPERFUSION` of the definition (the fitted
            ones), by id; the others are the defaults of `REPERFUSION`.
        port: whether the parameters are ports, which they are in the cell
            model: the liver holds every constant once and replaces the port of
            every zone by its own.

    Returns:
        The parameters.

    Raises:
        ValueError: for a constant which is none of `REPERFUSION`.
    """
    chosen = dict(values or {})
    unknown = sorted(set(chosen) - set(REPERFUSION))
    if unknown:
        raise ValueError(f"No constants of the reperfusion injury: {unknown}.")
    parameters = [
        value_parameter(pid, chosen.get(pid, value), reperfusion_unit(pid), name, sbo)
        for pid, (value, name, sbo) in REPERFUSION.items()
    ]
    if port:
        for parameter in parameters:
            parameter.port = True
    return parameters


def _port(sid: str, value: float, name: str) -> Parameter:
    """Get a parameter of the cell model which the liver sets and replaces.

    The value is the placeholder of the cell model on its own: the liver drives
    the parameter with a rule and replaces the port of every zone by its own
    (`extension`).
    """
    return Parameter(
        sid, value, U.dimensionless, constant=False, name=name, sboTerm=_P, port=True
    )


def _cell_species(
    sid: str,
    compartment: str,
    name: str,
    concentration: float,
    sbo: str,
    *,
    port: bool = False,
    annotations: list[tuple[BQB, str]] | None = None,
) -> Species:
    """Get a species of the cell model, of the cells or of the perfusate of the zone.

    Args:
        sid: the id in the cell model.
        compartment: the compartment, `CELLS` or `EXTERNAL`.
        name: the name of the species.
        concentration: the initial concentration (mM).
        sbo: the SBO term.
        port: whether the species is a port, which a species of the perfusate
            of the zone is: the zone replaces it by its own.
        annotations: the annotations of the species.

    Returns:
        The species.
    """
    return Species(
        sid,
        compartment,
        initialConcentration=concentration,
        substanceUnit=U.mmole,
        hasOnlySubstanceUnits=False,
        name=name,
        sboTerm=sbo,
        annotations=annotations,
        port=port or None,
    )


def _cells(model: Model, values: Mapping[str, Value] | None = None) -> Model:
    """Add the mechanism to the cell model of the zones, in place.

    The cell model is the submodel of every zone, so the mechanism is written
    once and under the ids of the cell model: the cells `Vli`, their quantities
    `<q>_cell` and the perfusate of the zone `<q>_ext`. The engine exposes the
    species and the reactions of the mechanism per zone under the ids of the
    perfusion (`hmgb1_z1_cell`, `HMGB1R_z1`), its constants are the liver's
    (ports, `extension`) and its states stay in the submodel of the zone, the
    exposed ones under the ids of the perfusion as well (`s_hyp_z1`, `dmg_z1`).
    The liver drives the temperature factor of the diffusion of oxygen and the
    ischemic injury, which are ports as well.

    Args:
        model: the cell model of the library.
        values: the constants of `REPERFUSION` of the definition (the fitted
            ones), by id; the others are the defaults of `REPERFUSION`.

    Returns:
        The model.

    Raises:
        ValueError: for a constant which is none of `REPERFUSION`.
        TypeError: if the law of the TCA cycle or of the oxidative
            phosphorylation of the cell model is no kinetic law.
    """
    model.parameters = [
        *(p for p in model.parameters if p.sid not in GONE),
        *constants(values, port=True),
        _port(F_D, 1.0, "temperature factor of the diffusion of oxygen"),
        _port(S_WI, 0.0, "ischemic injury of the warm ischemia"),
    ]
    # the constants of the mechanism are written here, so the cell model
    # defines the units which are none of the library's (`BS_chol`, `SUC_wi`)
    model.units = [*model.units, _L_PER_MMOLE, _MM_PER_MIN]
    reactions = {r.sid: r for r in model.reactions if r.sid is not None}
    cells = CELLS
    atp, nadh, o2, ros = (f"{q}_cell" for q in ("atp", "nadh", "o2", "ros"))
    hmgb1, hmgb1c = f"{HMGB1}_cell", f"{HMGB1_CYTOPLASM}_cell"
    bsc = f"{BILE_SALTS}_cell"
    damp, tca = f"{DAMP}_ext", f"{BILE_ACIDS}_ext"
    alive, nec, f_t = "f_alive", "v_nec", ids.F_T
    s_hyp, s_sig, s_atp = STATES
    reactions["O2IM"].formula = KineticLaw(
        f"{cells} * PS_O2 * {F_D} * (K_O2 * o2_ext - {o2})",
        U.mmole_per_min,
    )
    model.species += [
        _cell_species(
            hmgb1,
            cells,
            "nuclear HMGB1 (cells)",
            REPERFUSION["HMGB1_content"][0].value,
            SBO.POLYPEPTIDE_CHAIN,
            annotations=[(BQB.IS, "uniprot/P63159")],
        ),
        _cell_species(
            hmgb1c,
            cells,
            "cytoplasmic HMGB1 (cells)",
            0.0,
            SBO.POLYPEPTIDE_CHAIN,
            annotations=[(BQB.IS, "uniprot/P63159")],
        ),
        _cell_species(
            bsc,
            cells,
            "bile salts (cells)",
            REPERFUSION["BS_cell0"][0].value,
            SBO.SIMPLE_CHEMICAL,
        ),
        _cell_species(
            damp,
            EXTERNAL,
            "signal of the damage in the perfusate of the zone",
            0.0,
            SBO.SIMPLE_CHEMICAL,
            port=True,
        ),
        _cell_species(
            tca,
            EXTERNAL,
            "bile acids in the perfusate of the zone",
            0.0,
            SBO.SIMPLE_CHEMICAL,
            port=True,
        ),
    ]
    model.assignments = [
        *(model.assignments or []),
        InitialAssignment(bsc, "BS_cell0", U.mM),
    ]
    model.parameters += [
        _state(s_hyp, U.dimensionless, "hypoxia"),
        _state(s_sig, U.dimensionless, "reperfused signal"),
        _state(s_atp, U.dimensionless, "energy deficit"),
        Parameter(
            INJURY,
            0.0,
            U.dimensionless,
            constant=False,
            name="injury of the cells",
            sboTerm=_P,
        ),
    ]
    model.rules += [
        AssignmentRule(
            s_hyp, _deficit(o2, "ROSP_o2", "ROSP_n_o2"), U.dimensionless,
            name="hypoxia", sboTerm=SBO.MATHEMATICAL_EXPRESSION,
        ),
        AssignmentRule(
            s_sig, f"{damp}/(DAMP_Km + {damp})", U.dimensionless,
            name="reperfused signal", sboTerm=SBO.MATHEMATICAL_EXPRESSION,
        ),
        AssignmentRule(
            s_atp, _deficit(atp, "NEC_atp", "NEC_n_atp"), U.dimensionless,
            name="energy deficit", sboTerm=SBO.MATHEMATICAL_EXPRESSION,
        ),
    ]  # fmt: skip
    model.rate_rules.append(
        RateRule(
            INJURY,
            f"({s_sig} * ({s_atp} + NEC_f_sig * (1 dimensionless - {s_atp}))"
            f" - {INJURY})/NEC_tau",
            U.per_min,
            name="injury of the cells",
            sboTerm=SBO.MATHEMATICAL_EXPRESSION,
        )
    )
    for rule in model.rules:
        if rule.variable == nec:
            rule.value = (
                f"{NECROSIS_DONOR} * NEC_k * {f_t} * {INJURY} + WI_nec * {S_WI}"
            )
            rule.notes = (
                "The injury of the reperfused signal in the hypoxic zones and of "
                "the warm ischemia."
            )

    energy = f"{atp}/(BILE_Km_atp + {atp})"
    secretion = f"{f_t} * {alive} * {cells} * {BILE_DONOR} * BILE_Vmax * {energy}"
    bsep = (
        f"{f_t} * {alive} * {cells} * {BILE_DONOR} * BSEP_Vmax"
        f" * {bsc}/(BSEP_Km + {bsc}) * {energy}"
    )
    for rate_rule in model.rate_rules:
        if rate_rule.variable == BILE:
            rate_rule.value = f"{secretion} + BS_chol * {bsep}"
    model.reactions += [
        Reaction(
            "NTCP",
            f"{tca} -> {bsc}",
            formula=(
                f"{f_t} * {alive} * {cells} * NTCP_Vmax * {tca}/(NTCP_Km + {tca})",
                U.mmole_per_min,
            ),
            compartment=cells,
            name="uptake of bile acids into the cells",
            sboTerm=SBO.TRANSPORT_REACTION,
        ),
        Reaction(
            "BSEP",
            f"{bsc} -> [{atp}]",
            formula=(bsep, U.mmole_per_min),
            compartment=cells,
            name="secretion of bile salts into the bile",
            sboTerm=SBO.TRANSPORT_REACTION,
        ),
    ]

    _restoration_and_fuel(model)

    for rid in ("TCA", "OXPHOS"):
        law = reactions[rid].formula
        if not isinstance(law, KineticLaw):
            raise TypeError(f"The law of {rid} of the cell model is no KineticLaw.")
        law.math = f"({law.math}) * (1 dimensionless - WI_ox * {S_WI})"
    reactions["ROSP"].formula = KineticLaw(
        f"{f_t} * {alive} * {cells} * ROSP_Vmax * {nadh}/(ROSP_Km_nadh + {nadh})"
        f" * {o2}/(ROSP_Km_o2 + {o2}) * {s_hyp} * {s_sig}",
        U.mmole_per_min,
    )
    model.reactions += [
        Reaction(
            "DAMPR",
            f"{hmgb1c} -> {damp}",
            formula=(f"{f_t} * {cells} * HMGB1X_k * {hmgb1c}", U.mmole_per_min),
            compartment=cells,
            name="release of cytoplasmic HMGB1 into the sinusoid",
            sboTerm=SBO.TRANSPORT_REACTION,
        ),
        Reaction(
            "DAMPD",
            f"-> {damp}",
            formula=(f"{nec} * {alive} * DAMP_content * {cells}", U.mmole_per_min),
            compartment=cells,
            name="release of the signal by dying cells",
            sboTerm=SBO.TRANSPORT_REACTION,
        ),
        Reaction(
            "HMGB1R",
            f"{hmgb1} -> {hmgb1c} [{ros}]",
            formula=(
                f"{f_t} * {cells} * HMGB1R_k * {hmgb1}"
                f" * (1 dimensionless - (1 dimensionless - {s_hyp})"
                f" * (1 dimensionless - {ros}/(HMGB1R_Km_ros + {ros})))",
                U.mmole_per_min,
            ),
            compartment=cells,
            name="translocation of nuclear HMGB1",
            sboTerm=SBO.TRANSPORT_REACTION,
        ),
        Reaction(
            "HMGB1D",
            f"{hmgb1} -> {damp}",
            formula=(f"{nec} * {hmgb1} * {cells}", U.mmole_per_min),
            compartment=cells,
            name="release of the nuclear HMGB1 of dying cells",
            sboTerm=SBO.TRANSPORT_REACTION,
        ),
        Reaction(
            "HMGB1CD",
            f"{hmgb1c} -> {damp}",
            formula=(f"{nec} * {hmgb1c} * {cells}", U.mmole_per_min),
            compartment=cells,
            name="release of the cytoplasmic HMGB1 of dying cells",
            sboTerm=SBO.TRANSPORT_REACTION,
        ),
    ]
    return model


def _restoration_and_fuel(model: Model) -> None:
    """Add the restoration after the ischemia, the succinate and the fatty acids."""
    cells, alive, f_t = CELLS, "f_alive", ids.F_T
    atp, adp, o2, ros, nad, nadh = (
        f"{q}_cell" for q in ("atp", "adp", "o2", "ros", "nad", "nadh")
    )
    suc, fa = f"{SUCCINATE}_cell", f"{FATTY_ACIDS}_cell"
    h = "h_ext"
    use = f"{f_t} * REP_Vmax * {RESTORATION} * {atp}/(ATPU_Km_atp + {atp})"
    model.parameters.append(
        Parameter(
            RESTORATION,
            1.0,
            U.dimensionless,
            constant=False,
            name="remaining restoration after the ischemia",
            sboTerm=_P,
        )
    )
    model.assignments.append(
        InitialAssignment(
            RESTORATION, "1 dimensionless + REP_wi * WIT/WI_ref", U.dimensionless
        )
    )
    model.rate_rules.append(
        RateRule(
            RESTORATION,
            f"-{use}/REP_cap",
            U.per_min,
            name="progress of the restoration",
            sboTerm=SBO.MATHEMATICAL_EXPRESSION,
        )
    )
    for sid, value, name in (
        (suc, "SUC_wi * WIT", "succinate of the ischemia"),
        (fa, "FA_0", "fatty acids"),
    ):
        model.species.append(
            _cell_species(sid, cells, f"{name} (cells)", 0.0, SBO.SIMPLE_CHEMICAL)
        )
        model.assignments.append(InitialAssignment(sid, value, U.mM))
    sdh = f"{f_t} * {alive} * {cells} * SDH_k * {suc} * {o2}/(OXPHOS_Km_o2 + {o2})"
    model.reactions += [
        Reaction(
            "REP",
            f"{atp} => {adp}",
            formula=(f"{alive} * {cells} * {use}", U.mmole_per_min),
            compartment=cells,
            name="ATP use of the restoration",
            sboTerm=SBO.BIOCHEMICAL_REACTION,
        ),
        Reaction(
            "SDH",
            f"{suc} + 0.5 {o2} =>",
            formula=(sdh, U.mmole_per_min),
            compartment=cells,
            name="oxidation of the succinate of the ischemia",
            sboTerm=SBO.BIOCHEMICAL_REACTION,
        ),
        Reaction(
            "RET",
            f"=> {ros} [{suc}, {o2}]",
            formula=(f"RET_f * {sdh}", U.mmole_per_min),
            compartment=cells,
            name="ROS of the reverse electron transport",
            sboTerm=SBO.BIOCHEMICAL_REACTION,
        ),
        Reaction(
            "FAO",
            f"{fa} + 14 {nad} => 14 {nadh} + 4 {h}",
            formula=(
                f"{f_t} * {alive} * {cells} * FAO_Vmax * {fa}/(FAO_Km_fa + {fa})"
                f" * {nad}/(TCA_Km_nad + {nad})",
                U.mmole_per_min,
            ),
            compartment=cells,
            name="beta-oxidation and ketogenesis of fatty acids",
            sboTerm=SBO.BIOCHEMICAL_REACTION,
        ),
    ]


def _means(model: Model, zones: list[str]) -> None:
    """Add the positive area of the periportal and pericentral thirds."""
    for site, periportal, what in ((ids.PERIPORTAL, True, "periportal"),
                                   (ids.PERICENTRAL, False, "pericentral")):  # fmt: skip
        terms = [
            f"{float(w)!r} dimensionless * {ids.species(HMGB1, ids.cell_site(zones[k - 1]))}"
            for k, w in third_weights(len(zones), periportal)
        ]
        sid = f"{HMGB1_AREA}_{site}"
        model.parameters.append(
            _state(sid, U.dimensionless, f"positive area of the nuclear HMGB1 ({what})")
        )
        model.rules.append(
            AssignmentRule(
                sid,
                f"HMGB1_area * ({' + '.join(terms)})/HMGB1_content",
                U.dimensionless,
                name=f"positive area of the nuclear HMGB1 ({what})",
                sboTerm=SBO.MATHEMATICAL_EXPRESSION,
            )
        )


def _carrier(model: Model, zones: list[str]) -> None:
    """Add the oxygen bound to hemoglobin at every site of the perfusate.

    The binding of the carrier is a reaction of every site, the vascular space
    of a zone included (`HBEX`, the site of the engine `vas_<zone>`), and the
    path of its oxygen into the cells a reaction of every zone (`HBUP`).

    Args:
        model: the composed model.
        zones: the zones of the liver.
    """
    sites = [
        (s.sid[len(HBO2) + 1 :], s.compartment)
        for s in model.species
        if s.sid is not None and s.sid.startswith(f"{HBO2}_")
    ]
    if not sites:
        raise ValueError("The model needs the bound oxygen in its perfusate.")
    saturation = "power({p}, HB_n)/(power(HB_P50, HB_n) + power({p}, HB_n))"
    uptakes: list[str] = []
    for site, compartment in sites:
        o2, hbo2 = ids.species("o2", site), ids.species(HBO2, site)
        pressure = f"piecewise(0 kPa, {o2} <= 0 mM, {o2}/{ids.SOLUBILITY})"
        model.reactions.append(
            Reaction(
                ids.reaction("HBEX", site),
                f"{o2} <-> {hbo2}",
                formula=(
                    f"{compartment} * HB_k * (Hb_T * "
                    f"{saturation.format(p=pressure)} - {hbo2})",
                    U.mmole_per_min,
                ),
                compartment=compartment,
                name=f"binding of oxygen to hemoglobin ({site})",
                sboTerm=SBO.TRANSPORT_REACTION,
            )
        )
        for assignment in model.assignments or []:
            if assignment.symbol == hbo2:
                assignment.value = f"Hb_T * {saturation.format(p='pO2_target')}"
    for zone in zones:
        cells, cell_o2 = ids.cells(zone), ids.species("o2", ids.cell_site(zone))
        hbo2 = ids.species(HBO2, zone)
        cell_pressure = (
            f"piecewise(0 kPa, {cell_o2} <= 0 mM, {cell_o2}/(K_O2 * {ids.SOLUBILITY}))"
        )
        model.reactions.append(
            Reaction(
                ids.reaction("HBUP", zone),
                f"{hbo2} -> {cell_o2}",
                formula=(
                    f"{cells} * PS_HB * {F_D} * ({hbo2} - Hb_T * "
                    f"{saturation.format(p=cell_pressure)})",
                    U.mmole_per_min,
                ),
                compartment=cells,
                name=f"uptake of the oxygen of the carrier into the cells ({zone})",
                sboTerm=SBO.TRANSPORT_REACTION,
            )
        )
        uptakes.append(ids.reaction("HBUP", zone))
    for rule in model.rules:
        if rule.variable == ids.VO2 and uptakes:
            rule.value = f"{rule.value} + {' + '.join(uptakes)}"


def _oxygen_start(model: Model) -> None:
    """Start the oxygen of the cells at the equilibrium with the fresh perfusate.

    The cells of every zone start at the partition of the oxygen of the fresh
    perfusate, `o2_start = K_O2 * o2_fresh` (the start of the library, which the
    liver holds once for its zones, as an initial assignment): the exchange
    with the sinusoids (`O2IM`) starts at no gradient at every inflow pO2, so
    the oxygen uptake starts without the spike of a fixed start of the cells
    above (or, at 0 kPa, the negative uptake of a start below) the
    equilibrium with the inflow.
    """
    model.assignments.append(
        InitialAssignment(ids.start("o2"), f"K_O2 * {ids.fresh('o2')}", U.mM)
    )


def _shared(model: Model) -> None:
    """Add the ischemic injury and the observers of the oxygen and the ATP."""
    zones = sorted(
        {
            s.sid.split("_")[1]
            for s in model.species
            if s.sid is not None and s.sid.startswith("atp_z")
        },
        key=lambda z: int(z[1:]),
    )
    atp = " + ".join(
        f"{ids.alive(z)} * {ids.cells(z)} * {ids.species('atp', ids.cell_site(z))}"
        for z in zones
    )
    model.parameters += [
        _state(F_D, U.dimensionless, "temperature factor of the diffusion of oxygen"),
        _state(DO2, U.mmole_per_min, "oxygen delivery at the inflow"),
        _state(
            ATP_PER_MASS, _MMOLE_PER_KG, "ATP of the living cells per mass of liver"
        ),
        _state(S_WI, U.dimensionless, "ischemic injury of the warm ischemia"),
        _state(VO2_PER_MASS, _VO2_PER_MASS, "oxygen uptake per mass of the liver"),
    ]
    mass = ids.mass("li")
    model.rules += [
        AssignmentRule(
            F_D,
            f"exp(k_D_O2 * ({ids.TEMPERATURE} - T_ref))",
            U.dimensionless,
            name="temperature factor of the diffusion of oxygen",
            sboTerm=SBO.MATHEMATICAL_EXPRESSION,
        ),
        AssignmentRule(
            DO2,
            f"{ids.Q_PUMP} * ({ids.species('o2', 'in')} + {ids.species(HBO2, 'in')})",
            U.mmole_per_min,
            name="oxygen delivery at the inflow",
            sboTerm=SBO.MATHEMATICAL_EXPRESSION,
        ),
        AssignmentRule(
            ATP_PER_MASS,
            f"({atp})/{mass}",
            _MMOLE_PER_KG,
            name="ATP of the living cells per mass of liver",
            sboTerm=SBO.MATHEMATICAL_EXPRESSION,
        ),
        AssignmentRule(
            S_WI,
            f"WIT/(WIT + WI_ref) * exp(-WI_k * {ids.F_T} * time)",
            U.dimensionless,
            name="ischemic injury of the warm ischemia",
            sboTerm=SBO.MATHEMATICAL_EXPRESSION,
        ),
        AssignmentRule(
            VO2_PER_MASS,
            f"{ids.VO2}/{mass}",
            _VO2_PER_MASS,
            name="oxygen uptake per mass of the liver",
            sboTerm=SBO.MATHEMATICAL_EXPRESSION,
        ),
    ]


def _bile_rate(model: Model) -> None:
    """Add the bile rate per mass of the organ.

    The bile rate of the organ is the engine's: it reads the rate rule of the
    bile of the cell model, the secretion with the bile salts (`_cells`), in
    every zone.
    """
    model.parameters.append(
        _state(BILE_RATE_PER_MASS, _UL_PER_MIN_G, "bile rate per mass of the organ")
    )
    model.rules.append(
        AssignmentRule(
            BILE_RATE_PER_MASS,
            f"{ids.BILE_RATE}/(1000 g_per_kg * {ids.mass('li')})",
            _UL_PER_MIN_G,
            name="bile rate per mass of the organ",
            sboTerm=SBO.MATHEMATICAL_EXPRESSION,
        )
    )


def _circuit(model: Model, values: Mapping[str, Value] | None = None) -> Model:
    """Add what the circuit and the zones hold of the mechanism, in place.

    The oxygen bound to the carrier at every site of the perfusate and its path
    into the cells (`_carrier`), the start of the oxygen of the cells at the
    equilibrium with the fresh perfusate (`_oxygen_start`), the ischemic injury
    and the observers of the oxygen, the ATP and the bile (`_shared`,
    `_bile_rate`) and the positive area of the nuclear HMGB1 of the thirds of
    the lobulus (`_means`), which reads the HMGB1 of the cells of every zone
    (`hmgb1_z<k>_cell`, exposed by the engine). The constants of the mechanism are the liver's, which replaces the
    port of every zone by its own, and the constants of the laws the mechanism
    replaces are gone (`GONE`).

    Args:
        model: the composed model of the definition, whose perfusate has the
            inert quantities `DAMP`, `HBO2` and `BILE_ACIDS`.
        values: the constants of `REPERFUSION` of the definition (the fitted
            ones), by id; the others are the defaults of `REPERFUSION`.

    Returns:
        The model.

    Raises:
        ValueError: if the model has no zones or no signal in its perfusate, or
            for a constant which is none of `REPERFUSION`.
    """
    species = {s.sid for s in model.species}
    zones = sorted(
        {
            sid.split("_")[1]
            for sid in species
            if sid is not None and sid.startswith("atp_z")
        },
        key=lambda z: int(z[1:]),
    )
    if not zones or ids.species(DAMP, zones[0]) not in species:
        raise ValueError("The model needs zones and the signal in its perfusate.")
    model.parameters = [
        *(p for p in model.parameters if p.sid not in GONE),
        *constants(values),
    ]
    model.units = [
        *model.units,
        _VO2_PER_MASS,
        _MMOLE_PER_KG,
        _UL_PER_MIN_G,
        _L_PER_MMOLE,
        _MM_PER_MIN,
    ]
    _carrier(model, zones)
    _oxygen_start(model)
    _shared(model)
    _bile_rate(model)
    _means(model, zones)
    return model


def extension(values: Mapping[str, Value] | None = None) -> PerfusionExtension:
    """Get the mechanism of the package as an extension of the build of the library.

    The cells of the mechanism are the cell model's (`_cells`), what the circuit
    and the zones hold is the composed model's (`_circuit`), and the liver holds
    the constants of the mechanism, the temperature factor of the diffusion of
    oxygen and the ischemic injury once (`shared`), so a fit has one value of
    every constant. The states of the cells are observed per zone (`expose`), so
    a figure draws the hypoxia, the signal, the energy deficit, the injury and
    the restoration of a zone (`s_hyp_z1`, `dmg_z1`, `rep_z1`); their species
    (the HMGB1 of the two pools, the bile salts, the succinate and the fatty
    acids) the engine exposes of itself (`hmgb1_z1_cell`).

    Args:
        values: the constants of `REPERFUSION` of the definition (the fitted
            ones), by id; the others are the defaults of `REPERFUSION`.

    Returns:
        The extension, for `pkpdsim.perfusion.build` and `create_archive`.
    """
    return PerfusionExtension(
        cell=lambda model: _cells(model, values),
        shared=tuple(
            pid for pid in (*REPERFUSION, F_D, S_WI) if pid not in SHARED_BY_LIBRARY
        ),
        expose=(*STATES, INJURY, RESTORATION),
        composed=lambda model: _circuit(model, values),
    )
