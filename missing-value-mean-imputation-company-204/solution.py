
import numpy as np
from numpy.typing import ArrayLike

def solve(X: ArrayLike) -> np.ndarray:
    X = np.array(X, float)

    for i in range(X.shape[1]):
        # Extract current column
        col = X[:, i]

        # Find non-NaN values
        valid = ~np.isnan(col)

        # If column has at least one valid value
        if np.any(valid):
            
            # Calculate column mean
            mean = np.mean(col[valid])

            # Replace NaN with mean
            col[~valid] = mean

    return X
