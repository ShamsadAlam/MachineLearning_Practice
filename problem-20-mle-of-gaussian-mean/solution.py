import numpy as np
from numpy.typing import ArrayLike


def solve(x: ArrayLike) -> float:
    x = np.array(x, float)
    return x.mean()
    pass
