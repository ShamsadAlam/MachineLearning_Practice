import numpy as np

def solve(f, x, h=1e-5):
    x = np.array(x, dtype=float)

    output = f(x)

    J = np.zeros((len(output), len(x)))

    for i in range(len(x)):

        x1 = x.copy()
        x2 = x.copy()

        x1[i] += h
        x2[i] -= h

        J[:, i] = (f(x1) - f(x2)) / (2 * h)

    return J
