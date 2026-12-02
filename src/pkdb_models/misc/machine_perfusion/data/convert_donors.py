"""Convert the workbooks of the donor groups of the NMP study into tables of study format 1.

The second part of the study (Xinpei Chen, the dissertation of 2024, chapter 5.1.4)
perfused livers of four donor groups at the optimized protocol, 3 ml/min per g of
liver with half of the perfusate changed at 3 h: young males after 30 min of warm
ischemia (control), young females (30 min), young males after a short warm ischemia
(sWIT, 20 min) and old males (30 min). The workbooks in `raw/donors/` (copied from the
share of the project, `SimLivA/07_Jena/09_XPC-NMP/Donor Properties/Raw data statisic`,
see `README.md`) are converted into the hidden tables
`FlowRateNMP/.FlowRateNMP_Donor<source>.tsv`:

* `DonorEnzymes`: ALT, AST, LDH (`µmol/l/s`) and glucose (`mmol/l`) of the outflow
  perfusate, 0 to 6 h hourly,
* `DonorBloodGas`: HCO3, K (`mmol/l`) and pH of the outflow, pO2 (`kPa`) of the inflow
  and the outflow, at 0, 1, 3 and 5 h,
* `DonorBile`: the hourly bile per g of liver (`µl/g`, the calibrated values of the
  workbook), 1 to 6 h,
* `DonorHMGB1`: the positive area rate (`%`) of the pericentral and periportal zone at
  2, 4 and 6 h, the mean of the images of an animal,
* `DonorIndividuals`: body weight, liver weight before the perfusion and warm ischemia
  time of every animal, and the bacterial contamination at 6 h.

A table has a row per animal and a row per group and time (the `count`, the `mean` and
the sample `sd` of the animals, computed here). The label of a row is
`<quantity>_donor_<group>`, e.g. `alt_donor_swit`.

The script is deterministic: `uv run --extra machine-perfusion python -m
pkdb_models.misc.machine_perfusion.data.convert_donors` rewrites the tables.
"""

import argparse
import re
import statistics
from collections.abc import Iterable, Sequence
from pathlib import Path

from pkpdsim.data import INDIVIDUAL_COLUMNS, MEASUREMENT_COLUMNS

from pkdb_models.misc.machine_perfusion.data.convert_mp import (
    NA,
    STUDY,
    Quantity,
    Row,
    animal_id,
    number,
    sheet_rows,
    write_table,
)

DATA_PATH = Path(__file__).parent
RAW_PATH = DATA_PATH / "raw" / "donors"

ENZYMES = "Clinical chemistry-NMP Factors_revCBA-rev xpc(done).xlsx"
BLOOD_GAS = "BGA-NMP factor_revCBA2-rev xpc (done).xlsm"
BILE = "impact factor-Bile+O2C+WHPV+PV+Stiffness_revCBA-rev xpc (done).xlsm"
HMGB1 = "HMGB1 quantification_revCBA-rev xpc(done).xlsx"
CONTAMINATION = "contamination-revCBA-rev xpc(done).xlsx"

#: the donor groups: the name in the workbooks, the key of the label
GROUPS: dict[str, str] = {
    "Control": "control",
    "Female": "female",
    "sWIT": "swit",
    "short WIT": "swit",
    "Old": "old",
}

#: the text of a group in a table
GROUP_TEXT: dict[str, str] = {
    "control": "control, young males, WIT about 30 min",
    "female": "young females, WIT about 30 min",
    "swit": "short warm ischemia (sWIT), young males, WIT about 20 min",
    "old": "old males, WIT about 30 min",
}

#: the image of the HMGB1 workbook: zone, time, animal, image (`C-2h-111-1.jpg (blue)`)
IMAGE = re.compile(r"^([CP])-(\d)h-(\d{2,3})-(\d+)\.jpg")

PROTOCOL = "3 ml/min/g, half of the perfusate changed at 3 h"


def group_key(text: object) -> str | None:
    """Get the key of a donor group of a header cell, `None` for another cell."""
    if not isinstance(text, str):
        return None
    return GROUPS.get(text.strip())


def label(quantity: str, group: str) -> str:
    """Get the label of the rows of a quantity of a donor group."""
    return f"{quantity}_donor_{group}"


def measurement_rows(
    quantity: Quantity,
    values: Iterable[tuple[str, str, float, float | None, str | None]],
    time_unit: str,
    comment: str | None = None,
) -> list[Row]:
    """Make the rows of a quantity: a row per animal and a row per group and time."""
    by_group: dict[tuple[str, float], list[tuple[str, float | None, str | None]]] = {}
    for group, animal, time, value, note in values:
        by_group.setdefault((group, time), []).append((animal, value, note))
    rows: list[Row] = []
    for (group, time), animals in sorted(by_group.items()):
        base: Row = {
            "study": STUDY,
            "group": GROUP_TEXT[group],
            "intervention": "MC1",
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
        texts = [t for t in (PROTOCOL, comment) if t]
        for animal, value, note in sorted(animals, key=lambda a: a[0]):
            rows.append(
                {
                    **base,
                    "individual": animal,
                    "count": 1,
                    "value": value,
                    "comments": "; ".join([*texts, note] if note else texts),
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
                "comments": "; ".join(texts),
            }
        )
    return rows


def blocks(rows: Sequence[Sequence[object]]) -> list[tuple[str, int, int]]:
    """Find the blocks of a sheet with animals in columns and times in rows.

    A block starts at a row whose first cell is `Perfusion time` (the animals),
    below a row with the group names; it ends at the first row without a time.

    Returns:
        `(text of the first cell of the group row, index of the group row, index of
        the animal row)` of every block.
    """
    found = []
    for i, row in enumerate(rows):
        if (
            row
            and isinstance(row[0], str)
            and row[0].strip().startswith("Perfusion time")
        ):
            head = rows[i - 1][0] if i > 0 and rows[i - 1] else None
            found.append((str(head or "").strip(), i - 1, i))
    return found


def block_values(
    rows: Sequence[Sequence[object]], group_row: int, id_row: int
) -> list[tuple[str, str, float, float | None, str | None]]:
    """Read the values of a block: `(group, animal, time, value, comment)`."""
    columns: dict[int, tuple[str, str]] = {}
    group: str | None = None
    for column, (name, cell) in enumerate(
        zip(rows[group_row], rows[id_row], strict=False)
    ):
        group = group_key(name) or group
        animal = animal_id(cell)
        if animal and group:
            columns[column] = (group, animal)
    values = []
    for row in rows[id_row + 1 :]:
        if not row or not isinstance(row[0], (int, float)):
            break
        time = float(row[0])
        for column, (group, animal) in columns.items():
            value, note = number(row[column] if column < len(row) else None)
            values.append((group, animal, time, value, note))
    return values


def read_enzymes(raw: Path) -> list[Row]:
    """Read ALT, AST, LDH and glucose of the outflow."""
    quantities = {
        "ALT": Quantity("alt", "ALT", "ALT", "perfusate", "µmol/l/s", "Cobas"),
        "AST": Quantity("ast", "AST", "AST", "perfusate", "µmol/l/s", "Cobas"),
        "LDH": Quantity("ldh", "LDH", "LDH", "perfusate", "µmol/l/s", "Cobas"),
        "Glucose": Quantity("glucose", "glucose", "glucose", "perfusate", "mmol/l"),
    }
    out: list[Row] = []
    for sheet, quantity in quantities.items():
        rows = sheet_rows(raw / ENZYMES, sheet)
        (_, group_row, id_row), *_ = blocks(rows)
        out += measurement_rows(
            quantity, block_values(rows, group_row, id_row), "hr", "outflow"
        )
    return out


def read_blood_gas(raw: Path) -> list[Row]:
    """Read HCO3, K and pH of the outflow and pO2 of the inflow and the outflow.

    The sheet `pO2` repeats the pO2 in mmHg below (labelled `sO2 (mmHg)`), which is
    left out.
    """
    out: list[Row] = []
    for sheet, key, mtype, unit in (
        ("HCO3", "hco3", "HCO3", "mmol/l"),
        ("K+", "k", "potassium", "mmol/l"),
        ("PH", "ph", "pH", "dimensionless"),
    ):
        rows = sheet_rows(raw / BLOOD_GAS, sheet)
        (_, group_row, id_row), *_ = blocks(rows)
        quantity = Quantity(key, mtype, None, "perfusate", unit, "ABL90")
        out += measurement_rows(
            quantity, block_values(rows, group_row, id_row), "hr", "outflow"
        )
    rows = sheet_rows(raw / BLOOD_GAS, "pO2")
    for head, group_row, id_row in blocks(rows)[:2]:
        site = "inflow" if "inflow" in head else "outflow"
        quantity = Quantity(f"po2_{site}", "pO2", "oxygen", "perfusate", "kPa", "ABL90")
        out += measurement_rows(
            quantity, block_values(rows, group_row, id_row), "hr", site
        )
    return out


def read_bile(raw: Path) -> list[Row]:
    """Read the hourly bile per g of liver (the calibrated values of the workbook).

    The sheet `Bile` has a row per animal: the group (in the first row of a group),
    the animal, body weight, liver weight before the perfusion, warm ischemia time,
    the total and the hourly bile (µl) and the hourly bile per g (µl/g).
    """
    rows = sheet_rows(raw / BILE, "Bile")
    quantity = Quantity("bile_per_g", "bile volume per g", None, "bile", "µl/g")
    values = []
    group: str | None = None
    for row in rows[2:]:
        if len(row) < 18:
            continue
        group = group_key(row[0]) or group
        animal = animal_id(row[1])
        if not animal or not group:
            continue
        for hour in range(1, 7):
            value, note = number(row[11 + hour])
            values.append((group, animal, float(hour), value, note))
    return measurement_rows(
        quantity, values, "hr", "bile of the hour before the time, per g of liver"
    )


def read_hmgb1(raw: Path) -> list[Row]:
    """Read the positive area rate of the HMGB1 stain, the mean of an animal's images.

    A sheet per group has a block for the pericentral and one for the periportal zone,
    with the image name and its positive rate for 2, 4 and 6 h side by side.
    """
    sheets = {
        "Control group": "control",
        "Female group": "female",
        "sWIT group": "swit",
        "Old group": "old",
    }
    images: dict[tuple[str, str, str, float], list[float]] = {}
    for sheet, group in sheets.items():
        for row in sheet_rows(raw / HMGB1, sheet):
            for i, cell in enumerate(row):
                match = IMAGE.match(cell.strip()) if isinstance(cell, str) else None
                if not match or i + 1 >= len(row):
                    continue
                value, _ = number(row[i + 1])
                if value is None:
                    continue
                zone = "pericentral" if match[1] == "C" else "periportal"
                animal = f"XPC-{int(match[3]):03d}"
                images.setdefault((zone, group, animal, float(match[2])), []).append(
                    value
                )
    out: list[Row] = []
    for zone in ("pericentral", "periportal"):
        quantity = Quantity(
            f"hmgb1_{zone}", "HMGB1 positive area", "HMGB1", f"liver {zone}", "%"
        )
        values = [
            (group, animal, time, statistics.fmean(v), f"mean of {len(v)} images")
            for (z, group, animal, time), v in sorted(images.items())
            if z == zone
        ]
        out += measurement_rows(quantity, values, "hr")
    return out


def read_individuals(raw: Path) -> list[Row]:
    """Read body weight, liver weight and warm ischemia time, and the contamination."""
    rows = sheet_rows(raw / BILE, "Bile")
    contaminated: dict[str, str] = {}
    for row in sheet_rows(raw / CONTAMINATION, "Tabelle1"):
        animal = animal_id(row[1]) if len(row) > 4 else None
        if animal and isinstance(row[4], str):
            contaminated[animal] = row[4].strip()
    out: list[Row] = []
    group: str | None = None
    for row in rows[2:]:
        if len(row) < 5:
            continue
        group = group_key(row[0]) or group
        animal = animal_id(row[1])
        if not animal or not group:
            continue
        for mtype, cell, unit in (
            ("body weight", row[2], "g"),
            ("liver weight", row[3], "g"),
            ("warm ischemia time", row[4], "min"),
        ):
            value, _ = number(cell)
            out.append(
                {
                    "study": STUDY,
                    "group": GROUP_TEXT[group],
                    "name": animal,
                    "measurement_type": mtype,
                    "value": value,
                    "unit": unit,
                    "comments": (
                        "liver weight before the perfusion"
                        if mtype == "liver weight"
                        else None
                    ),
                }
            )
        flag = contaminated.get(animal)
        out.append(
            {
                "study": STUDY,
                "group": GROUP_TEXT[group],
                "name": animal,
                "measurement_type": "contamination at 6 h",
                "choice": {"Y": "yes", "N": "no"}.get(flag or "", NA),
                "comments": "bacterial contamination of the 6 h biopsy (Y/N/NM)",
            }
        )
    return out


def convert(raw: Path, out: Path) -> list[Path]:
    """Write the donor tables from the workbooks in `raw` into `out`."""
    out.mkdir(parents=True, exist_ok=True)
    written = []
    for source, reader in (
        ("DonorEnzymes", read_enzymes),
        ("DonorBloodGas", read_blood_gas),
        ("DonorBile", read_bile),
        ("DonorHMGB1", read_hmgb1),
    ):
        path = out / f".{STUDY}_{source}.tsv"
        write_table(path, reader(raw), MEASUREMENT_COLUMNS)
        written.append(path)
    path = out / f".{STUDY}_DonorIndividuals.tsv"
    write_table(path, read_individuals(raw), INDIVIDUAL_COLUMNS)
    written.append(path)
    return written


def main() -> None:
    """Write the donor tables next to the tables of the flow study."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--raw", type=Path, default=RAW_PATH, help="the workbooks")
    parser.add_argument("--out", type=Path, default=DATA_PATH / STUDY, help="tables")
    args = parser.parse_args()
    for path in convert(args.raw, args.out):
        print(path)


if __name__ == "__main__":
    main()
