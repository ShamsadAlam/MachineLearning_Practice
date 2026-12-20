import numpy as np


def solve(X):
    X = np.asarray(X, float)
    return X.T@X
    # TODO: Return the Gram matrix X^T X.
    pass
