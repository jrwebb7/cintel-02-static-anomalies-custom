# Adult clinic record screening

[![Python 3.14](https://img.shields.io/badge/python-3.14%2B-blue?logo=python)](pyproject.toml)
[![CI](https://github.com/jrwebb7/cintel-02-static-anomalies-custom/actions/workflows/ci-python-zensical.yml/badge.svg)](https://github.com/jrwebb7/cintel-02-static-anomalies-custom/actions/workflows/ci-python-zensical.yml)
[![Documentation](https://img.shields.io/badge/docs-site-blue?logo=github)](https://jrwebb7.github.io/cintel-02-static-anomalies-custom/)

James Webb · November 2026

## Overview

Which records in a clinic export intended for adults need a closer look?
This project uses fixed age and height checks to screen 20 simulated
visits and export the flagged records with the reason for each flag.

## Run the project

Install Git and uv using the [Professional Python Workflow Guide](https://denisecase.github.io/pro-analytics-02/).
From the repository root, run these commands in order.

```shell
uv python install
uv sync --locked
uv run python -m cintel.adult_clinic
uv run pytest
```

The adult pipeline reads `data/adult_clinic_data.csv` and writes
`artifacts/adult_clinic_flags.csv`. It prints the number of flagged visits
and the individual rule counts. A run on the supplied data flags five visits.

Run the pediatric comparison with `uv run python -m cintel.anomaly_detector`.
That command uses the D2 height cutoff of 73 inches. The [baseline CSV](artifacts/anomalies_baseline.csv)
preserves the earlier result at 72 inches. To explore the pediatric
thresholds interactively, run `uv run marimo run src/cintel/app.py`.

Build the site locally with `uv run python -m zensical build`.

## Results

Five of 20 visits were flagged. Four had a height outside the screening
range, including one visit that also fell below the minimum age.

![Bar chart showing three height-only flags, one age-only flag, and one combined flag](docs/images/adult-clinic-review.png)

## Links

- [Hosted project report](https://jrwebb7.github.io/cintel-02-static-anomalies-custom/)
- [Adult clinic data card](docs/data-card.md)
- [Screening results CSV](artifacts/adult_clinic_flags.csv)
- [Original example by Denise Case](https://github.com/denisecase/cintel-02-static-anomalies)
- [Professional Python Workflow Guide](https://denisecase.github.io/pro-analytics-02/)
- [License](LICENSE)
