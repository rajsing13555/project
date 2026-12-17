# Checkout release gate

**Product Analytics** · A/B testing · Confidence intervals

Does a faster checkout lift conversion enough to justify a wider rollout?

## Method and assumptions

Simulate independent control and treatment users with 12% and 13.3% conversion probabilities. Compare absolute lift and a two-sided normal interval at increasing sample sizes. Only the final 20,000 per arm is a planned decision point.

## Results

After 20,000 users per arm, conversion rose by 1.28 percentage points. The 95% interval runs from 0.63 to 1.93 points, clearing the 0.3-point hurdle.

| Users per arm (users) | Lift (pp) | Lower 95% (pp) | Upper 95% (pp) |
| --- | --- | --- | --- |
| 500 | 4.0 | -0.349 | 8.349 |
| 1000 | 4.1 | 1.132 | 7.068 |
| 2000 | 3.0 | 0.907 | 5.093 |
| 3000 | 2.0 | 0.299 | 3.701 |
| 5000 | 1.88 | 0.569 | 3.191 |
| 8000 | 1.688 | 0.654 | 2.721 |
| 12000 | 1.45 | 0.606 | 2.294 |
| 16000 | 1.425 | 0.7 | 2.15 |
| 20000 | 1.28 | 0.632 | 1.928 |

## Decision rule

Ship only if the final lower bound clears 0.3 percentage points and a separate refund guardrail passes. Earlier points illustrate volatility and cannot authorize early stopping.

## Limitations

The sample has independent users and fixed allocation. No refund events were simulated, so the launch remains conditional. Repeated significance checks would inflate false positives.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py checkout

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
