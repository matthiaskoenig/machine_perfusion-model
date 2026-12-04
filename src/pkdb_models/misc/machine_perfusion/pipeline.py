"""The pipeline of the machine perfusion model: its analysis from the adopted fit.

`run_pipeline pkdb_models.misc.machine_perfusion` runs the steps side by side,
each a command of pkpdsim in a process of its own, and writes the output of
every step, its time, its CPU time and its peak memory into a folder of the run
below `results/pipeline/` (`pkpdsim.pipeline`):

    run_pipeline pkdb_models.misc.machine_perfusion --list
    run_pipeline pkdb_models.misc.machine_perfusion
    run_pipeline pkdb_models.misc.machine_perfusion --cores 12 --skip fit_NMP
    run_pipeline pkdb_models.misc.machine_perfusion --from petab -r /tmp/mp
    run_pipeline pkdb_models.misc.machine_perfusion --jobs 1

The analysis starts from the adopted fit (`fits` of the model object) and the
SBML the factory built from it:

1. the 3 simulation experiments (the flow study, the oxygen uptake of the
   literature and the donors),
2. the experiments over 100 draws of the fitted parameters (the bands),
3. the refit of the problem `NMP` with the recipe of the adopted record: one
   run of least squares from the start of the adopted run (`--start`, the `x0`
   of its `optimization_result.json`, written as `fitting/start_NMP.json`),
   seed 1234, its identifiability as the record has it (the 1D scans of the
   cost without re-optimization, `--no-reoptimize`) and the Fisher
   information; adopting a refit is a decision of the modeller and no step
   (`run_fit --adopt`, then `fits` of the model object and the factory),
4. the report of the adopted fit (`run_report --adopted`), its tables and
   figures from the record,
5. the factory rebuilds the models into the results and compares them with the
   ones of the package,
6. the fit problem as PEtab v2 (`run_petab`), its training and its validation
   problem, each with a README of what it holds, what it leaves out and what
   PEtab does not express, into `results/petab/NMP/training` and
   `.../validation`.

The model has no sensitivity analysis and no contexts of use (no
`run_sensitivity`, no `run_credibility`).

Every step writes below `{results}` (the results of the model, `-r` moves
them) and reads only the package (the adopted fit and the SBML), so no step
runs `after` another and the steps run side by side, the longest first, each
on the cores it is given (`cores`, `{cores}` of its arguments and the CPUs its
processes see) within the cores of the run (`--cores`, every CPU available by
default): the scans of the profiles of the refit run on `{cores}` threads of
the engine (sbmlsim-core) in the process of `run_fit`, the experiments in the
pool of the model (a worker per four experiments, one for the 3 experiments of
`simulate`), the draws of `uncertainty` in a pool of the cores of the step. The
cores and the memory are measured (2026-12-01, 20 CPUs, `timings.tsv`):
`fit_NMP` 8 min 29 s on 10.0 of its 12 cores and 1.8 GB (sbmlsim 0.60.0, the
optimization 4 min 12 s to the cost of the record adopted then, 171.27, and the 1D
scans of the 35 parameters without re-optimization; with re-optimization the
scans did not finish in 4 h 17 min), `factory` 30 s on one core and 1 GB (both
run as `--steps fit_NMP,factory`); from the full run side by side under sbmlsim
0.59.8, with the tests of another checkout on the same CPUs: `uncertainty`
11 min 57 s on 2.5 of its 4 cores and 6.7 GB, `report` 86 s, `simulate` 41 s and
`petab` 18 s on one core and 1 GB or less each.
`--jobs 1` runs one step at a time.
"""

from pathlib import Path

from pkpdsim.pipeline import Pipeline, Step

#: the recipe of the adopted fit `NMP_20261203_234348__f68f5` (its
#: `optimization_result.json`): one run of least squares from the start of the
#: run, not from a sample of the bounds, and its seed; the start is the `x0` of
#: the run, the best start of an exploration of the mechanism, an absolute path
#: since a step runs in the working directory of the pipeline
FIT_START = str(Path(__file__).parent / "fitting" / "start_NMP.json")
FIT_RUNS = "1"
FIT_SEED = "1234"

PIPELINE = Pipeline(
    description="The analysis of the machine perfusion model from its adopted fit.",
    steps=(
        Step(
            "fit_NMP",
            "run_fit",
            (
                "--subset",
                "NMP",
                "--start",
                FIT_START,
                "--runs",
                FIT_RUNS,
                "--seed",
                FIT_SEED,
                "--identifiability",
                "--no-reoptimize",
                "--cores",
                "{cores}",
                "-o",
                "{results}/fit",
            ),
            description="the refit of NMP from the start of the adopted fit, with its "
            "identifiability",
            cores=12,
            memory_gb=2,
        ),
        Step(
            "uncertainty",
            "run_simulation",
            (
                "--action",
                "simulate",
                "--experiments",
                "all",
                "--uncertainty",
                "-r",
                "{results}",
            ),
            description="the experiments over 100 draws of the fitted parameters",
            cores=4,
            memory_gb=7,
        ),
        Step(
            "report",
            "run_report",
            ("--adopted", "-o", "{results}/report"),
            description="the report of the adopted fit",
            cores=1,
            memory_gb=1,
        ),
        Step(
            "simulate",
            "run_simulation",
            (
                "--action",
                "simulate",
                "--experiments",
                "all",
                "-r",
                "{results}",
            ),
            description="the simulation experiments",
            cores=1,
            memory_gb=1,
        ),
        Step(
            "factory",
            "run_simulation",
            ("--action", "factory", "--rebuild", "-r", "{results}"),
            description="the factory rebuilds the models of the package",
            cores=1,
            memory_gb=1,
        ),
        Step(
            "petab",
            "run_petab",
            ("-o", "{results}/petab"),
            description="the training and the validation problem of the fit "
            "as PEtab v2",
            cores=1,
            memory_gb=1,
        ),
    ),
)
