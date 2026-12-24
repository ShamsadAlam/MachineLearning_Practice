import numpy as np
from numpy.typing import ArrayLike


def solve(x: ArrayLike) -> np.ndarray:
    x = np.array(x, float)
    Min = np.min(x)
    Max = np.max(x)
    if Max == Min:
        return np.zeros_like(x)

    for index, value in enumerate(x):
        x[index] = (value - Min) / (Max - Min)
        
    return x
    pass
