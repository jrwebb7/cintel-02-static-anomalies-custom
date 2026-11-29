"""Screen a synthetic adult clinic export for records that need review.

Author: James Webb
Date: 2026-11
"""

from pathlib import Path
from typing import Final

import polars as pl

from cintel.utils_clinic import load_clinic_data

MIN_AGE_YEARS: Final[int] = 18
MIN_HEIGHT_INCHES: Final[int] = 54
MAX_HEIGHT_INCHES: Final[int] = 84
VISIT_COLUMNS: Final[tuple[str, ...]] = ("record_id", "age_years", "height_inches")
FLAG_COLUMNS: Final[tuple[str, ...]] = (
    "age_below_minimum",
    "height_below_minimum",
    "height_above_maximum",
)


def flag_adult_visits(visits: pl.DataFrame) -> pl.DataFrame:
    """Validate visit measurements and return one row per visit needing review."""
    missing = sorted(set(VISIT_COLUMNS) - set(visits.columns))
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")
    if visits.is_empty():
        raise ValueError("The clinic export must contain at least one visit.")

    record_ids = visits["record_id"].cast(pl.String).str.strip_chars()
    if (
        record_ids.null_count()
        or (record_ids == "").any()
        or record_ids.n_unique() != visits.height
    ):
        raise ValueError("Each visit must have a unique, nonblank record_id.")

    for column in ("age_years", "height_inches"):
        values = visits[column]
        if (
            not values.dtype.is_numeric()
            or values.null_count()
            or not values.cast(pl.Float64).is_finite().all()
        ):
            raise ValueError(f"{column} must have a finite number on every row.")

    height = pl.col("height_inches")
    return (
        visits.select(*VISIT_COLUMNS)
        .with_columns(
            (pl.col("age_years") < MIN_AGE_YEARS).alias(FLAG_COLUMNS[0]),
            (height < MIN_HEIGHT_INCHES).alias(FLAG_COLUMNS[1]),
            (height > MAX_HEIGHT_INCHES).alias(FLAG_COLUMNS[2]),
        )
        .filter(pl.any_horizontal(*FLAG_COLUMNS))
    )


def main() -> None:
    """Screen the adult dataset and save the flagged rows for review."""
    visits = load_clinic_data(Path("data/adult_clinic_data.csv"))
    flagged = flag_adult_visits(visits)

    output = Path("artifacts/adult_clinic_flags.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    flagged.write_csv(output)

    print(f"Flagged {flagged.height} of {visits.height} visits.")
    for column in FLAG_COLUMNS:
        print(f"{column}: {flagged[column].sum()}")
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
