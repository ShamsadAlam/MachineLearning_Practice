
import numpy as np
from numpy.typing import ArrayLike

def solve(y: ArrayLike, test_size: float = 0.2, seed: int = 0):
    y = np.array(y)
    rng = np.random.default_rng(seed)   # np.random.default_rng(seed) to instantiate a local Generator object.

    train_idx = []
    test_idx = []

    for cls in np.unique(y):

        # Get indices belonging to this class
        # print("Idx: ", np.where(y == cls))
        idx = np.where(y == cls)[0]

        # Shuffle indices
        rng.shuffle(idx)
        # print(" Shuffle Idx: ", idx)

        # Calculate number of test samples
        k = int(len(idx) * test_size)

        # Split indices
        test_idx.extend(idx[:k])
        train_idx.extend(idx[k:])

    return  (np.sort(train_idx), np.sort(test_idx))
