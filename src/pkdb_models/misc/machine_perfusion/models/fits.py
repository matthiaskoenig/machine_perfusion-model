"""The fitted parameters of the machine perfusion model, from its adopted fit.

The value of a fitted parameter, its uncertainty and the provenance of both come
from the record of its fit in `models/output/fits` (`MODEL.adopted_fits()`), see
`sbmlsim.fit.records.AdoptedRecords`; the definition takes them with
`parameter(pid, unit)`.

The intervals of the record are 1D cost scans without re-optimization (the
identifiability of the fit with `--no-reoptimize`): every other parameter stays
at the optimum, so an interval is the width of the valley along one axis and
no profile likelihood. sbmlsim labels them "profile likelihood"; `parameter`
names them what they are. The Fisher information of the fit is not of full
rank (rank 34 of 35):
the data leave flat directions undetermined, the capacities of the import of
glucose and of the lactate export (`GLCIM_Vmax`, `LACEX_Vmax`, saturating: a larger
value fits as well), the glycolysis `GLC2PYR_Vmax` against its ATP inhibition
`GLC2PYR_Ki_atp`, the damage signal (`DAMP_Vmax`, `DAMP_content`, only relative to
`DAMP_Km`), the ROS production `ROSP_Vmax` against the threshold of the necrosis
`NEC_ros`, and the bile secretion `BILE_Vmax` against its ATP saturation
`BILE_Km_atp`, along which the scans are much narrower than the uncertainty (TODO.md).
"""

import copy
from collections.abc import Mapping
from typing import Any

from sbmlutils.factory.units import UnitDefinition

from pkdb_models.misc.machine_perfusion import MODEL

__all__ = ["FITS", "SCAN", "parameter"]

FITS = MODEL.fit_records()

#: what the intervals of the record are, in place of sbmlsim's label
SCAN = "1D cost scan without re-optimization"

_PROFILE = "profile likelihood"


def _relabel(obj: object) -> None:
    """Replace the label of the profile likelihood in an uncertainty, in place."""
    for attribute in ("name", "notes"):
        text = getattr(obj, attribute, None)
        if isinstance(text, str):
            setattr(obj, attribute, text.replace(_PROFILE, SCAN))
    for child in getattr(obj, "uncertParameters", None) or ():
        _relabel(child)


def parameter(pid: str, unit: UnitDefinition) -> Mapping[str, Any]:
    """Get the value and uncertainty of a fitted parameter for the definition.

    Args:
        pid: the id of the parameter in the fit.
        unit: the unit of the parameter in the model.

    Returns:
        The keyword arguments of `AdoptedRecords.parameter` (`value`, `unit`,
        `uncertainties`) with the intervals labelled as the 1D cost scans
        without re-optimization they are (`SCAN`).
    """
    kwargs = dict(FITS.parameter(pid, unit=unit))
    uncertainties = copy.deepcopy(kwargs.get("uncertainties") or [])
    for uncertainty in uncertainties:
        _relabel(uncertainty)
    kwargs["uncertainties"] = uncertainties
    return kwargs
