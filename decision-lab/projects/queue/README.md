# Service desk capacity

**Business Analysis** · Discrete-event simulation · SLA

How many agents will keep the support queue inside a ten-minute promise?

## Method and assumptions

Replay the same 80 synthetic eight-hour shifts under each staffing plan. Route each arrival to the earliest available agent. Count a success when waiting time is at most ten minutes.

## Results

Seven agents meet the ten-minute target for 99.1% of arrivals. Six agents reach 88.0%, saving ₹1,250 in daily wages but missing the service goal.

| Agents on shift (agents) | SLA met (%) | 90th percentile wait (min) | Daily cost (₹) |
| --- | --- | --- | --- |
| 3 | 4.179 | 330.588 | 3750.0 |
| 4 | 9.9 | 147.913 | 5000.0 |
| 5 | 38.362 | 49.44 | 6250.0 |
| 6 | 88.003 | 10.994 | 7500.0 |
| 7 | 99.115 | 3.777 | 8750.0 |
| 8 | 99.95 | 1.434 | 10000.0 |
| 9 | 100.0 | 0.0 | 11250.0 |
| 10 | 100.0 | 0.0 | 12500.0 |
| 11 | 100.0 | 0.0 | 13750.0 |
| 12 | 100.0 | 0.0 | 15000.0 |

## Decision rule

Replace a fixed roster with a pilot at the smallest headcount meeting 95% service. Operations owns the roster and should monitor overtime as a second acceptance criterion.

## Limitations

Arrivals are Poisson and service is lognormal. Shifts begin empty. The fixed wage estimate excludes overtime, breaks and abandoned calls.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py queue

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
