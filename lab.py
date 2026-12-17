"""07 · Steering tone with activation addition"""
import json
import math
from statistics import mean


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def add(a, b, scale=1.):
    return [x + scale*y for x, y in zip(a, b, strict=True)]


def unit(v):
    length = math.sqrt(dot(v, v))
    if length <= 1e-12:
        raise ValueError("A direction needs nonzero length")
    return [x/length for x in v]


def sigmoid(x):
    return 1/(1+math.exp(-x))


def lab07(rng):
    """Compare a single style pair and the mean of three differences."""
    differences = [[2, 1], [2, -1], [2, 0]]
    # TODO avg · See README.md for the exercise.
    avg = todo("avg")
    rows = []
    for label, v in [('single', differences[0]), ('mean', avg)]:
        for strength in [-2, 0, 2]:
            h = add([-1, 2], unit(v), strength)
            rows.append(dict(pair=label, strength=strength, state=h, p=sigmoid(h[0])))
    return rows


if __name__ == "__main__":
    result = lab07(None)
    print(json.dumps(result, indent=2, allow_nan=False))
