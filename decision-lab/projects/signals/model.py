"""How sensitive should an operations alert be to unusual daily orders?"""
import numpy as np


def run(levels):
    rng = np.random.default_rng(24)
    days = np.arange(364)
    orders = rng.poisson(300 + 80*(days % 7 >= 5))
    shock = np.zeros(len(days), dtype=bool)
    shock[rng.choice(days[56:], 12, replace=False)] = True
    orders[shock] -= rng.integers(45, 150, 12)
    scores = []
    for t in days[56:]:
        history = orders[t-56:t:7]
        center = np.median(history)
        mad = np.median(abs(history - center))
        scores.append(abs(orders[t]-center)/max(1, 1.4826*mad))
    for threshold in levels:
        flag = np.array(scores) >= threshold
        truth = shock[56:]
        hits = (flag & truth).sum()
        assert hits <= 12
        yield hits, (flag & ~truth).sum(), 12-hits
