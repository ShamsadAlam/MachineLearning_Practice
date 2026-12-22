import numpy as np
from numpy.typing import ArrayLike


def solve(a: ArrayLike, b: ArrayLike) -> float:
    a, b = np.array(a, float), np.array(b, float)
    n1, n2 = len(a), len(b)
    x1, x2 = 0, 0
    for i in a:
        if i == 1: x1 += 1
    for i in b:
        if i == 1: x2 += 1
    P1 = x1 / n1
    P2 = x2 / n2

    P = (x1 + x2) / (n1 + n2)

    StandardError = np.sqrt(P*(1-P)*(1/n1 + 1/n2))

    Z = (P1 - P2)/StandardError
    return Z
    pass
