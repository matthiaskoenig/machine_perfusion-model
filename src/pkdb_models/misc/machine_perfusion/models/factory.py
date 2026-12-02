"""Machine perfusion model factory.

Builds the model of the definition with the machine perfusion library and the
reperfusion injury of the package (`models/reperfusion.py`, an extension of
the build of the library, `pkpdsim.perfusion.PerfusionExtension`) and writes its
files and the COMBINE archive (`pkpdsim.perfusion.create_archive`): the three
SBML files of the rat liver in the circuit, the composed model whose zones hold
the cellular core (`<sid>.xml`), the core on its own (`<sid>_core.xml`, loadable
alone) and the flat model which is simulated (`<sid>_flat.xml`), the ODEs and
the antimony of the flat model, the anatomical figure of the liver in its
circuit (A, `<sid>_anatomy.svg`), the schematic of the circuit (B, `<sid>.svg`)
and the license texts. The interactive panels, the lobule map and the live figures of
the model (`panels.py`) are written into the flat model, so the model and its panels are
rebuilt together, and the setup drawing of the circuit with its knobs, the figure
of the app, next to it (`<sid>_setup.svg`, `<sid>_setup.json`), and the overview of
the model (`experiments/overview.py`), the information figure of the app
(`<sid>_overview.svg`, `app.INFORMATION_FIGURE`).
The archive holds all three models, the flat one as its master entry (see
`models/output/README.md`).
"""

from pathlib import Path
from typing import Any

from pkpdsim.perfusion import create_archive

from pkdb_models.misc.machine_perfusion import MODEL_BASE_PATH
from pkdb_models.misc.machine_perfusion.experiments.overview import (
    model_overview_figure,
)
from pkdb_models.misc.machine_perfusion.models.definition import (
    DEFINITION,
    REPERFUSION_VALUES,
)
from pkdb_models.misc.machine_perfusion.models.reperfusion import extension
from pkdb_models.misc.machine_perfusion.panels import FIGURES, MAPS, PANELS


def create_machine_perfusion_models(
    model_output_dir: Path,
) -> dict[str, dict[str, Any]]:
    """Build the rat liver in the circuit of the NMP flow study.

    Args:
        model_output_dir: directory of the model; the COMBINE archive and the
            license texts are written into its parent, the README of the
            archive is the tracked `README.md` there.

    Returns:
        The files of the model with their entries in the COMBINE archive.
    """
    files = create_archive(
        DEFINITION,
        model_output_dir,
        model="machine_perfusion",
        copyright="2026 Matthias König",
        readme=MODEL_BASE_PATH.parent / "README.md",
        extension=extension(REPERFUSION_VALUES),
        panels=[*PANELS.values(), *MAPS.values(), *FIGURES.values()],
        setup=True,
    )
    model_overview_figure().save(model_output_dir / f"{DEFINITION.sid}_overview.svg")
    return files


if __name__ == "__main__":
    create_machine_perfusion_models(MODEL_BASE_PATH)
