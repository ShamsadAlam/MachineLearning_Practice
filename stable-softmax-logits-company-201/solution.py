
import numpy as np
from numpy.typing import ArrayLike

def solve(logits: ArrayLike) -> np.ndarray:

    logits = np.array(logits, dtype=float)

    logits = logits - np.max(logits)

    exp_values = np.exp(logits)

    probabilities = exp_values / np.sum(exp_values)

    return probabilities
