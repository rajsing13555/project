# Dispatch under disruption

**Logistics & Supply Chain** · Linear programming · Network flows

How should three warehouses reroute orders when the cheapest hub loses capacity?

## Method and assumptions

A dispatcher serves five markets from three hubs. Compare a minimum-cost flow plan with a cheapest-lane-first allocator. Both pay ₹150 for each missing unit and face the same capacity loss.

## Results

At 40% capacity loss, optimization saves ₹616 over cheapest-lane-first routing and fills all 985 units. At 70% loss, even the optimal plan leaves 19 units unfilled.

| Lost hub capacity (%) | Optimized cost (₹) | Greedy cost (₹) | Unfilled units | Plan |
| --- | --- | --- | --- | --- |
| 0 | 13885.0 | 13885.0 | 0.0 | Units sent by hubs A, B and C: 450, 115, 420 |
| 10 | 14053.0 | 14053.0 | 0.0 | Units sent by hubs A, B and C: 450, 157, 378 |
| 20 | 14261.0 | 14289.0 | 0.0 | Units sent by hubs A, B and C: 450, 199, 336 |
| 30 | 14849.0 | 15171.0 | 0.0 | Units sent by hubs A, B and C: 450, 241, 294 |
| 40 | 15437.0 | 16053.0 | 0.0 | Units sent by hubs A, B and C: 450, 283, 252 |
| 50 | 16025.0 | 16935.0 | 0.0 | Units sent by hubs A, B and C: 450, 325, 210 |
| 60 | 16613.0 | 17768.0 | 0.0 | Units sent by hubs A, B and C: 450, 367, 168 |
| 70 | 19659.0 | 20541.0 | 19.0 | Units sent by hubs A, B and C: 450, 390, 126 |
| 80 | 25371.0 | 25959.0 | 61.0 | Units sent by hubs A, B and C: 450, 390, 84 |
| 90 | 31083.0 | 31377.0 | 103.0 | Units sent by hubs A, B and C: 450, 390, 42 |

## Decision rule

Reserve backup capacity where the optimized cost curve steepens. Compare the penalty with contractual service credits before authorizing overflow.

## Limitations

Freight rates are per unit. The model ignores fixed truck costs and travel time. Fractional flows would need rounding for pallet-sized orders.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py dispatch

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
