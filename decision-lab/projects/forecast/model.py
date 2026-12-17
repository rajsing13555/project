"""How wide should the demand range be for a replenishment planner?"""
import numpy as np
from sklearn.linear_model import LinearRegression


def run(levels):
    rng = np.random.default_rng(445)
    day = np.arange(720)
    features = np.column_stack([day, np.eye(7)[day % 7]])
    target = 140 + .1*day + 35*(day % 7 >= 5) + rng.normal(size=720)*np.where(day < 540, 9, 14)
    reg = LinearRegression().fit(features[:360], target[:360])
    errors = abs(reg.predict(features[360:]) - target[360:])
    cal, test = np.split(errors, 2)
    for coverage in levels:
        rank = int(np.ceil((len(cal)+1)*coverage/100))
        radius = np.sort(cal)[rank-1]
        assert radius >= 0
        yield 100*np.mean(test <= radius), 2*radius, np.median(test)
