# Adult clinic data card

## Source and purpose

The 20 rows in `data/adult_clinic_data.csv` are simulated clinic visits.
The schema starts with the age and height fields in the course's example
clinic CSV and adds a synthetic visit ID. Each row was constructed to
exercise one or more cases for the screening rules. The dataset is for
practicing data-quality checks.

[Adult clinic CSV](https://github.com/jrwebb7/cintel-02-static-anomalies-custom/blob/main/data/adult_clinic_data.csv) ·
[Original example CSV](https://github.com/denisecase/cintel-02-static-anomalies/blob/main/data/clinic_data.csv)

## Fields

| Column | Meaning | Unit |
| --- | --- | --- |
| `record_id` | Synthetic identifier for one visit | ID |
| `age_years` | Age at the simulated visit | Years |
| `height_inches` | Height entered for the visit | Inches |

## Cases included

The sample includes ages of 16 and 17 to test the adult cohort check,
short and tall heights to test both directions, one visit that triggers
both age and height checks, and measurements at the accepted endpoints.
The deliberately seeded rows support verification of the rule logic.

## Scope

Use this dataset as an instructional example. The threshold values
and resulting flag rate are specific to this exercise.
