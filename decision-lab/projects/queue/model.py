"""How many agents will keep the support queue inside a ten-minute promise?"""
import heapq
import numpy as np


def run(levels):
    rng = np.random.default_rng(372)
    shifts = []
    for _ in range(80):
        arrivals = np.sort(rng.uniform(0, 480, rng.poisson(320)))
        shifts.append(list(zip(arrivals, rng.lognormal(1.9, .55, len(arrivals)))))
    for agents in levels:
        waits = []
        for shift in shifts:
            free = [0.] * agents
            for arrival, duration in shift:
                start = max(free[0], arrival)
                heapq.heapreplace(free, start + duration)
                waits.append(start-arrival)
        assert min(waits) >= 0
        yield 100*np.mean(np.array(waits) <= 10), np.percentile(waits, 90), 1250*agents
