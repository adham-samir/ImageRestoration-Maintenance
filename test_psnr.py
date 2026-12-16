import numpy as np
import pytest

from metrics import psnr


def test_psnr_identical_images_returns_infinity():
    image = np.zeros((4, 4), dtype=np.uint8)
    assert psnr(image, image) == float("inf")


def test_psnr_black_and_white_images_is_zero_db():
    black = np.zeros((4, 4), dtype=np.uint8)
    white = np.full((4, 4), 255, dtype=np.uint8)
    assert psnr(black, white) == 0.0


def test_psnr_rejects_different_shapes():
    a = np.zeros((4, 4, 3), dtype=np.uint8)
    b = np.ones((4, 1, 3), dtype=np.uint8)
    with pytest.raises(ValueError):
        psnr(a, b)
