import numpy as np

def solve(X, y, q):
    X = np.asarray(X, dtype=float)
    y = np.asarray(y)
    q = np.asarray(q, dtype=float)
    denominator = np.linalg.norm(X, axis=1) * np.linalg.norm(q)
    scores = np.divide(X @ q, denominator, out=np.zeros(len(X)), where=denominator != 0)
    return y[int(np.argmax(scores))]        # np.argmax()	Returns index of maximum value
