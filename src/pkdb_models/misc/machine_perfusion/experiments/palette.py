"""The colours of the groups of the study, those of the manuscript.

The manuscript of the study (X. Chen, M. König et al., draft of 2025-08-30,
`data/README.md`) draws the flow groups in shades of one purple, `#9467bd` with
the opacity of the flow (the comments on its figures: `99`, `cc` and `ff`). The
colours here are these shades on a white background as opaque colours, since the
figures set the opacity of the curves of the animals themselves. The medium
changes are darker shades of the 3 ml/min/g group. The donor groups of the
manuscript (Figures 2 to 4) are black (the control, young males), red (females),
green (a short warm ischemia) and blue (old males).
"""

__all__ = [
    "DONOR_CONTROL",
    "DONOR_FEMALE",
    "DONOR_OLD",
    "DONOR_SHORT_WIT",
    "FLOW_1",
    "FLOW_2",
    "FLOW_3",
    "FLOW_3_MC1",
    "FLOW_3_MC2",
]

FLOW_1 = "#bfa4d7"
"""1 ml/min/g, the purple of the flow groups at an opacity of 0.6 on white."""

FLOW_2 = "#a985ca"
"""2 ml/min/g, the purple of the flow groups at an opacity of 0.8 on white."""

FLOW_3 = "#9467bd"
"""3 ml/min/g, the purple of the flow groups."""

FLOW_3_MC1 = "#6f4d8e"
"""3 ml/min/g with one medium change, a darker shade of the 3 ml/min/g group."""

FLOW_3_MC2 = "#4a3360"
"""3 ml/min/g with two medium changes, the darkest shade of the 3 ml/min/g group."""

DONOR_CONTROL = "#000000"
"""The donor control group of the manuscript, young males."""

DONOR_FEMALE = "#d62728"
"""The young female donors of the manuscript."""

DONOR_OLD = "#1f77b4"
"""The old male donors of the manuscript."""

DONOR_SHORT_WIT = "#2ca02c"
"""The young male donors with a short warm ischemia (sWIT) of the manuscript (a choice)."""
