import numpy as np

import noise


def test_salt_pepper_preserves_shape_and_dtype():
    image = np.full((8, 8), 128, dtype=np.uint8)
    result = noise.salt_pepper(image, 0.1)
    assert result.shape == image.shape
    assert result.dtype == image.dtype


def test_salt_pepper_zero_amount_returns_same_image():
    image = np.full((8, 8), 128, dtype=np.uint8)
    assert np.array_equal(noise.salt_pepper(image, 0), image)


def test_gaussian_zero_sigma_returns_same_image():
    image = np.full((8, 8), 128, dtype=np.uint8)
    assert np.array_equal(noise.gaussian(image, 0), image)


def test_speckle_zero_sigma_returns_same_image():
    image = np.full((8, 8), 128, dtype=np.uint8)
    assert np.array_equal(noise.speckle(image, 0), image)
