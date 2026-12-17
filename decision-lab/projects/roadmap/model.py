"""Which features fit a release when engineering time and design capacity are scarce?"""
from itertools import combinations

# Name, weekly reach, impact, confidence, engineering weeks, design days, prerequisite.
FEATURES = [
    ('Event log', 450, 1, .95, 2, 1, ''),
    ('Smart retry', 650, 2, .85, 4, 3, 'Event log'),
    ('Address hints', 900, 1, .8, 3, 3, ''),
    ('Pickup slots', 700, 2, .7, 6, 5, ''),
    ('Order alerts', 900, 1, .85, 4, 2, 'Event log'),
    ('Fast refunds', 500, 3, .8, 7, 4, 'Event log'),
    ('Saved carts', 350, 2, .9, 4, 3, ''),
    ('Gift notes', 240, 1, .9, 2, 2, '')]


def value(item):
    return item[1]*item[2]*item[3]


def feasible(items, weeks):
    names = {item[0] for item in items}
    return (sum(i[4] for i in items) <= weeks and sum(i[5] for i in items) <= 12
            and all(not i[6] or i[6] in names for i in items))


def choose(weeks):
    bundles = (b for n in range(len(FEATURES)+1) for b in combinations(FEATURES, n))
    return max((b for b in bundles if feasible(b, weeks)), key=lambda b: sum(map(value, b)))


def run(levels):
    for weeks in levels:
        best = choose(weeks)
        greedy = []
        for item in sorted(FEATURES, key=lambda i: -value(i)/i[4]):
            if feasible(greedy + [item], weeks):
                greedy.append(item)
        assert feasible(best, weeks)
        yield sum(map(value, best)), sum(map(value, greedy)), sum(i[5] for i in best)
