import numpy as np
from numpy.typing import ArrayLike


def solve(
    X: ArrayLike,
    gamma: int | list[float],
    beta: int | list[float],
    eps: float = 1e-05,
) -> np.ndarray:
    X = np.array(X, float)
    mean = np.mean(X, axis=-1, keepdims=True)   
    var = np.var(X, axis=-1, keepdims=True)
    
    # - axis=-1: Calculate along the last axis (each row). 
    # - keepdims=True: Keep dimensions so NumPy can broadcast correctly.

    normalized = (X - mean) / np.sqrt(var + eps)

    return gamma * normalized + beta
