
import numpy as np

def solve(x):

    x = np.array(x, dtype=float)

    Min = np.min(x)
    Max = np.max(x)

    if Max == Min:
        return np.zeros_like(x)

    return (x - Min) / (Max - Min)
