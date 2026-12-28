import numpy as np


def solve(prior: float, likelihood_h1: float, likelihood_h0: float) -> float:
    if not all(0 <= x <= 1 for x in [prior, likelihood_h1, likelihood_h0]):
        raise ValueError("Probabilities must be between 0 and 1")
        
    num = likelihood_h1 * prior
    den = (num + likelihood_h0 * (1-prior))
    if den == 0:
        raise ValueError("Total evidence probability is zero")
        
    return float(num/den)
