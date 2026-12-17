"""How should three warehouses reroute orders when the cheapest hub loses capacity?"""
import numpy as np
from scipy.optimize import linprog


def allocate(loss):
    freight = np.array([[11, 26, 30, 17, 43], [14, 19, 26, 36, 35],
                        [31, 15, 12, 40, 14], [150] * 5])
    capacity = np.array([450, 390, 420 * (100 - loss) // 100, 985])
    demand = np.array([260, 195, 175, 190, 165])
    result = linprog(freight.ravel(), A_ub=np.kron(np.eye(4), np.ones(5)),
                     b_ub=capacity, A_eq=np.tile(np.eye(5), (1, 4)),
                     b_eq=demand, method='highs')
    if not result.success:
        raise ValueError(result.message)
    plan = result.x.reshape(4, 5)
    assert np.allclose(plan.sum(0), demand) and np.all(plan.sum(1) <= capacity)
    # The last origin represents unserved demand rather than a real depot.
    remaining = demand.copy()
    baseline = 0
    for k in freight.argsort(axis=None, kind='stable'):
        i, j = divmod(k, 5)
        units = min(capacity[i], remaining[j])
        baseline += units * freight[i, j]
        remaining[j] -= units
        capacity[i] -= units
    assert result.fun <= baseline + 1e-6
    return plan, baseline, result.fun


def run(levels):
    for loss in levels:
        plan, baseline, cost = allocate(loss)
        yield cost, baseline, plan[-1].sum()
