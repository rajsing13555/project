# Returns and hidden losses

**Data Analysis** · SQLite · Contribution analysis

Which sales channel loses its margin first as returns rise?

## Method and assumptions

Build a 25,000-order SQLite ledger. Reverse revenue and product cost on returns while retaining shipping and reverse logistics. Divide each channel’s contribution by its original booked sales.

## Results

Marketplace contribution turns negative at a 14-point return shock. Direct sales still retain a 15.7% margin in that scenario.

| Extra return risk (pp) | Direct margin (%) | Marketplace margin (%) | Partner margin (%) |
| --- | --- | --- | --- |
| 0 | 21.735 | 3.702 | 13.194 |
| 2 | 20.781 | 3.102 | 12.436 |
| 4 | 19.912 | 2.464 | 11.641 |
| 6 | 18.994 | 1.878 | 10.94 |
| 8 | 18.199 | 1.236 | 10.138 |
| 10 | 17.265 | 0.699 | 9.492 |
| 12 | 16.453 | 0.042 | 8.727 |
| 14 | 15.715 | -0.515 | 8.009 |
| 16 | 14.834 | -1.092 | 7.25 |
| 18 | 13.801 | -1.67 | 6.49 |
| 20 | 12.841 | -2.335 | 5.805 |

## Decision rule

Audit channel fees and returns before shifting ad spend. Use incremental margin per acquisition to compare expansion options.

## Limitations

Inventory is fully recoverable and all fees are reversed on returns. Fixed overhead, taxes and acquisition costs are excluded.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py margin

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
