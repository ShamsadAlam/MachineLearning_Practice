import numpy as np

def solve(X):
    X = np.array(X, float)
    n = len(X)

    result = np.zeros((n, n))

    for i in range(n):
        for j in range(n):
            result[i][j] = np.sum((X[i] - X[j]) ** 2)

    return result
