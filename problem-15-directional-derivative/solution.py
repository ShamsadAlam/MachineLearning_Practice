import numpy as np
from numpy.typing import ArrayLike


def solve(grad: list[float], direction: ArrayLike) -> float:
    grad = np.array(grad, float)
    direction = np.array(direction, float)

    unitDirection = direction/np.linalg.norm(direction)
    return grad @ unitDirection
    pass
