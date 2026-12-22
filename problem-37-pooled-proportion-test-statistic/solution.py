
import numpy as np

def solve(a, b):

    a = np.array(a)
    b = np.array(b)

    n1 = len(a)
    n2 = len(b)

    p1 = np.mean(a)
    p2 = np.mean(b)

    pooled = (np.sum(a) + np.sum(b)) / (n1 + n2)

    se = np.sqrt(pooled * (1 - pooled) * (1/n1 + 1/n2))

    if se == 0:
        return float('nan')

    z = (p1 - p2) / se

    return float(z)
