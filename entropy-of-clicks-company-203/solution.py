
import numpy as np
from numpy.typing import ArrayLike
import math

def solve(p: ArrayLike) -> float:

    p = np.array(p, dtype=float)

    if p.ndim != 1 or p.size == 0 or np.any(p < 0) or not np.isclose(p.sum(), 1.0):
        raise ValueError("Invalid probability vector")

    H = 0

    for i in p:
        if i > 0:
            H += i * math.log(i, 2)

    return float(-H)
