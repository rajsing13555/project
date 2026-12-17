"""Does a faster checkout lift conversion enough to justify a wider rollout?"""
import numpy as np


def interval(a, b):
    lift = b.mean() - a.mean()
    se = np.sqrt(a.var(ddof=1)/len(a) + b.var(ddof=1)/len(b))
    return 100*np.array([lift, lift - 1.96*se, lift + 1.96*se])


def run(levels):
    rng = np.random.default_rng(871)
    control = rng.random(20000) < .12
    treatment = rng.random(20000) < .133
    for n in levels:
        value = interval(control[:n], treatment[:n])
        assert value[1] <= value[0] <= value[2]
        yield value
