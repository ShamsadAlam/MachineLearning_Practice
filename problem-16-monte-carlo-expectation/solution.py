from collections.abc import Callable
from typing import Any
import numpy as np
from numpy.typing import ArrayLike


def solve(f: Callable[..., Any], samples: ArrayLike) -> float:
    samples = np.array(samples, float)
    output = f(samples)
    Sum = np.sum(output)
    return Sum/ len(samples)
    pass
