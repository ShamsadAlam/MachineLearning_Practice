import numpy as np

def solve(A, x):
    A, x = np.asarray(A,float), np.asarray(x, float)
    return np.array([row @ x for row in A])     # dot product -> row @ x
    """Implement Matrix-Vector Product from the mathematical contract in README.md."""
