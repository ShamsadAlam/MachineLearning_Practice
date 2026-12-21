import numpy as np
from numpy.typing import ArrayLike


def solve(A: ArrayLike, steps: int = 100) -> np.ndarray:
    A = np.asarray(A, float)
    v = np.ones(A.shape[0], float)
    for i in range(steps):
        v = A @ v
        norm = np.linalg.norm(v)
        if norm == 0:
            return v
        v /= norm
    return v;   
    pass
