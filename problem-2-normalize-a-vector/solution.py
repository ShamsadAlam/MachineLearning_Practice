import numpy as np


def solve(x):
    x = np.asarray(x,dtype=float)
    val = np.linalg.norm(x)
    if val==0:
        raise ValueError("zero vector")
    return x/val
    """Implement Normalize a Vector from the mathematical contract in README.md."""
