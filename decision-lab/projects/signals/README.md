# Demand anomaly radar

**Data Analysis** · Robust statistics · Weekly seasonality

How sensitive should an operations alert be to unusual daily orders?

## Method and assumptions

Inject twelve disruptions into a 364-day order stream with weekday effects. Score each day against the previous eight matching weekdays using a median and scaled median absolute deviation.

## Results

At four scaled deviations, the detector catches nine of twelve disruptions and generates 15 false alarms. Raising the threshold to nine eliminates false alarms but misses eight shocks.

| Alert threshold (MAD) | Detected shocks | False alarms | Missed shocks |
| --- | --- | --- | --- |
| 1 | 11.0 | 119.0 | 1.0 |
| 2 | 11.0 | 46.0 | 1.0 |
| 3 | 10.0 | 23.0 | 2.0 |
| 4 | 9.0 | 15.0 | 3.0 |
| 5 | 6.0 | 9.0 | 6.0 |
| 6 | 5.0 | 5.0 | 7.0 |
| 7 | 5.0 | 3.0 | 7.0 |
| 8 | 4.0 | 2.0 | 8.0 |
| 9 | 4.0 | 0.0 | 8.0 |

## Decision rule

Choose a threshold that fits the review queue. Check whether campaign launches explain spikes before escalating to operations.

## Limitations

Only the injected anomalies count as truth. The history contains shocks, so thresholds should be reassessed after a structural demand change.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py signals

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
