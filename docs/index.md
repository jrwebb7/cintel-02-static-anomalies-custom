# Static Anomaly Detection

Continuous Intelligence | Project 02 | Baseline and Threshold Experiment

## Overview

This project investigates how simple domain thresholds
can identify unusual observations in static tabular data.

The example analyzes pediatric clinic records to identify
ages and heights outside defined upper limits.

## Data

The dataset contains 22 patient observations with:

- `age_years` - patient age in years.
- `height_inches` - patient height in inches.

[View Example Dataset](https://github.com/jrwebb7/cintel-02-static-anomalies-custom/blob/main/data/clinic_data.csv)

## Methods

The pipeline uses Python and Polars to read the data
and identify observations meeting either condition:

- Age greater than or equal to 16 years.
- Height greater than or equal to 72 inches.

These are example screening rules, not clinical standards.

Records meeting either condition are saved as anomalies.

## Results

The baseline run identified **3 anomalous records**.

| Age (years) | Height (inches) | Reason           |
| ----------- | --------------- | ---------------- |
| 12          | 95              | Height threshold |
| 10          | 72              | Height threshold |
| 120         | 66              | Age threshold    |

[View Anomaly Results](https://github.com/jrwebb7/cintel-02-static-anomalies-custom/blob/main/artifacts/anomalies_baseline.csv)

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

## Interpretation

The results demonstrate that threshold-based detection
can identify observations requiring further investigation.

The records do not necessarily indicate incorrect data.
They identify values that warrant review.

For example, the recorded age of 120 years suggests
a possible data-entry or population-classification issue.

## Limitations

The current rules detect only values exceeding upper limits.

Unusually small measurements, such as a height of 5 inches
for an eight-year-old, are not detected.

A stronger approach would consider lower limits,
age-dependent expectations, and domain knowledge.

## Conclusion

Static anomaly detection provides a simple,
interpretable approach for screening observations.

The same principles can be applied repeatedly as
new observations arrive in a monitoring system.

## Documentation Index

- **Home** - this landing page
- [**Project Instructions**](project-instructions.md)
- [**Glossary**](glossary.md)
- [**API**](api.md)
- [**Reactive App**](./app/index.html)

## Project Links

- [GitHub Repository](https://github.com/jrwebb7/cintel-02-static-anomalies-custom)
- [Example Pipeline](https://github.com/jrwebb7/cintel-02-static-anomalies-custom/blob/main/src/cintel/anomaly_detector.py)
- [Results and Artifacts](https://github.com/jrwebb7/cintel-02-static-anomalies-custom/tree/main/artifacts)

## Project Resources

- [Project Instructions](project-instructions.md)
- [Professional Python Guide](https://denisecase.github.io/pro-analytics-02/)
- [Professional Python Project Explainer](https://pup-pack.github.io/professional-python-project-explainer/).
- [Suggested Datasets](https://denisecase.github.io/pro-analytics-02/reference/datasets/cintel/)
