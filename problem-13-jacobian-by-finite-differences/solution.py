from collections.abc import Callable
from typing import Any
import numpy as np
from numpy.typing import ArrayLike


def solve(f: Callable[..., Any], x: ArrayLike, h: float = 1e-05) -> np.ndarray:
    x = np.asarray(x, float)
    y = np.asarray(f(x), float)
    J = np.zeros((len(y), len(x)))
    for j in range(len(x)):
        e = np.zeros_like(x)
        e[j] = h
        J[:, j] = (np.asarray(f(x+e)) - np.asarray(f(x-e))) / (2*h)
    return J
    pass
