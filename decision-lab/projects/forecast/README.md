# Demand forecast intervals

**Data Science** · Split conformal prediction · Backtesting

How wide should the demand range be for a replenishment planner?

## Method and assumptions

Fit a trend and weekday regression on the first 360 days. Calibrate symmetric residual bands on 180 later days and evaluate coverage on the final 180 days after demand volatility increases.

## Results

The 90% prediction interval covers only 75.6% of the later observations. A volatility shift leaves the original calibration too narrow.

| Target coverage (%) | Observed coverage (%) | Mean interval width | Median absolute error |
| --- | --- | --- | --- |
| 50 | 35.0 | 12.12 | 8.998 |
| 60 | 43.333 | 15.22 | 8.998 |
| 70 | 50.0 | 18.223 | 8.998 |
| 75 | 54.444 | 19.899 | 8.998 |
| 80 | 62.778 | 24.168 | 8.998 |
| 85 | 68.889 | 27.655 | 8.998 |
| 90 | 75.556 | 29.832 | 8.998 |
| 95 | 87.778 | 42.004 | 8.998 |
| 98 | 92.222 | 47.607 | 8.998 |
| 99 | 94.444 | 54.369 | 8.998 |

## Decision rule

Monitor the gap between requested and observed coverage. Recalibrate on recent errors before ordering against the upper bound.

## Limitations

The volatility shift breaks exchangeability. The experiment demonstrates why a nominal coverage level can fail under drift. Width and error are in units of demand.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py forecast

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
