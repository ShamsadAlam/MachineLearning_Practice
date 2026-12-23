
import numpy as np
import math

def solve(p1: float, p2: float) -> int:

    if not (0 <= p1 <= 1 and 0 <= p2 <= 1) or p1 == p2:
        raise ValueError("Invalid proportions")

    z_alpha = 1.96
    z_beta = 0.84

    p = (p1 + p2) / 2

    numerator = (
        z_alpha * np.sqrt(2 * p * (1-p))
        + z_beta * np.sqrt(p1*(1-p1) + p2*(1-p2))
    ) ** 2

    denominator = (p1 - p2) ** 2

    n = numerator / denominator

    return math.ceil(n)
