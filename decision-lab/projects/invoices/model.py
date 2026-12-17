"""How much variance can automated invoice matching safely accept?"""
import numpy as np


def run(levels):
    rng = np.random.default_rng(46)
    order = rng.integers(500, 15000, size=10000)
    error = rng.random(len(order)) < .08
    extra = error*rng.uniform(.01, .15, len(order))*order
    invoice = order*rng.normal(1, .012, len(order)) + extra
    duplicate = rng.random(len(order)) < .02
    missing = rng.random(len(order)) < .04
    for pct in levels:
        review = duplicate | missing | (abs(invoice/order - 1) > pct/100)
        assert review[duplicate | missing].all()
        yield review.sum(), (error & ~review).sum(), review.sum()*32 + extra[~review].sum()
