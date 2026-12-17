# Decision Lab · Raj Singh

Sixteen reproducible case studies about running an online store. Each one changes a decision input, measures the trade-off and explains what to test before acting. The projects use Python, SQL, SciPy, NumPy and scikit-learn. The interactive viewer works offline.

## Five studies to start with

| Study | Finding in the experiment | Method |
|---|---|---|
| [Dispatch under disruption](projects/dispatch/) | At 40% capacity loss, the cheaper plan fills all 985 units and saves ₹616. | Linear programming vs. greedy allocation |
| [Who benefits from a coupon?](projects/uplift/) | With the same targeting budget, the uplift policy outperforms purchase propensity on held-out customers. | T-learner and inverse probability weighting |
| [Support answers with evidence](projects/policy/) | At 60% similarity, 15 answers are correct and nine are escalated across 24 queries. | Character n-grams and abstention |
| [Checkout release gate](projects/checkout/) | Estimated lift is 1.28 percentage points. A refund guardrail still needs evaluation. | Fixed-horizon A/B test |
| [A roadmap with hard limits](projects/roadmap/) | The selected bundle uses 13 engineering weeks and nine design days. | Constrained selection and [product brief](projects/roadmap/brief.md) |

## Explore by role

| Field | Study A | Study B |
|---|---|---|
| Data analysis | [Channel margins under return shocks](projects/margin/) | [Seasonal anomaly detection](projects/signals/) |
| Business analysis | [Service desk staffing](projects/queue/) | [Invoice controls and exception costs](projects/invoices/) |
| Data science | [Coupon uplift](projects/uplift/) | [Forecast intervals under drift](projects/forecast/) |
| Machine learning | [Late delivery triage](projects/delays/) | [Digit recognition under noise](projects/vision/) |
| Artificial intelligence | [Policy retrieval with abstention](projects/policy/) | [Adaptive recommendations](projects/bandit/) |
| Product management | [Constrained roadmap](projects/roadmap/) | [Same-day delivery pilot](projects/launch/) |
| Logistics and supply chain | [Dispatch planning](projects/dispatch/) | [Safety stock simulation](projects/inventory/) |
| Product analytics | [Checkout experiment](projects/checkout/) | [Cohort maturity and retention](projects/cohorts/) |

## Interactive demo

Download the repository and open `decision-lab/index.html` in a browser. Move the hub slider to 70% and inspect the unfilled orders. Filter by field, open a study and select any metric to switch the chart. Download CSV exports directly from the viewer. No server, keys or paid services are required.

## Reproduce the analyses

From this folder, use Python 3.12 in a fresh virtual environment.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python lab.py
python tests.py -v
```

In Windows PowerShell use `.venv\Scripts\Activate.ps1` for the activation step. To run one study use `python lab.py dispatch`. A single study rebuilds its README and CSV. Run the full suite to refresh the viewer's data.js. The tests compare the regenerated models to that snapshot and check capacity conservation, threshold behavior, budget limits, interval symmetry and other domain constraints.

Each folder contains a model, a case.json scenario definition, results.csv and a decision memo. The model returns one row per scenario and three metrics in the order declared in case.json. The viewer reads precomputed results. Change assumptions in the Python model and rerun the suite to explore another setting. Narrative findings and decision rules are editorial and should be reviewed after any input change.

## Evidence and boundaries

These are portfolio experiments. Fourteen use synthetic or explicitly assumed inputs, one uses a hand-written policy benchmark and one uses the digit dataset bundled with scikit-learn. No customer data or employer results are represented. Fixed random seeds support reproducibility. Reported amounts are simulated Indian rupees. A percentage point is the absolute difference between two percentages.

The dispatch model uses a shortage penalty. The forecast deliberately changes volatility. The launch analysis models a downside case. These details matter when interpreting the results. Each study documents a limitation and a next decision.
