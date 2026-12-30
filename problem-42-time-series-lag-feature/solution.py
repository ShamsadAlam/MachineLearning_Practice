import numpy as np
from numpy.typing import ArrayLike


def solve(x: ArrayLike) -> np.ndarray:
    x = np.array(x, float)
    for i in range(len(x)-1, 0, -1):
        x[i] = x[i-1]
    x[0] = np.nan
    return x
    pass
