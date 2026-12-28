import numpy as np
from numpy.typing import ArrayLike

def solve(A: ArrayLike, B: ArrayLike) -> float:
    A = np.array(A, dtype=bool)
    B = np.array(B, dtype=bool)
    
    b_count = B.sum()
    if b_count == 0:
        return 0.0
    
    return float((A & B).sum() / b_count)
