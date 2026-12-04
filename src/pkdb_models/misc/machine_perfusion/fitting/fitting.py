"""Parameter fitting of the machine perfusion model.

The fit problem of the rat liver NMP flow study: the group means and SD of
every observable of every group (`mapping_collections`) and the shared
constants of the cellular core (`parameters`), see `FIT_DEFINITIONS`. The
commands `run_fit`, `run_report` and `run_identifiability` of pkpdsim run it
with the package of the model:

    run_fit pkdb_models.misc.machine_perfusion --subset=NMP --runs=10 --cores=10 --seed=1234 --method=LSQ --strategy=ALL

The adopted fit `NMP_20261203_234348__f68f5` (`models/output/fits`) is one run
under the count weights per row of sbmlsim 0.60 (`count_weighting="row"`) from
the start `start_NMP.json` of this folder (the `x0` of the record), the optimum
of the previous adopted fit `NMP_20261201_114311__1a3cb`, refitted after the
oxygen of the cells starts at the equilibrium with the fresh perfusate. That fit
was one run from the optimum of `NMP_20261112_092524__13b4d` (under the smallest
count), one run from the values of an exploration of the reperfusion injury
outside of `run_fit` (a least-squares fit of the same simulations with its own
residuals, see `models/reperfusion.py`). Its identifiability is the 1D scans
of the cost without the re-optimization of the other parameters:

    run_fit pkdb_models.misc.machine_perfusion --subset=NMP --runs=1 --seed=1234 --method=LSQ --strategy=ALL --start=pkdb_models/misc/machine_perfusion/fitting/start_NMP.json
    run_identifiability pkdb_models.misc.machine_perfusion <parameters.json of the fit> --no-reoptimize

and `run_fit pkdb_models.misc.machine_perfusion --adopt NMP_20261203_234348__f68f5`
adopts it. The results, figures and the report are written into the fit folder of
the model (`MODEL.fit_dir`), unless `--output_dir` is given. The step `fit_NMP` of
the pipeline (`pipeline.py`) repeats the run.
"""

from pkpdsim.fit import default_fit_settings
from sbmlsim.fit.cli import FitDefinition

from pkdb_models.misc.machine_perfusion import DATA_PATH, MACHINE_PERFUSION_PATH
from pkdb_models.misc.machine_perfusion.fitting.mapping_collections import (
    f_collections_nmp,
)
from pkdb_models.misc.machine_perfusion.fitting.parameters import parameters_nmp

#: settings of the fits, stored with the result and read back by the report
FIT_SETTINGS = default_fit_settings(absolute_tolerance=1e-10)

#: the fit problems of the machine perfusion model, the keys are the
#: `--subset` argument
FIT_DEFINITIONS: dict[str, FitDefinition] = {
    # every group and observable of the NMP flow study
    "NMP": FitDefinition(
        mapping_collections=f_collections_nmp,
        parameters=parameters_nmp,
        base_path=MACHINE_PERFUSION_PATH,
        data_path=DATA_PATH,
        settings=FIT_SETTINGS,
    ),
}
