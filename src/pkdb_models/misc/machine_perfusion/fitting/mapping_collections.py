"""Parameter fit problems for the machine perfusion model.

The data of a fit is selected from the fit mappings of the experiments, see
`sbmlsim.fit.helpers`: the filters on the metadata of the mappings select the
training data of the fit and exclude the rest; no data is an outlier and none
is held out for validation (the groups of the study are one experiment, which
the fit describes with one set of parameters, the anti-goal of the design).
The metadata of a mapping describes its curve, what a fit does with the curve
is decided here.
"""

from dataclasses import dataclass

from pkpdsim.metadata import PKPDMappingMetaData
from sbmlsim.console import console
from sbmlsim.experiment import SimulationExperiment
from sbmlsim.fit import FitMappingCollection
from sbmlsim.fit.helpers import MappingFilter, select_mappings

from pkdb_models.misc.machine_perfusion import MODEL


@dataclass(kw_only=True)
class PerfusionMappingMetaData(PKPDMappingMetaData):
    """Metadata for a fit mapping of the machine perfusion model.

    Besides the vocabulary of pkpdsim (the perfusate or the bile, the ex vivo
    route of a perfusion and the sampling site of the circuit) a curve of the
    study is described by the condition of its group: the portal flow per g of
    liver, the number of medium changes and the temperature of the circuit.
    They are the condition of a simulation and no parameter: the groups share
    every parameter of the model.

    Attributes:
        flow: the portal flow per g of liver of the group, e.g. `3 ml/min/g`.
        medium_changes: the number of medium changes of the group.
        temperature: the temperature of the perfusion, e.g. `37 degC`.
    """

    flow: str
    medium_changes: int
    temperature: str


def experiment_classes() -> list[type[SimulationExperiment]]:
    """Get the experiments whose mappings are selected."""
    # imported here, the experiments import the metadata of this module
    from pkdb_models.misc.machine_perfusion.experiments.donors import DonorGroups
    from pkdb_models.misc.machine_perfusion.experiments.flow_rate import FlowRate
    from pkdb_models.misc.machine_perfusion.experiments.oxygen_uptake import (
        OxygenUptake,
    )

    return [FlowRate, OxygenUptake, DonorGroups]


def mapping_collections(
    filters: MappingFilter | list[MappingFilter],
) -> dict[str, list[FitMappingCollection]]:
    """Select the data of a fit from the fit mappings of the experiments.

    The filters select the training data, the mappings which fail them are
    excluded; no data is an outlier.

    Args:
        filters: filters of the training data.

    Returns:
        The fit mapping collections of all kinds by experiment id.
    """
    return select_mappings(MODEL, experiment_classes(), filters)


def f_collections_nmp() -> dict[str, list[FitMappingCollection]]:
    """The NMP flow study, every group and observable, and the oxygen uptake."""
    return mapping_collections([])


if __name__ == "__main__":
    console.rule(title=f_collections_nmp.__name__, align="left", style="white")
    f_collections_nmp()
