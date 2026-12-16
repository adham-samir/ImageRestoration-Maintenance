import numpy as np


def psnr(a, b):
    if a.shape != b.shape:
        raise ValueError("Images must have the same shape")
    a = a.astype(np.float64)
    b = b.astype(np.float64)
    mse = np.mean((a - b) ** 2)
    if mse == 0:
        return float("inf")
    return 10 * np.log10((255.0 ** 2) / mse)
