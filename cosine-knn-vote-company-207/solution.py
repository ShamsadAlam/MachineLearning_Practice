import numpy as np

def solve(X, y, q):

    X = np.array(X, dtype=float)
    q = np.array(q, dtype=float)

    dot = X @ q

    norms = np.linalg.norm(X, axis=1) * np.linalg.norm(q)

    similarities = np.zeros(len(X))

    np.divide(dot, norms, out=similarities, where=norms != 0)

    return y[np.argmax(similarities)]
