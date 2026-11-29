"""Check that the adult rules include the boundaries and retain overlapping flags."""

from pathlib import Path

from cintel.adult_clinic import FLAG_COLUMNS, flag_adult_visits
from cintel.utils_clinic import load_clinic_data


def test_adult_clinic_screening() -> None:
    visits = load_clinic_data(Path("data/adult_clinic_data.csv"))
    flagged = flag_adult_visits(visits)

    assert visits.height == 20
    assert flagged.select("record_id", *FLAG_COLUMNS).rows() == [
        ("A004", True, False, False),
        ("A008", False, True, False),
        ("A012", False, False, True),
        ("A016", True, False, True),
        ("A018", False, True, False),
    ]
