def solve(losses: list[float], patience: int) -> int:

    best_loss = float('inf')
    count = 0

    for i, loss in enumerate(losses):

        if loss < best_loss:
            best_loss = loss
            count = 0

        else:
            count += 1

        if count == patience:
            return i

    return -1
