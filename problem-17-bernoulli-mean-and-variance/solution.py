from typing import Any
import numpy as np
from numpy.typing import ArrayLike


def solve(x: ArrayLike) -> tuple[float, Any]:
    x = np.array(x, float)
    if x.ndim != 1 or x.size == 0 or not np.all((x == 0) | (x == 1)):
        raise ValueError("x must be a non-empty 1-D sequence of 0/1 values")

    p = np.mean(x)
    return (p, p*(1-p))
    pass
