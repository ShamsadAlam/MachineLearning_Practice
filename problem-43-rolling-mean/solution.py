import numpy as np
from numpy.typing import ArrayLike

def solve(x: ArrayLike, window: int) -> np.ndarray:
    x = np.array(x, dtype=float)
    n = len(x)

    if window < 1:
        raise ValueError("Window must be at least 1")

    # Initially fill the entire array with NaN
    result = np.full(n, np.nan)

    # Start when the first complete window is available
    for i in range(window - 1, n):
        result[i] = np.mean(x[i - window + 1 : i + 1])

    return result
