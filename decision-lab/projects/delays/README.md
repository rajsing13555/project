# Late delivery triage

**Machine Learning** · Gradient boosting · Temporal holdout

Which parcels deserve intervention before they miss a delivery promise?

## Method and assumptions

Fit a classifier to 18,000 shipments using only order-time distance, load, rain forecast and dispatch hour. Rank a later 6,000 shipments after a congestion shift. Compare with longest-distance-first screening.

## Results

Reviewing the top 20% by model score captures 51.3% of delays. Reviewing the longest routes captures 32.2% at the same workload.

| Review budget (%) | Model recall (%) | Distance recall (%) | Model precision (%) |
| --- | --- | --- | --- |
| 5 | 20.245 | 9.1 | 66.0 |
| 10 | 32.618 | 16.973 | 53.167 |
| 15 | 43.558 | 24.233 | 47.333 |
| 20 | 51.329 | 32.209 | 41.833 |
| 25 | 59.407 | 39.162 | 38.733 |
| 30 | 66.258 | 45.092 | 36.0 |
| 35 | 70.859 | 51.022 | 33.0 |
| 40 | 75.46 | 57.055 | 30.75 |
| 45 | 79.243 | 62.577 | 28.704 |
| 50 | 83.333 | 68.2 | 27.167 |

## Decision rule

At the dispatch team’s daily capacity, compare recall with precision. Validate interventions separately because identifying risk does not establish that a late delivery can be prevented.

## Limitations

The risk function is simulated. Weather input represents a forecast available at booking. Carrier changes and real operational delays are absent.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py delays

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
