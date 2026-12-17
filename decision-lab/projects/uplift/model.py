"""Can a retailer spend less by targeting incremental buyers instead of likely buyers?"""
import numpy as np
from scipy.special import expit
from sklearn.ensemble import HistGradientBoostingClassifier


def run(levels):
    rng = np.random.default_rng(23)
    x = rng.normal(size=(60000, 4))
    offer = rng.integers(2, size=len(x))
    effect = 2 * np.exp(-x[:, 0]**2) * (x[:, 1] > 0) - .1
    probability = expit(-1 + 1.6*x[:, 0] + .4*x[:, 2] + offer*effect)
    bought = rng.random(len(x)) < probability
    train = np.arange(len(x)) < 40000
    predictions = []
    for arm in (0, 1):
        mask = train & (offer == arm)
        model = HistGradientBoostingClassifier(max_iter=55, max_leaf_nodes=10, random_state=2)
        model.fit(x[mask], bought[mask])
        predictions.append(model.predict_proba(x[~train])[:, 1])
    control, treated = predictions
    scores = [240*treated - 300*control, treated, rng.random(len(control))]
    orders = [np.argsort(-score) for score in scores]
    # Both arms were assigned with probability 0.5.
    delta = bought[~train] * np.where(offer[~train], 480, -600)
    assert len(delta) == 20000
    for percent in levels:
        n = len(delta) * percent // 100
        yield tuple(delta[order[:n]].sum() for order in orders)
