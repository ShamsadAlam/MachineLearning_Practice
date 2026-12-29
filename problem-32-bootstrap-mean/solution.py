
import numpy as np
from numpy.typing import ArrayLike

def solve(
    x: ArrayLike,
    B: int = 1000,
    alpha: float = 0.05,
    seed: int = 0
) -> tuple[float, float]:

    x = np.array(x, float)
    rng = np.random.default_rng(seed)
    means = []

    for i in range(B):

        # Generate a random sample with replacement
        sample = rng.choice(x, size=len(x), replace=True)
        # print('sample-> ', sample)

        # Calculate its mean
        means.append(np.mean(sample))
        # print("means-> ", means)

    # Calculate confidence interval
    low = np.quantile(means, alpha / 2)
    high = np.quantile(means, 1 - alpha / 2)

    return float(low), float(high)
