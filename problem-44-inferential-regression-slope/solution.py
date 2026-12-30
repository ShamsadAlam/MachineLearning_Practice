import numpy as np
from numpy.typing import ArrayLike


def solve(x: ArrayLike, y: ArrayLike) -> tuple[float, float]:
    x , y = np.array(x, float), np.array(y, float)
    x_mean, y_mean = np.mean(x), np.mean(y)
    num = np.sum((x-x_mean)*(y-y_mean))
    den = np.sum((x-x_mean)**2)
    m = num/den
    c = y_mean-m*x_mean
    return (m,c)
    pass
