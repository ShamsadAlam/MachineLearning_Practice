import numpy as np


def solve(A):
    A = np.asarray(A, float)
    return np.linalg.norm(A)
    # TODO: Return the Frobenius norm of A.
    pass
