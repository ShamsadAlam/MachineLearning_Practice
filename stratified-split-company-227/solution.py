import numpy as np
from numpy.typing import ArrayLike


def solve(
    y: ArrayLike,
    val_fraction: float,
    seed: int = 0,
) -> tuple[np.ndarray, np.ndarray]:
    y = np.array(y, float)
    rng = np.random.default_rng(seed)
    train_idx, test_idx = [] ,[]
    for cls in np.unique(y):
        idx = np.where(y == cls)[0]
        rng.shuffle(idx)
        k = int(round(len(idx)*val_fraction))
        test_idx.extend(idx[:k])
        train_idx.extend(idx[k:])
    return (np.sort(train_idx), np.sort(test_idx))
