"""Which parcels deserve intervention before they miss a delivery promise?"""
import numpy as np
from scipy.special import expit
from sklearn.ensemble import HistGradientBoostingClassifier


def run(levels):
    rng = np.random.default_rng(72)
    distance, load, rain, hour = rng.random((4, 24000))
    x = np.column_stack([distance, load, rain, hour])
    risk = -5 + 2*distance + 3*load**2 + 1.8*rain*(hour > .5) + .5*(np.arange(len(x)) >= 18000)
    labels = rng.random(len(x)) < expit(risk)
    model = HistGradientBoostingClassifier(max_iter=80, random_state=41)
    model.fit(x[:18000], labels[:18000])
    test = labels[18000:]
    ranked = np.argsort(-model.predict_proba(x[18000:])[:, 1])
    baseline = np.argsort(-distance[18000:])
    for pct in levels:
        n = len(test)*pct//100
        tp = test[ranked[:n]].sum()
        assert 0 <= tp <= n
        yield 100*tp/test.sum(), 100*test[baseline[:n]].sum()/test.sum(), 100*tp/n
