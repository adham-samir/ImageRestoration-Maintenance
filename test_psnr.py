import numpy as np

from metrics import psnr


def test_psnr_identical_images_returns_infinity():
    image = np.zeros((4, 4), dtype=np.uint8)
    assert psnr(image, image) == float("inf")
