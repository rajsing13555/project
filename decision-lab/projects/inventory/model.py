"""How much safety stock is worth carrying when supplier lead times vary?"""
import numpy as np


def run(levels):
    rng = np.random.default_rng(44)
    demand = rng.poisson(40, (365, 100))
    lead = rng.integers(2, 7, demand.shape)
    stores = np.arange(100)
    for buffer in levels:
        target = 40*(4+buffer)
        stock = np.full(100, target)
        inbound = np.zeros((372, 100), dtype=int)
        pipeline = np.zeros(100, dtype=int)
        lost = held = 0
        for t, requests in enumerate(demand):
            stock += inbound[t]
            pipeline -= inbound[t]
            sales = np.minimum(stock, requests)
            stock -= sales
            lost += (requests-sales).sum()
            held += stock.sum()
            order = target - stock - pipeline
            assert np.all(order >= 0)
            inbound[t+lead[t], stores] += order
            pipeline += order
        yield (2*held + 45*lost)/100, 100*(1-lost/demand.sum()), lost/100
