"""What adoption level makes a premium delivery option viable?"""
import numpy as np


def run(levels):
    rng = np.random.default_rng(36)
    fulfillment = rng.triangular(32, 52, 85, 4000)
    lost_base_margin = rng.beta(3, 7, 4000)*28
    frequency = rng.uniform(1, 1.8, 4000)
    for adoption in levels:
        purchases = 20000*(adoption/100)*frequency
        margin = (99 - fulfillment - lost_base_margin)*purchases - 48000
        low, mid = np.percentile(margin, [10, 50])
        assert low <= mid
        yield mid, low, 100*np.mean(margin > 0)
