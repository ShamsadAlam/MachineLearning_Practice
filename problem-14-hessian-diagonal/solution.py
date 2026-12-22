import numpy as np

def solve(f, x, h=1e-5):

    x = np.array(x, dtype=float)

    result = np.zeros(len(x))

    fx = f(x)

    for i in range(len(x)):

        x1 = x.copy()
        x2 = x.copy()

        x1[i] += h
        x2[i] -= h

        result[i] = (f(x1) - 2*fx + f(x2)) / (h*h)

    return result
