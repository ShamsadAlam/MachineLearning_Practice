
import numpy as np
from numpy.typing import ArrayLike

def solve(logits: ArrayLike) -> np.ndarray:

    logits = np.array(logits, dtype=float)

    m = np.max(logits)

    Prob = []
    denominator = 0

    for i in logits:
        val = np.exp(i - m)
        Prob.append(val)
        denominator += val

    Prob = np.array(Prob) / denominator

    return Prob
