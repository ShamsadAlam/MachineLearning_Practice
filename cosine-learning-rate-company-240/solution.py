def solve(t: int, T: int, lr_max: float, lr_min: float) -> float:
    return lr_min + 0.5*(lr_max-lr_min)*(1+np.cos(np.pi*t/T))
