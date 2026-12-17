# A roadmap with hard limits

**Product Management** · Portfolio optimization · RICE

Which features fit a release when engineering time and design capacity are scarce?

## Method and assumptions

Score features by reach × impact × confidence. Enumerate valid bundles under an engineering budget, twelve design days and prerequisite rules. Compare with a greedy RICE ranking using engineering effort.

## Results

With 14 engineering weeks, selecting features together yields 475 more impact points than greedy ranking. After 20 weeks, the design limit blocks further gains.

| Engineering weeks (weeks) | Optimized impact | Greedy impact | Design days | Plan |
| --- | --- | --- | --- | --- |
| 4 | 720.0 | 720.0 | 3.0 | Selected: Address hints |
| 6 | 1532.5 | 1147.5 | 4.0 | Selected: Event log, Smart retry |
| 8 | 1748.5 | 1363.5 | 6.0 | Selected: Event log, Smart retry, Gift notes |
| 10 | 2297.5 | 1912.5 | 6.0 | Selected: Event log, Smart retry, Order alerts |
| 12 | 2513.5 | 2128.5 | 8.0 | Selected: Event log, Smart retry, Order alerts, Gift notes |
| 14 | 3017.5 | 2542.5 | 9.0 | Selected: Event log, Smart retry, Address hints, Order alerts |
| 16 | 3452.5 | 3112.5 | 11.0 | Selected: Event log, Smart retry, Address hints, Fast refunds |
| 18 | 3647.5 | 3328.5 | 12.0 | Selected: Event log, Smart retry, Address hints, Order alerts, Saved carts |
| 20 | 3713.5 | 3328.5 | 12.0 | Selected: Event log, Smart retry, Order alerts, Fast refunds, Gift notes |
| 22 | 3713.5 | 3328.5 | 12.0 | Selected: Event log, Smart retry, Order alerts, Fast refunds, Gift notes |
| 24 | 3713.5 | 3328.5 | 12.0 | Selected: Event log, Smart retry, Order alerts, Fast refunds, Gift notes |

## Decision rule

Start with an achievable bundle. Instrument completion and failed attempts before launch. Retire a low-confidence idea if usability tests contradict its expected impact.

## Limitations

The scores are planning assumptions. Adding reach across features double-counts some customers. Design days and impact points use different units.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py roadmap

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)

[Product brief and acceptance criteria](brief.md)
