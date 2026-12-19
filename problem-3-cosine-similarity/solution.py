import numpy as np


def solve(a, b):
    a, b = np.asarray(a,float), np.asarray(b,float)
    a_norm, b_norm = np.linalg.norm(a), np.linalg.norm(b)
    if a_norm == 0 or b_norm == 0:
        return 0.0
    return float(np.dot(a,b)/(a_norm*b_norm))
    """Implement Cosine Similarity from the mathematical contract in README.md."""
