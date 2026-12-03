# pkdb_models/misc/machine_perfusion

Loaded when working under `pkdb_models/misc/machine_perfusion/`. The
background and the references of the literature are in the `LITERATURE.md` of
the package, the protocol of the study in `data/README.md`, the open issues in
`TODO.md`.

Machine perfusion builds the rat liver in the circuit of its study with the machine perfusion
library of pkpdsim (`pkpdsim.perfusion`, `models/definition.py` a
`PerfusionDefinition`, the factory `pkpdsim.perfusion.create_archive`) and has a
`MODEL` with the factory, the data of the study (`data/convert_mp.py`, the
protocol of the study in `data/README.md`: 1, 2 and 3 ml/min per g of liver, 500
ml of perfusate, half of it changed, every perfusate sample at the outflow) and
the experiment of the study, `experiments/flow_rate.py` (`FlowRate`, a simulation
per group at its flow per g times its median liver weight and its medium changes,
the figures of
every observable against the data, the zones, the overview of the model and the
gradients on a mesh of the lobulus, `experiments/lobulus.py`), the donors of the
manuscript as scenarios (`experiments/donors.py`, `DonorGroups`, young male, young
female and old male), the oxygen uptake of rat livers perfused with erythrocytes from the
literature (`experiments/oxygen_uptake.py`, `OxygenUptake`; the background and the
references of the literature in `LITERATURE.md` of the package) and the fit `NMP` of
the study
(`fitting/`: the metadata `PerfusionMappingMetaData` with the flow, the medium
changes and the temperature of a group, a mapping per group and observable at
the observer of its sampling site, `Observable.site`, the nuclear HMGB1 and the
necrosis of the thirds of the lobulus, the shared constants of the core, the
glycogen and the fresh perfusate), whose adopted fit the definition
reads (`models/fits.py`, which labels the intervals of the record as the 1D cost
scans without re-optimization they are; `CORE`, `PERFUSATE`, the fresh perfusate
an effective value). The damage is the reperfusion injury of
`models/reperfusion.py`, built on the composed model of the library
(`models/factory.py`): hypoxic and dying cells release a signal which recirculates
with the perfusate and, together with the oxygen gradient, drives the ROS, the
loss of nuclear HMGB1 and the necrosis (the ramps and the oxygen constants of the
IRI model of `tpm/iri`, its necrosis as a smooth irreversible state).

The model simulates and fits on sbmlsim-core only, the engine of sbmlsim, which
takes the sparse solver (KLU) by itself for the liver of 20 zones: the model object
sets only the tolerances.

The analysis of the model from its adopted fit is the pipeline `pipeline.py`
(`pipeline=".pipeline:PIPELINE"` of `MODEL`, run by `run_pipeline
pkdb_models.misc.machine_perfusion`): the experiments, the bands over the draws of the
fit, the refit `fit_NMP` with its identifiability, the report of the adopted fit, the
factory compared with the package and PEtab; no sensitivity and no credibility.

The model is released as the model repository `matthiaskoenig/machine_perfusion-model`
(`RELEASE` of `__init__.py`, `release=` of `MODEL`, the concept DOI 10.5281/zenodo.24763323),
with the data of the study (the key `FlowRateNMP` stays provisional until the paper is
published). Its app (`APP` of `app.py`, which `MODEL` takes by reference, `app=".app:APP"`,
so the package builds no app at its import; code reads it with `MODEL.load_app()`): the
page `explorer` with its scenarios (the groups and the donors), the nine knobs, the scans
of the main settings and the setup drawing of the circuit as the control panel, without
study data, the page `study` of the same readouts with the study data at their
conditions, the page `data` of the live
figures and the overview of the model as the information figure (`<sid>_overview.svg`,
which the factory writes). `panels.py` declares what simulates: the conditions of the
experiments, the knobs of the setup drawing of the definition (`setup_figure`) and of the
model (`MODEL_KNOBS`: the medium changes, the oxygen carrier `Hb_T`, the warm ischemia
time and the donor), the small panels of the readouts of the explorer (`PANELS`) and of
the study page with the study data at their conditions (`STUDY_PANELS`), both with the
band of the draws of the adopted fit (`UNCERTAINTY`), the
lobule map (`MAPS`, no band) and the live figures of the data page (`FIGURES`,
`sbmlsim.panel.ExperimentFigure`: every figure of `FlowRate`, `DonorGroups` and
`OxygenUptake` against its data, with the knobs every group of the figure shares; the
refused knobs are `REFUSED_KNOBS` of the tests). It imports the definition and the
experiments; the setup drawing and its sidecar, which the factory writes for the archive,
are the drawing of the app (a test checks it). The factory writes the panels, the map and the live figures into the flat model. The
donor knob sets the factors of the donor of the model (`f_bile_donor`, `f_nec_donor`,
1 for the fitted young males), as `DonorGroups` does, so the fitted constants stay free
for the draws. The deferrals of the app are in `TODO.md` (App).
