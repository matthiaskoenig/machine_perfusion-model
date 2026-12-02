"""Convert the workbooks of the rat liver NMP flow study into tables of study format 1.

The study (Xinpei Chen, animals XPC-088 to XPC-106) perfused livers of rats after
circulatory death (DCD donors) for 6 h at a portal flow of 1, 2 or 3 ml/min per
g of liver, the last two groups of 3 ml/min/g with half of the perfusate
changed once (`3ml/min+MC`) or twice (`3ml/min+2MC`), the protocol of the study
in `README.md`. The workbooks in `raw/` (`01` to `05`, copied
from the repository `mp`, see `README.md`) are converted into the hidden tables
`FlowRateNMP/.FlowRateNMP_<source>.tsv` which the experiments read as the tables
of every study (`PKPDSimulationExperiment.load_dataframe`):

* `Bile`: the hourly bile production, in `µl` and in `µl/g` of liver, 1 to 6 h,
* `Enzymes`: ALT, AST, LDH (`µmol/l/s`) and glucose (`mmol/l`) of the perfusate,
  0 to 6 h,
* `BloodGas`: HCO3, K (`mmol/l`), pH and pO2 (`kPa`) at 0, 1, 3 and 5 h,
* `Pressure`: the pressure of the portal vein (`mmHg`) every 10 min,
* `HMGB1`: the positive area rate (`%`) of the immunostaining of the pericentral and
  periportal zone at 2, 4 and 6 h,
* `TabIndividuals`: body weight, liver weight and warm ischemia time (WIT) of every
  animal, `TabInterventions`: the medium changes.

A source has a row per animal (`individual`, its `value`) and a row per group (its
`count` of animals with a value, the `mean` and the sample `sd` of these animals,
computed here: the workbooks give the population SD and a wrong `N`). A value which
the workbook marks as not measurable (`*` or `/`) is a row without a value, a value above a
limit (`>17.27`) is the limit with the sign in the `comments`. The label of a row is
`<quantity>_<group>`, e.g. `alt_flow3_MC`, the same for the animals and the group.

The script is deterministic: `uv run --extra machine-perfusion python -m
pkdb_models.misc.machine_perfusion.data.convert_mp` (the extra brings openpyxl) rewrites the tables from `raw/`.
"""

import argparse
import csv
import itertools
import math
import re
import statistics
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

import openpyxl
from pkpdsim.data import INDIVIDUAL_COLUMNS, INTERVENTION_COLUMNS, MEASUREMENT_COLUMNS

#: the key of the study until its citation is known (TODO.md)
STUDY = "FlowRateNMP"

DATA_PATH = Path(__file__).parent
RAW_PATH = DATA_PATH / "raw"

NA = "NA"

#: the groups: name in the workbooks, key of the label and medium changes
GROUPS: dict[str, tuple[str, str]] = {
    "1ml/min": ("flow1", "none"),
    "2ml/min": ("flow2", "none"),
    "3ml/min": ("flow3", "none"),
    "3ml/min+MC": ("flow3_MC", "MC1"),
    "3ml/min+2MC": ("flow3_2MC", "MC2"),
}

#: the group of every animal (`combine_flow_rate_data.py`), which the sheets agree with
ANIMAL_GROUP: dict[int, str] = {
    **dict.fromkeys((93, 94, 95), "1ml/min"),
    **dict.fromkeys((88, 89, 90, 91, 92), "2ml/min"),
    **dict.fromkeys((96, 97, 98), "3ml/min"),
    **dict.fromkeys((99, 103, 104, 105, 106), "3ml/min+MC"),
    **dict.fromkeys((100, 101, 102), "3ml/min+2MC"),
}

GROUP_NAME = re.compile(r"^(\d)\s*ml/min\s*([+-]\s*(?:2)?MC)?$")
ANIMAL_ID = re.compile(r"^XPC-(\d{3})$")
IMAGE_ID = re.compile(r"^([CP])-(\d)h-(\d)ml(MC|2MC)?-(\d+)-(\d+)\.jpg")

SOURCES = ("Bile", "Enzymes", "BloodGas", "Pressure", "HMGB1", "Histology")

Row = dict[str, object]


@dataclass(frozen=True)
class Quantity:
    """A measured quantity, the text of its rows."""

    key: str
    measurement_type: str
    substance: str | None
    tissue: str
    unit: str
    method: str | None = None


def group_name(text: object) -> str | None:
    """Get the name of a group of a header cell, `None` for another cell.

    The pressure workbook spells the medium changes `3ml/min-MC`.
    """
    if not isinstance(text, str):
        return None
    match = GROUP_NAME.match(text.strip())
    if not match:
        return None
    name = f"{match[1]}ml/min"
    if match[2]:
        name += "+" + match[2].lstrip("+-").strip()
    return name


def animal_id(text: object) -> str | None:
    """Get the id of an animal `XPC-093` of a cell, `None` for another cell."""
    if isinstance(text, str) and ANIMAL_ID.match(text.strip()):
        return text.strip()
    return None


def animal_number(animal: str) -> int:
    """Get the number of an animal id."""
    return int(animal.removeprefix("XPC-"))


def number(value: object) -> tuple[float | None, str | None]:
    """Read a cell as a number and the comment which the cell implies.

    Returns:
        the value (`None` for an empty cell or a `*` or `/`, which the workbooks write for
        a value which could not be measured) and the comment.
    """
    if value is None:
        return None, None
    if isinstance(value, (int, float)):
        return float(value), None
    text = str(value).strip()
    if text in ("*", "/"):
        return None, f"not measured (marked {text} in the workbook)"
    if text.startswith(">"):
        return float(text[1:]), f"above the limit {text[1:]} ({text} in the workbook)"
    return float(text), None


def label(quantity: str, group: str) -> str:
    """Get the label of the rows of a quantity of a group, e.g. `alt_flow3_MC`."""
    return f"{quantity}_{GROUPS[group][0]}"


def measurement_rows(
    quantity: Quantity,
    values: Iterable[tuple[str, str, float, float | None, str | None]],
    time_unit: str,
    comments: str | Mapping[str, str] | None = None,
) -> list[Row]:
    """Make the rows of a quantity: a row per animal and a row per group and time.

    Args:
        quantity: the quantity, its `key` is the first part of the label.
        values: `(group, animal, time, value, comment)` of every measurement;
            `value` `None` is a measurement without a value.
        time_unit: the unit of the time.
        comments: the comment of every row of the quantity, or the comment of
            the rows of every group.
    """
    by_group: dict[tuple[str, float], list[tuple[str, float | None, str | None]]] = {}
    for group, animal, time, value, comment in values:
        by_group.setdefault((group, time), []).append((animal, value, comment))

    rows: list[Row] = []
    for (group, time), animals in by_group.items():
        text = comments.get(group) if isinstance(comments, Mapping) else comments
        base: Row = {
            "study": STUDY,
            "group": group,
            "intervention": GROUPS[group][1],
            "measurement_type": quantity.measurement_type,
            "calculation_type": NA,
            "choice": NA,
            "substance": quantity.substance,
            "tissue": quantity.tissue,
            "method": quantity.method,
            "label": label(quantity.key, group),
            "time": time,
            "time_unit": time_unit,
            "unit": quantity.unit,
        }
        for animal, value, comment in sorted(animals, key=lambda a: a[0]):
            texts = [t for t in (text, comment) if t]
            rows.append(
                {
                    **base,
                    "individual": animal,
                    "count": 1,
                    "value": value,
                    "comments": "; ".join(texts) if texts else None,
                }
            )
        present = [v for _, v, _ in animals if v is not None]
        rows.append(
            {
                **base,
                "count": len(present),
                "calculation_type": "sample mean",
                "mean": statistics.fmean(present) if present else None,
                "sd": statistics.stdev(present) if len(present) > 1 else None,
                "comments": text,
            }
        )
    return rows


def sheet_rows(path: Path, sheet: str) -> list[list[object]]:
    """Read the values of a sheet of a workbook, row by row."""
    workbook = openpyxl.load_workbook(path, data_only=True, read_only=True)
    try:
        return [list(row) for row in workbook[sheet].iter_rows(values_only=True)]
    finally:
        workbook.close()


def wide_columns(
    rows: Sequence[Sequence[object]], group_row: int, id_row: int
) -> dict[int, tuple[str, str]]:
    """Get the group and the animal of every column of a table with animals in columns.

    A group name is above its first animal, the columns up to the next name belong
    to it.
    """
    columns: dict[int, tuple[str, str]] = {}
    group: str | None = None
    for column, (name, animal_cell) in enumerate(
        zip(rows[group_row], rows[id_row], strict=False)
    ):
        group = group_name(name) or group
        animal = animal_id(animal_cell)
        if animal and group:
            columns[column] = (group, animal)
    return columns


def check_group(group: str, animal: str) -> None:
    """Check the group of an animal against the one of the study."""
    expected = ANIMAL_GROUP[animal_number(animal)]
    if expected != group:
        raise ValueError(f"{animal} is in {group} but belongs to {expected}")


def read_animals(raw: Path, measured: Iterable[str] = ()) -> list[Row]:
    """Read the animals: weights and warm ischemia time of the workbook of the bile.

    Args:
        raw: the folder of the workbooks.
        measured: the animals with measurements in the other workbooks, an animal
            which the workbook of the bile lacks has no weights (`NA`).
    """
    rows = sheet_rows(raw / "01_bile_WIT.xlsx", "bile and WIT")
    columns = wide_columns(rows, 1, 2)
    measurements = (
        (3, "body weight", "g"),
        (4, "liver weight", "g"),
        (5, "warm ischemia time", "min"),
    )
    table: list[Row] = []
    for column, (group, animal) in columns.items():
        check_group(group, animal)
        for index, kind, unit in measurements:
            value, _ = number(rows[index][column])
            table.append(
                {
                    "study": STUDY,
                    "name": animal,
                    "group": group,
                    "measurement_type": kind,
                    "count": 1,
                    "value": value,
                    "unit": unit,
                    "comments": (
                        "liver weight after NMP" if kind == "liver weight" else None
                    ),
                }
            )
    listed = {row["name"] for row in table}
    for animal in sorted(set(measured) - listed):
        group = ANIMAL_GROUP[animal_number(animal)]
        for _, kind, unit in measurements:
            table.append(
                {
                    "study": STUDY,
                    "name": animal,
                    "group": group,
                    "measurement_type": kind,
                    "count": 1,
                    "unit": unit,
                    "comments": "not in the workbook of the bile and the weights",
                }
            )
    return table


def read_bile(raw: Path) -> list[Row]:
    """Read the hourly bile production: per animal in `µl` and per `g` liver."""
    rows = sheet_rows(raw / "01_bile_WIT.xlsx", "bile and WIT")
    columns = wide_columns(rows, 1, 2)
    comment = "bile produced in the hour before the time"
    result: list[Row] = []
    for first, quantity in (
        (6, Quantity("bile", "bile volume", None, "bile", "µl")),
        (
            13,
            Quantity(
                "bile_per_g", "bile volume per liver weight", None, "bile", "µl/g"
            ),
        ),
    ):
        values = []
        for hour in range(1, 7):
            row = rows[first + hour - 1]
            if not str(row[0]).startswith(f"{hour}h bile"):
                raise ValueError(f"Unexpected row of the bile: {row[0]!r}")
            for column, (group, animal) in columns.items():
                check_group(group, animal)
                value, _ = number(row[column])
                values.append((group, animal, float(hour), value, None))
        result += measurement_rows(quantity, values, "hr", comment)
    return result


#: the sheets of the enzymes workbook
ENZYMES = (
    ("ALT", Quantity("alt", "activity concentration", "ALT", "perfusate", "µmol/l/s")),
    ("AST", Quantity("ast", "activity concentration", "AST", "perfusate", "µmol/l/s")),
    ("LDH", Quantity("ldh", "activity concentration", "LDH", "perfusate", "µmol/l/s")),
    ("Glucose", Quantity("glc", "concentration", "glucose", "perfusate", "mmol/l")),
)


def read_enzymes(raw: Path) -> list[Row]:
    """Read the enzymes and the glucose of the perfusate, hourly from 0 to 6 h."""
    result: list[Row] = []
    for sheet, quantity in ENZYMES:
        rows = sheet_rows(raw / "02_ALT_AST_glucose_LDH.xlsx", sheet)
        columns = wide_columns(rows, 1, 2)
        values = []
        for row in rows[3:]:
            if not isinstance(row[0], (int, float)):
                break
            for column, (group, animal) in columns.items():
                check_group(group, animal)
                if row[column] is None:
                    continue
                value, comment = number(row[column])
                values.append((group, animal, float(row[0]), value, comment))
        result += measurement_rows(quantity, values, "hr")
    return result


#: the sheets of the blood gas workbook
BLOOD_GAS = (
    ("HCO3", Quantity("hco3", "concentration", "bicarbonate", "perfusate", "mmol/l")),
    ("K+", Quantity("k", "concentration", "potassium", "perfusate", "mmol/l")),
    ("PH", Quantity("ph", "pH", None, "perfusate", "dimensionless")),
    ("pO2(kPA)", Quantity("po2", "partial pressure", "oxygen", "perfusate", "kPa")),
)

#: the times of the blood gas analyses
BLOOD_GAS_TIMES = (0.0, 1.0, 3.0, 5.0)

#: values of the sheet `pO2(kPA)` which disagree with the sheet `PO2(mmHg)` of the same
#: workbook (a typo: 3.77 and 12.5 kPa against 259.7 and 326.9 mmHg), replaced by the
#: value of the same measurement in the workbooks of the donor groups, which the sheet
#: `PO2(mmHg)` corroborates (253.3 and 318.9 mmHg against its 259.7 and 326.9, 2.5 %):
#: XPC-105 is a female of the donor groups and a liver of 3 ml/min with a medium change
#: of the flow study, so both tables carry its pO2 and they agree with this value
PO2_CORRECTIONS: dict[tuple[str, str, float], tuple[float, str]] = {
    ("pO2(kPA)", "XPC-105", 1.0): (
        33.77,
        "33.77 kPa of the workbooks of the donor groups, 259.7 mmHg (34.62 kPa) of the "
        "sheet PO2(mmHg); the sheet pO2(kPA) has 3.77 kPa, a typo",
    ),
    ("pO2(kPA)", "XPC-105", 3.0): (
        42.51,
        "42.51 kPa of the workbooks of the donor groups, 326.9 mmHg (43.58 kPa) of the "
        "sheet PO2(mmHg); the sheet pO2(kPA) has 12.5 kPa, a typo",
    ),
}


def sampling_site(sites: Sequence[str]) -> str:
    """Get the comment of the sampling site which the table of a group names.

    The table of a group names its site above the values: `outflow` for HCO3
    and pH, `inflow` for pO2, and for K `outflow` in the groups of 3 ml/min and
    both `inflow` and `outflow` in the groups of 1 and 2 ml/min, above one value
    per time, so the site of these values is not stated.
    """
    if len(sites) == 1:
        return f"sampling site in the workbook: {sites[0]}"
    return (
        f"sampling site in the workbook: {' and '.join(sites)} named above one "
        "value per time, the site of the value is not stated"
    )


def check_sites(sheet: str, with_site: set[str], with_values: set[str]) -> None:
    """Check that every group of a sheet of the blood gas has a site and values.

    Raises:
        ValueError: naming the groups with values and no sampling site and the
            groups with a sampling site and no values.
    """
    without_site = sorted(with_values - with_site)
    without_values = sorted(with_site - with_values)
    if without_site or without_values:
        raise ValueError(
            f"The sheet {sheet}: groups with values and no sampling site "
            f"{without_site}, groups with a sampling site and no values "
            f"{without_values}"
        )


def read_blood_gas(raw: Path) -> list[Row]:
    """Read HCO3, K, pH and pO2: a table per group with the sampling site it names."""
    result: list[Row] = []
    for sheet, quantity in BLOOD_GAS:
        rows = sheet_rows(raw / "03_HCO3_K_PH_PO2.xlsx", sheet)
        group: str | None = None
        sites_of: dict[str, list[str]] = {}
        values = []
        for row in rows:
            first = row[0]
            name = group_name(first)
            if name:
                group = name
            elif first in ("inflow", "outflow") and group:
                sites_of.setdefault(group, []).append(str(first))
            elif (animal := animal_id(first)) and group:
                second = row[1]
                if all(cell is None for cell in row[1:5]) or (
                    isinstance(second, str) and second != "*"
                ):
                    continue  # the list of the raw data files under the tables
                check_group(group, animal)
                for time, cell in zip(BLOOD_GAS_TIMES, row[1:5], strict=True):
                    if cell is None:
                        continue
                    value, comment = number(cell)
                    fixed = PO2_CORRECTIONS.get((sheet, animal, time))
                    if fixed is not None:
                        value, comment = fixed
                    values.append((group, animal, time, value, comment))
        comments = {group: sampling_site(sites) for group, sites in sites_of.items()}
        check_sites(sheet, set(comments), {group for group, *_ in values})
        result += measurement_rows(quantity, values, "hr", comments)
    return result


def read_pressure(raw: Path) -> list[Row]:
    """Read the pressure of the portal vein, every 10 min."""
    rows = sheet_rows(raw / "05_PV.pressure.xlsx", "PV pressure(mmHg)")
    columns = wide_columns(rows, 0, 1)
    quantity = Quantity("pv", "pressure", None, "portal vein", "mmHg")
    values = []
    for row in rows[2:]:
        if not isinstance(row[0], (int, float)):
            break
        for column, (group, animal) in columns.items():
            check_group(group, animal)
            value, comment = number(row[column])
            values.append((group, animal, float(row[0]), value, comment))
    return measurement_rows(quantity, values, "min")


HMGB1_GROUPS = {
    ("1", None): "1ml/min",
    ("2", None): "2ml/min",
    ("3", None): "3ml/min",
    ("3", "MC"): "3ml/min+MC",
    ("3", "2MC"): "3ml/min+2MC",
}
HMGB1_ZONES = {"C": "pericentral", "P": "periportal"}


def read_hmgb1(raw: Path) -> list[Row]:
    """Read the positive area rate of HMGB1, the mean of the images of an animal.

    The images are named `<zone>-<time>h-<group>-<animal>-<image>.jpg`. The sheet
    `flow rate group (6h)` has the images at 6 h of every group, the sheet
    `MC group` the images at 2, 4 and 6 h of the groups of 3 ml/min. The images at
    6 h are in both sheets with the same rates, except the pericentral images of
    `3ml/min+MC`, each 0.5 higher in `MC group` (mean 5.6 against 5.1). The images
    at 6 h are read from `flow rate group (6h)`, whose mean is the mean of its
    images; the difference is an open question of the README.
    """
    images: dict[tuple[str, str, int, float], dict[str, float]] = {}
    for sheet in ("flow rate group (6h)", "MC group"):
        for row in sheet_rows(raw / "04_HMGB1.xlsx", sheet):
            for cell, rate in itertools.pairwise(row):
                match = IMAGE_ID.match(cell) if isinstance(cell, str) else None
                if not match or not isinstance(rate, (int, float)):
                    continue
                zone, hours, flow, change, animal, image = match.groups()
                if sheet == "MC group" and hours == "6":
                    continue  # the images at 6 h are those of the first sheet
                group = HMGB1_GROUPS[(flow, change)]
                key = (HMGB1_ZONES[zone], group, int(animal), float(hours))
                found = images.setdefault(key, {})
                if found.setdefault(image, float(rate)) != float(rate):
                    raise ValueError(f"Two values of the image {cell}")

    result: list[Row] = []
    for zone, key in (
        ("pericentral", "hmgb1_pericentral"),
        ("periportal", "hmgb1_periportal"),
    ):
        quantity = Quantity(
            key, "positive area rate", "HMGB1", f"liver {zone}", "%", "immunostaining"
        )
        values = []
        for (z, group, number_, time), found in images.items():
            if z != zone:
                continue
            animal = f"XPC-{number_:03d}"
            check_group(group, animal)
            values.append((group, animal, time, statistics.fmean(found.values()), None))
        values.sort(key=lambda v: (v[0], v[2], v[1]))
        result += measurement_rows(
            quantity,
            values,
            "hr",
            "mean of the positive area rate of the images of the animal",
        )
    return result


#: the sheet `Individual` of `06_HE_SUZUKI.xlsx`, as text (`README.md`)
HISTOLOGY_FILE = "06_HE_SUZUKI_Individual.tsv"

#: the columns of the grade of the necrosis (`Single cell necrosis`) of the sheet
NECROSIS_COLUMNS = {"pericentral": 10, "periportal": 11}

#: the fraction of necrotic cells (%) of a grade of the score, the middle of its
#: class in Table 1 of the manuscript (none, <30 %, 31 to 60 %, >60 %)
NECROSIS_GRADE = {0: 0.0, 1: 15.0, 2: 45.5, 3: 80.0}

HISTOLOGY_TIME = re.compile(r"^(\d)h$")


def read_histology(raw: Path) -> list[Row]:
    """Read the necrosis of the histology, the fraction of necrotic cells.

    Every animal and time has three regions of interest per zone with a grade
    of the necrosis (HE staining, modified Suzuki score). A grade is the middle
    of its class (`NECROSIS_GRADE`), the value of an animal the mean of its
    regions. Group, animal and time are given in the first row of their block.
    XPC-104, which is in no other workbook and has no weight, and the rows
    without a grade are left out.
    """
    path = raw / HISTOLOGY_FILE
    with path.open(newline="", encoding="utf-8") as handle:
        lines = list(csv.reader(handle, delimiter="\t"))
    regions: dict[tuple[str, str, str, float], list[float]] = {}
    group, animal, hours = None, None, None
    for row in lines[2:]:
        group = group_name(row[0]) or group
        animal = row[1].strip().upper() or animal
        match = HISTOLOGY_TIME.match(row[2].strip())
        hours = float(match.group(1)) if match else (None if row[2].strip() else hours)
        if group is None or hours is None or animal is None:
            continue
        if not ANIMAL_ID.match(animal) or animal == "XPC-104":
            continue
        for zone, column in NECROSIS_COLUMNS.items():
            grade = row[column].strip()
            if grade:
                regions.setdefault((zone, group, animal, hours), []).append(
                    NECROSIS_GRADE[int(float(grade))]
                )
    result: list[Row] = []
    for zone in NECROSIS_COLUMNS:
        quantity = Quantity(
            f"necrosis_{zone}",
            "necrosis fraction",
            NA,
            f"liver {zone}",
            "%",
            "HE staining, modified Suzuki score",
        )
        values = []
        for (z, group_, animal_, time), fractions in regions.items():
            if z != zone:
                continue
            check_group(group_, animal_)
            values.append((group_, animal_, time, statistics.fmean(fractions), None))
        values.sort(key=lambda v: (v[0], v[2], v[1]))
        result += measurement_rows(
            quantity,
            values,
            "hr",
            "mean over the regions of the animal of the middle of the class of the "
            "grade (none, <30 %, 31 to 60 %, >60 %), semi-quantitative",
        )
    return result


def interventions() -> list[Row]:
    """Make the table of the interventions: the medium changes of the groups."""
    comments = (
        "half of the perfusate (250 of 500 ml) changed once, at 3 h, the protocol "
        "(data/README.md); the workbooks record only the number of the changes"
    )
    return [
        {
            "study": STUDY,
            "name": "none",
            "measurement_type": "medium change",
            "comments": "no change of the perfusion medium",
        },
        {
            "study": STUDY,
            "name": "MC1",
            "measurement_type": "medium change",
            "comments": comments,
        },
        {
            "study": STUDY,
            "name": "MC2",
            "measurement_type": "medium change",
            "comments": comments.replace("once, at 3 h", "twice, at 2 h and 4 h"),
        },
    ]


def text(value: object) -> str:
    """Format a cell of a table, `NA` for a missing value."""
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return NA
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def write_table(path: Path, rows: Sequence[Row], columns: Sequence[str]) -> None:
    """Write a hidden table of study format 1."""
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(columns)
        for row in rows:
            unknown = set(row) - set(columns)
            if unknown:
                raise ValueError(f"Unknown columns {sorted(unknown)} in {path.name}")
            writer.writerow([text(row.get(column)) for column in columns])


def convert(raw: Path, out: Path) -> list[Path]:
    """Write the tables of the study from the workbooks in `raw` into `out`.

    Returns:
        the written files.
    """
    out.mkdir(parents=True, exist_ok=True)
    readers = {
        "Bile": read_bile,
        "Enzymes": read_enzymes,
        "BloodGas": read_blood_gas,
        "Pressure": read_pressure,
        "HMGB1": read_hmgb1,
        "Histology": read_histology,
    }
    written = []
    measured: set[str] = set()
    for source, reader in readers.items():
        path = out / f".{STUDY}_{source}.tsv"
        rows = reader(raw)
        measured |= {str(row["individual"]) for row in rows if "individual" in row}
        write_table(path, rows, MEASUREMENT_COLUMNS)
        written.append(path)
    path = out / f".{STUDY}_TabIndividuals.tsv"
    write_table(path, read_animals(raw, measured), INDIVIDUAL_COLUMNS)
    written.append(path)
    path = out / f".{STUDY}_TabInterventions.tsv"
    write_table(path, interventions(), INTERVENTION_COLUMNS)
    written.append(path)
    return written


def main() -> None:
    """Write the tables of the study next to this script."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--raw", type=Path, default=RAW_PATH, help="the workbooks")
    parser.add_argument(
        "--out", type=Path, default=DATA_PATH / STUDY, help="the tables"
    )
    args = parser.parse_args()
    for path in convert(args.raw, args.out):
        print(path)


if __name__ == "__main__":
    main()
