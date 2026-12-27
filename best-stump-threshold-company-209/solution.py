import numpy as np

def gini(y):
    p = np.mean(y == 1)
    return 1 - p**2 - (1-p)**2

def solve(x, y):
    x = np.array(x, dtype=float)
    y = np.array(y, dtype=int)

    # Sort x and maintain corresponding y
    idx = np.argsort(x)     # np.argsort() returns the indices that would sort the array, rather than directly sorting it.
    x, y = x[idx], y[idx]

    best_score = float('inf')
    best_threshold = None

    for i in range(1, len(x)):
        if x[i] == x[i-1]:
            continue

        threshold = (x[i] + x[i-1]) / 2

        left = y[:i]
        right = y[i:]

        score = (len(left)*gini(left) +
                 len(right)*gini(right)) / len(y)

        if score < best_score:
            best_score = score
            best_threshold = threshold

    if best_threshold is None:
        raise ValueError("Need two distinct feature values")

    return float(best_threshold)
