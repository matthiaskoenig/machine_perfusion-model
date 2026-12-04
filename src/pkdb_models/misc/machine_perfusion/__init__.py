"""Machine perfusion: the rat liver in a normothermic machine perfusion.

The rat liver in the circuit of the NMP flow study (`data/FlowRateNMP`), built
with the machine perfusion library of pkpdsim (`pkpdsim.perfusion`): the pump
drives the perfusate from the reservoir through the oxygenator, the liver (a
chain of zones from periportal to pericentral, each with the cellular core of
the energy metabolism, the redox, the necrosis with the release of ALT, AST,
LDH and potassium, and the bile) and back into the reservoir. The definition of
the model is `models/definition.py`, the background and the references of the
literature are in `LITERATURE.md`.

The paths of the model and its model object `MODEL`, which the commands of
pkpdsim run by its package `pkdb_models.misc.machine_perfusion`: the model which
is simulated and the data of the study; the folders of the results are derived
by `MODEL`. The experiments of the study are `simulations.EXPERIMENTS`, the app
of the model `app.APP`, which `MODEL` takes by reference.
"""

from pathlib import Path

from pkpdsim.model import FigureSettings, PKPDModel, PKPDReleaseSettings
from sbmlsim.licenses import License
from sbmlsim.project import SimulatorSettings
from sbmlsim.release.settings import Author

MACHINE_PERFUSION_PATH = Path(__file__).parent

MODEL_BASE_PATH = MACHINE_PERFUSION_PATH / "models" / "output" / "models"
#: the flat model, which every simulation runs against (the composed model and
#: the cell model are beside it)
MODEL_PATH = MODEL_BASE_PATH / "machine_perfusion_liver_flat.xml"

#: the data of the study, a folder per study (`data/convert_mp.py`)
DATA_PATH = MACHINE_PERFUSION_PATH / "data"

#: the release settings of the model repository: its title, authors and DOI are
#: what the app cites (`app.py`); the DOI is the concept DOI of Zenodo, which
#: the first release (0.1.0) created. The author of the model is Matthias
#: König; the experimenters of Jena
#: University Hospital who generated the data are named in `data/README.md`
RELEASE = PKPDReleaseSettings(
    title=(
        "Rat liver in normothermic machine perfusion: a zonated model of function"
        " and injury"
    ),
    repository="matthiaskoenig/machine_perfusion-model",
    doi="10.5281/zenodo.24763323",
    authors=(
        Author(
            "König, Matthias",
            "0000-0003-1725-179X",
            (
                "University of Lübeck, Lübeck, Germany; "
                "University Hospital Schleswig-Holstein, Campus Lübeck, "
                "First Department of Medicine, Lübeck, Germany; "
                "Humboldt-Universität zu Berlin, Faculty of Life Sciences, "
                "Department of Biology, Institute of Theoretical Biology, Berlin, Germany"
            ),
        ),
    ),
    keywords=(
        "model",
        "machine perfusion",
        "normothermic machine perfusion",
        "liver",
        "rat",
        "zonation",
        "ischemia-reperfusion injury",
        "SBML",
    ),
    docker_image="matthiaskoenig/machine_perfusion",
    funding=(
        "Matthias König was supported by the Federal Ministry of Research, Technology and Space (BMFTR, Germany) within ATLAS by grant number 031L0304B and by the German Research Foundation (DFG) within the Research Unit Program FOR 5151 QuaLiPerF (Quantifying Liver Perfusion-Function Relationship in Complex Resection - A Systems Medicine Approach) by grant number 436883643 and by grant number 465194077 (Priority Programme SPP 2311, Subproject SimLivA). This work was supported by the BMBF-funded de.NBI Cloud within the German Network for Bioinformatics Infrastructure (de.NBI) (031A537B, 031A533A, 031A538A, 031A533B, 031A535A, 031A537C, 031A534A, 031A532B)."
    ),
    description=(
        "This repository provides the model of the rat liver in normothermic"
        " machine perfusion, a zonated liver of function and injury in the"
        " perfusion circuit of the NMP flow study."
    ),
    first_year=2026,
    data_license=License.CC_BY_4_0,
)

#: the year of the latest release of the model repository, which the app cites;
#: it is given and not the current year, so the citation of the app does not
#: change on New Year, and it is raised with a release of another year
RELEASE_YEAR = 2026

MODEL = PKPDModel(
    name="machine_perfusion",
    package=__name__,
    title="Rat liver in a normothermic machine perfusion",
    path=MACHINE_PERFUSION_PATH,
    model_path=MODEL_PATH,
    data_paths=(DATA_PATH,),
    archive_path=MODEL_BASE_PATH.parent / "machine_perfusion_model.omex",
    factory=".models.factory:create_machine_perfusion_models",
    experiments=".simulations:EXPERIMENTS",
    fit_definitions=".fitting.fitting:FIT_DEFINITIONS",
    # the adopted fit in `models/output/fits`, whose values and uncertainty the
    # definition takes (`models/fits.py`)
    fits=("NMP_20261203_234348__f68f5",),
    # the analysis of the model from its adopted fit, `run_pipeline`
    pipeline=".pipeline:PIPELINE",
    # simulated on sbmlsim-core, which takes the sparse solver of CVODE (KLU)
    # by itself above its threshold of states: the liver of 20 zones has about
    # 700 states, and the dense solver would dominate every simulation of the
    # model, the experiments and the fits
    simulator=SimulatorSettings(absolute_tolerance=1e-10, relative_tolerance=1e-10),
    figures=FigureSettings(formats=("svg",), legend_fontsize=10),
    # the app (`app.py`), built where it is needed (`MODEL.load_app()`), so the
    # package builds no app, no panels and no setup drawing at its import
    app=".app:APP",
    # the release of the model repository (`pkpd_release`)
    release=RELEASE,
)
"""The machine perfusion model: its commands, see `pkpdsim.model`."""
