"""When a shopper’s preferences change, how quickly should a recommender forget?"""
import numpy as np


def run(levels):
    rates = np.array([[.23, .11, .07]]*60 + [[.08, .12, .32]]*60)
    outcome = np.random.default_rng(36).random((120, 250, 3)) < rates[:, None, :]
    stores = np.arange(250)
    for retention in levels:
        rng = np.random.default_rng(90)
        wins = np.zeros((250, 3))
        losses = np.zeros_like(wins)
        total = 0
        for day in outcome:
            action = rng.beta(1+wins, 1+losses).argmax(axis=1)
            click = day[stores, action]
            total += click.sum()
            wins *= retention/100
            losses *= retention/100
            wins[stores, action] += click
            losses[stores, action] += ~click
        assert total <= 120*len(stores)
        yield total/len(stores), outcome[:, :, 0].sum()/len(stores), rates.max(axis=1).sum()
