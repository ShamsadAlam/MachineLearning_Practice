import numpy as np

def solve(X):

    X = np.array(X, dtype=float, copy=True)

    for j in range(X.shape[1]):
        col=X[:,j]; m=np.nanmean(col)
        col[np.isnan(col)]=m
    return X
