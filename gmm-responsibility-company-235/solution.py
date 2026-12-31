import numpy as np
from numpy.typing import ArrayLike

def solve(x: float, mu: ArrayLike, sigma: ArrayLike,
          pi: ArrayLike) -> np.ndarray:

    mu = np.array(mu, dtype=float)
    sigma = np.array(sigma, dtype=float)
    pi = np.array(pi, dtype=float)

    # Calculate Gaussian probabilities
    prob = (pi / (sigma * np.sqrt(2 * np.pi))) * \
           np.exp(-0.5 * ((x - mu) / sigma)**2)

    # Normalize probabilities
    return prob / np.sum(prob)
