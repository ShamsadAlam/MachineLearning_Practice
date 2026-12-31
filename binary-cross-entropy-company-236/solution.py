import numpy as np
from numpy.typing import ArrayLike


def solve(z: ArrayLike, y: ArrayLike) -> float:
    z, y = np.array(z, float), np.array(y, float)
    return float(np.mean(np.maximum(z,0) - z*y + np.log(1+np.exp(-np.abs(z)))))
    pass
