import numpy as np
import pytest

import filters


@pytest.fixture
def gray_image():
    return np.arange(32 * 32, dtype=np.uint8).reshape(32, 32)


@pytest.mark.parametrize("k", [3, 5, 7, 9])
def test_mean_filter_preserves_shape(gray_image, k):
    result = filters.mean(gray_image, k)
    assert result.shape == gray_image.shape
    assert result.dtype == gray_image.dtype


def test_median_filter_preserves_shape(gray_image):
    result = filters.median(gray_image)
    assert result.shape == gray_image.shape


def test_hist_eq_preserves_shape(gray_image):
    result = filters.hist_eq(gray_image)
    assert result.shape == gray_image.shape
