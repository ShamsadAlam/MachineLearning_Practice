import numpy as np
from numpy.typing import ArrayLike

def solve(x: float, mu: ArrayLike, sigma: ArrayLike, pi: ArrayLike) -> np.ndarray:

    mu, sigma, pi = np.array(mu, dtype=float), np.array(sigma, dtype=float), np.array(pi, dtype=float)

    # Calculate log probabilities
    log_prob = np.log(pi) - np.log(sigma) - 0.5 * ((x - mu) / sigma)**2

    # Normalize probabilities
    log_prob -= np.max(log_prob)
    prob = np.exp(log_prob)

    return prob / np.sum(prob)
