"""The simulation experiments of the machine perfusion model, by group.

They are the registry of `MODEL`, the experiments its commands simulate.
"""

from sbmlsim.experiment import SimulationExperiment

from pkdb_models.misc.machine_perfusion import MODEL
from pkdb_models.misc.machine_perfusion.experiments.donors import DonorGroups
from pkdb_models.misc.machine_perfusion.experiments.flow_rate import FlowRate
from pkdb_models.misc.machine_perfusion.experiments.oxygen_uptake import OxygenUptake

EXPERIMENTS: dict[str, list[type[SimulationExperiment]]] = {
    "studies": [FlowRate, OxygenUptake, DonorGroups],
}
EXPERIMENTS["all"] = EXPERIMENTS["studies"]


if __name__ == "__main__":
    MODEL.run_simulation_experiments(EXPERIMENTS["all"], MODEL.simulation_dir / "all")
