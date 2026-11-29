# Adult clinic record screening

James Webb · November 2026

## Overview

This project asks which visits in an export intended for an adult clinic
need a second look. It adapts the course example's static threshold
filter to check whether an age meets the cohort definition and whether
a height falls within a designated screening range.

## Data

I started with the age and height columns in the course's clinic CSV.
For the custom run I used 20 synthetic visits with a unique
`record_id` in addition to `age_years` and `height_inches`. The simulation
contains seeded examples on both sides of the height range, two
underage records, and three values exactly at a rule boundary.

[Adult clinic data card](data-card.md) ·
[Download the input CSV](https://github.com/jrwebb7/cintel-02-static-anomalies-custom/blob/main/data/adult_clinic_data.csv)

## Methods

The pipeline loads the CSV with Polars and checks for the required
columns, unique visit IDs, and finite numeric measurements. It adds a
Boolean column for each rule, then writes a visit to the output if any
rule is true.

| Field | Review rule | Reason for the rule |
| --- | --- | --- |
| Age | Below 18 years | This practice dataset expects adult visits |
| Height | Below 54 inches or above 84 inches | A broad demonstration range for identifying entries to verify |

Values at 18 years, 54 inches, and 84 inches are inside the accepted
range for their respective field. The height limits are for this
data-quality exercise. A flag is a prompt to check the source entry.

## Results

The filter identified **5 of 20 visits (25%)**. Three visits triggered a
height rule alone, one triggered only the age rule, and one triggered
both.

![Bar chart showing three height-only flags, one age-only flag, and one combined flag](images/adult-clinic-review.png)

| Visit | Age (years) | Height (inches) | Reason for review |
| --- | ---: | ---: | --- |
| A004 | 17 | 65 | Age below 18 |
| A008 | 52 | 49 | Height below 54 |
| A012 | 42 | 88 | Height above 84 |
| A016 | 16 | 90 | Age below 18 and height above 84 |
| A018 | 77 | 51 | Height below 54 |

[View the flagged visits CSV](https://github.com/jrwebb7/cintel-02-static-anomalies-custom/blob/main/artifacts/adult_clinic_flags.csv)

## Interpretation

Height contributed to four of the five visits on the review list. The
rule totals show two age hits, two low-height hits, and two high-height
hits. Visit A016 appears once in the export with both reasons recorded,
so six rule hits represent five visits to review.

## Verification

The automated test checks the five expected IDs and all their reasons.
It also exercises the seeded boundary records. Visit A006 is exactly
84 inches, and A020 is exactly 18 years old and 54 inches tall. Both
IDs are absent from the flagged CSV as expected. Re-run
`uv run python -m cintel.adult_clinic` from the repository root to
regenerate the CSV from the data.

## Height cutoff experiment

I raised the inclusive height cutoff from 72 to 73 inches to see how one
record at the old boundary would affect the result. Both runs used the
same 22 rows and the age cutoff of 16 years.

I predicted the number of flagged records would drop from three to two,
because the 72-inch record would fall below the new cutoff.

The output matched the prediction. The record with age 10 and height 72
inches dropped out. The remaining flags were a height of 95 inches and
an age of 120 years. The comparison shows how a one-inch increase can
change which records are reviewed near the cutoff.

[Baseline output](https://github.com/jrwebb7/cintel-02-static-anomalies-custom/blob/main/artifacts/anomalies_baseline.csv) ·
[Experiment output](https://github.com/jrwebb7/cintel-02-static-anomalies-custom/blob/main/artifacts/anomalies.csv)

## Limitations and next steps

This synthetic sample is small and deliberately contains out-of-range
examples. Its flag rate describes the practice data. With an
appropriately authorized operational dataset, I would check the units
against the data dictionary, confirm which flagged entries warrant a
correction, and compare two candidate ranges based on the review burden.

## Project links

- [Custom GitHub repository](https://github.com/jrwebb7/cintel-02-static-anomalies-custom)
- [Adult screening code](https://github.com/jrwebb7/cintel-02-static-anomalies-custom/blob/main/src/cintel/adult_clinic.py)
- [Generated artifacts](https://github.com/jrwebb7/cintel-02-static-anomalies-custom/tree/main/artifacts)
- [API reference](api.md)
- [Course project instructions](project-instructions.md)
- [Original example by Denise Case](https://github.com/denisecase/cintel-02-static-anomalies)
- [Professional Python Workflow Guide](https://denisecase.github.io/pro-analytics-02/)
