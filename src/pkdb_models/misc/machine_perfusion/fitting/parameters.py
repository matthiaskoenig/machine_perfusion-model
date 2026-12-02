"""Parameters of the fit of the machine perfusion model, with their bounds.

The constants which the data of the NMP flow study inform, shared by every
zone and every group (the groups differ only by their flow, their medium
changes and their liver weight, the anti-goal of the design): the constants
of the cellular core of the liver (`[core_liver_rat]` of the parameter
database of pkpdsim, `tables/perfusion.toml`, model choices of the ported
liver model), the glycogen of the cells at the start, the mechanisms of
`models/reperfusion.py` and the activation energy of the rates (the perfusions at 21
and 37 degC of Nösser 2020). The
start values are the defaults of the database unless a comment says
otherwise. A rate constant is per litre of cells. Where the default is a
guess of the ported model and nothing narrower is known, the bounds are one
to two decades below and above it (more below a fast exchange, whose upper
values all saturate); a comment gives the reason of a narrower or wider
bound. Not fitted: the fresh perfusate (the means of the study at 0 h), the
Michaelis constants and the steepness of the thresholds (no data resolve
them), the specific activities of the enzymes (placeholders of 1 ukat/mmol,
a scale which the enzyme contents absorb) and the circuit (the reservoir, the
tubing and the oxygenator, quantities of the protocol).
"""

from sbmlsim.fit import FitParameter

parameters_nmp: list[FitParameter] = [
    # the permeability of the exchange of oxygen between the sinusoid and the cells: the
    # tracer oxygen of the perfused rat liver is flow-limited, not barrier-limited
    # (Kassissia 1992), so well above the flow per volume of cells (about 5/min at 3 ml/min/g)
    FitParameter(
        pid="PS_O2",
        lower_bound=1.0,
        start_value=100.0,
        upper_bound=2000.0,
        unit="1/min",
    ),
    # the uptake of the oxygen of a carrier into the cells (`HBUP`), the facilitated
    # transport; without a carrier the dissolved oxygen alone (`PS_O2`) limits it
    FitParameter(
        pid="PS_HB",
        lower_bound=1.0,
        start_value=100.0,
        upper_bound=5000.0,
        unit="1/min",
    ),
    # the secretion of the bile salts into the bile (BSEP), whose choleresis adds to the
    # bile salt-independent flow (the uptake of the bile acids, NTCP, from the literature)
    FitParameter(
        pid="BSEP_Vmax",
        lower_bound=0.05,
        start_value=0.5,
        upper_bound=3.0,
        unit="mmole/min/l",
    ),
    # the restoration of the cells after the procurement and the ischemia: an ATP use
    # which falls as it is done (the high oxygen uptake of the first hours)
    FitParameter(
        pid="REP_Vmax",
        lower_bound=0.1,
        start_value=5.0,
        upper_bound=100.0,
        unit="mmole/min/l",
    ),
    FitParameter(
        pid="REP_cap",
        lower_bound=10.0,
        start_value=300.0,
        upper_bound=5000.0,
        unit="mM",
    ),
    FitParameter(
        pid="REP_wi",
        lower_bound=1e-3,
        start_value=0.5,
        upper_bound=5.0,
        unit="dimensionless",
    ),
    # the ROS of the reverse electron transport per oxidized succinate of the ischemia
    FitParameter(
        pid="RET_f",
        lower_bound=1e-4,
        start_value=0.1,
        upper_bound=10.0,
        unit="dimensionless",
    ),
    # the beta-oxidation of the fatty acids of the cells (with ketogenesis, an acid)
    FitParameter(
        pid="FAO_Vmax",
        lower_bound=1e-4,
        start_value=0.05,
        upper_bound=1.0,
        unit="mmole/min/l",
    ),
    # the activation energy of the rates of the core: the bile of Nösser 2020 at 21 and
    # 37 degC and the oxygen uptake of Fujita 1993 at 5 to 37 degC (about 48 kJ/mol)
    FitParameter(
        pid="Ea",
        lower_bound=15000.0,
        start_value=30944.8,
        upper_bound=90000.0,
        unit="J/mol",
    ),
    # the part of the trigger of necrosis which the signal alone gives to a cell with
    # its energy, the second route of death
    FitParameter(
        pid="NEC_f_sig",
        lower_bound=1e-3,
        start_value=0.1,
        upper_bound=1.0,
        unit="dimensionless",
    ),
    # the glucose import (`GLCIM`, both directions): the release of the
    # glucose of the glycogen into the perfusate
    FitParameter(
        pid="GLCIM_Vmax",
        lower_bound=0.1,
        start_value=100.0,
        upper_bound=1000.0,
        unit="mmole/min/l",
    ),
    # the glycogenolysis (`GLGP`): the perfusate glucose rises by 2 to 4 mM
    # within the first hours (500 ml, a 15 g liver), about 0.1 to 0.5
    # mmole/min per l of cells; the bounds a decade around both
    FitParameter(
        pid="GLGP_Vmax",
        lower_bound=0.02,
        start_value=0.2,
        upper_bound=10.0,
        unit="mmole/min/l",
    ),
    # the glycolysis (`GLC2PYR`), the source of the lactate and the protons of
    # the acidification: the reservoir HCO3 falls by about 9 mM in 5 h
    FitParameter(
        pid="GLC2PYR_Vmax",
        lower_bound=0.02,
        start_value=0.2,
        upper_bound=20.0,
        unit="mmole/min/l",
    ),
    # the ATP use (`ATPU`), which with the supply sets the ATP of the cells
    FitParameter(
        pid="ATPU_Vmax",
        lower_bound=0.05,
        start_value=5.0,
        upper_bound=100.0,
        unit="mmole/min/l",
    ),
    # the oxygenator (`k_oxy`, the rate constant of the inflow tubing towards its
    # target): the protocol gives the sweep gas, not this rate; with a higher
    # oxygen uptake the inflow pO2 of the study (45 to 60 kPa) depends on it
    FitParameter(
        pid="k_oxy",
        lower_bound=0.1,
        start_value=30.0,
        upper_bound=1e4,
        unit="1/min",
    ),
    # the reperfusion injury (`models/reperfusion.py`): the release of the damage
    # signal by the hypoxic and the dying cells and its level of half the drive, the
    # ROS production, the oxygen of half the hypoxia (0.13 to 0.39 mM in the cells, for a
    # hypoxia and no effective value of the supraphysiological inflow), the ROS
    # threshold and the rate of the necrosis and the translocation of HMGB1
    FitParameter(
        pid="HMGB1X_k",
        lower_bound=1e-6,
        start_value=1e-3,
        upper_bound=1.0,
        unit="1/min",
    ),
    FitParameter(
        pid="DAMP_content",
        lower_bound=1e-3,
        start_value=0.1,
        upper_bound=100.0,
        unit="mM",
    ),
    FitParameter(
        pid="DAMP_Km",
        lower_bound=1e-5,
        start_value=0.005,
        upper_bound=0.2,
        unit="mM",
    ),
    FitParameter(
        pid="ROSP_Vmax",
        lower_bound=1e-3,
        start_value=8e-3,
        upper_bound=5.0,
        unit="mmole/min/l",
    ),
    # the oxygen of half the hypoxia in the oxygen of the cells: 0.05 to 0.15 mM of a
    # cell in equilibrium with the plasma (the IRI model, tpm/iri, version 6, 0.05 to
    # 0.15 mM around its threshold of 0.1 mM), times the partition of 2.62 (Kassissia
    # 1992); a lower value moves the injury to the middle of the sinusoid, against the
    # histology
    FitParameter(
        pid="ROSP_o2",
        lower_bound=0.13,
        start_value=0.197,
        upper_bound=0.39,
        unit="mM",
    ),
    # the time constant of the injury before a cell dies: minutes to hours
    FitParameter(
        pid="NEC_tau",
        lower_bound=5.0,
        start_value=60.0,
        upper_bound=600.0,
        unit="min",
    ),
    # the ATP of the cells of half the energy deficit which kills (about 0.6 mM in an
    # oxygenated cell of the model)
    FitParameter(
        pid="NEC_atp",
        lower_bound=0.02,
        start_value=0.2,
        upper_bound=0.5,
        unit="mM",
    ),
    FitParameter(
        pid="NEC_k",
        lower_bound=1e-3,
        start_value=4e-3,
        upper_bound=1.0,
        unit="1/min",
    ),
    FitParameter(
        pid="HMGB1R_k",
        lower_bound=1e-4,
        start_value=0.013,
        upper_bound=1.0,
        unit="1/min",
    ),
    FitParameter(
        pid="HMGB1R_Km_ros",
        lower_bound=1e-3,
        start_value=0.04,
        upper_bound=1.0,
        unit="mM",
    ),
    # the content of the enzymes in the cells. The specific activities of the
    # model are placeholders of 1 ukat/mmol, so the content is the activity of
    # the cells in ukat per l of cells: the perfusate activity of the study, 1
    # to 70 ukat/l in 500 ml at 6 h, is released by a few to all of the 10 ml
    # of cells of a 15 g liver, i.e. 50 to 1e5 ukat/l of cells
    FitParameter(
        pid="ALT_content",
        lower_bound=10.0,
        start_value=2000.0,
        upper_bound=1e6,
        unit="mM",
    ),
    FitParameter(
        pid="AST_content",
        lower_bound=10.0,
        start_value=2000.0,
        upper_bound=1e6,
        unit="mM",
    ),
    FitParameter(
        pid="LDH_content",
        lower_bound=10.0,
        start_value=5000.0,
        upper_bound=1e6,
        unit="mM",
    ),
    # the bile secretion per l of living cells at saturating ATP (`BILE`); the
    # default is the bile of the first hour of the 3 ml/min/g group (30.7 ul/g); the
    # upper bound leaves room for the ATP saturation and the depletion of the bile salts
    FitParameter(
        pid="BILE_Vmax",
        lower_bound=7.66e-6,
        start_value=7.66e-4,
        upper_bound=7.66e-2,
        unit="1/min",
    ),
    # the ATP of half saturation of the bile secretion: the bile of the first
    # hour rises tenfold with the flow per gram of liver (3.6 ul/g at 1 ml/min/g
    # and 18 g, 45 ul/g at 3 ml/min/g and 8.5 g), which the saturation at the
    # 3 mM of ATP of the start of the default (0.1 mM) cannot give
    FitParameter(
        pid="BILE_Km_atp",
        lower_bound=0.01,
        start_value=0.1,
        upper_bound=30.0,
        unit="mM",
    ),
    # the ATP inhibition of the glycolysis (half inhibition), which decides
    # how far the glycolysis and the lactate export run at the ATP of the
    # cells
    FitParameter(
        pid="GLC2PYR_Ki_atp",
        lower_bound=0.15,
        start_value=1.5,
        upper_bound=15.0,
        unit="mM",
    ),
    # the glycogen of the cells at the start (glucosyl units), the store of
    # the glucose which the liver releases and of the lactate it exports;
    # from a fasted (20 mM) to a fed liver (the default 200 mM, about 300 mM
    # in a fed rat liver as the database notes it) and above
    FitParameter(
        pid="glyc_start",
        lower_bound=20.0,
        start_value=200.0,
        upper_bound=700.0,
        unit="mM",
    ),
    # the warm ischemia of the donor (`models/reperfusion.py`): the rate of the recovery
    # (the oxygen uptake of livers after 1 h of warm ischemia recovers within 2 h, Izamis
    # 2013), how much of the oxidative phosphorylation the full injury suppresses and
    # how fast it kills cells (ALT and AST rise in the first 3 h, Tolboom 2009)
    FitParameter(
        pid="WI_k",
        lower_bound=1e-3,
        start_value=0.02,
        upper_bound=0.2,
        unit="1/min",
    ),
    FitParameter(
        pid="WI_ox",
        lower_bound=0.05,
        start_value=0.7,
        upper_bound=0.98,
        unit="dimensionless",
    ),
    FitParameter(
        pid="WI_nec",
        lower_bound=1e-6,
        start_value=2e-4,
        upper_bound=0.05,
        unit="1/min",
    ),
]
"""The parameters of the fit `NMP`."""
