from typing import Any
import numpy as np
from numpy.typing import ArrayLike


def solve(x: ArrayLike) -> tuple[float, Any]:
    x = np.array(x, float)
    if x.ndim != 1 or x.size == 0 or not np.all((x == 0) | (x == 1)):
        raise ValueError("x must be a non-empty 1-D sequence of 0/1 values")
    cnt1=0
    for i in x:
        if i == 1:
            cnt1+=1
    p = cnt1/len(x)
    return (p, p*(1-p))
    pass
