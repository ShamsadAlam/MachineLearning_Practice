import numpy as np
from numpy.typing import ArrayLike


def solve(x: ArrayLike) -> np.ndarray:
    x = np.array(x, float)
    val = np.linalg.norm(x)
    if val == 0:
        return x
    return np.array(x)/val
    pass
