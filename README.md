# Image Restoration in the Presence of Noise

A simple desktop application (Python + Tkinter) that:
1. loads an image,
2. adds **Salt & Pepper**, **Gaussian**, or **Speckle** noise,
3. restores it with a **Mean**, **Median**, **Gaussian** filter or **Histogram Equalization**,
4. and compares the results using **PSNR**.

This is a starter-level image-processing project — only classic, well-known
techniques are used.

## Requirements

- Python 3
- Packages in `requirements.txt`

## Install

```bash
pip install -r requirements.txt
```

Tkinter needs the system Tk library. If `import tkinter` fails with
`libtk8.6.so` missing, install it:

| Distro        | Command                     |
|---------------|-----------------------------|
| Arch/CachyOS  | `sudo pacman -S tk`         |
| Debian/Ubuntu | `sudo apt install python3-tk` |

## Run

```bash
python main.py
```

The app opens with a sample image already loaded, so you can start immediately.

## Sample images

The `images/` folder ships with ready-to-use test images:

| File             | Why it's useful                                  |
|------------------|--------------------------------------------------|
| `lena.jpg`       | Classic portrait — smooth areas + fine detail    |
| `baboon.jpg`     | Heavily textured — a hard case for any filter    |
| `fruits.jpg`     | Colourful natural scene                          |
| `board.jpg`      | Fine high-frequency detail                       |
| `sudoku.png`     | Sharp text/lines — noise is very visible         |
| `lowcontrast.png`| Faded image — shows off Histogram Equalization   |

`lena/baboon/fruits/board/sudoku` come from OpenCV's public sample data.

## How to use

1. Pick a **Sample** from the top-right, or click **Open File...** for your own image.
2. In **Step 1**, choose a **Noise type** and drag the **Level** slider, then click **Add Noise**.
3. In **Step 2**, choose a **Filter** and a **Kernel size**, then click **Restore**.
4. The window shows **Original | Noisy | Restored** with the PSNR of each.
5. **Save Restored Image** writes the result to a file.
6. **Run Full Comparison** tests every noise type against every filter and
   shows a PSNR table; **Export CSV** saves it for your report.

## Files

| File                 | Purpose                                          |
|----------------------|--------------------------------------------------|
| `main.py`            | Tkinter GUI + application logic                  |
| `noise.py`           | Salt & Pepper / Gaussian / Speckle noise         |
| `filters.py`         | Mean / Median / Gaussian filters + Histogram EQ  |
| `metrics.py`         | PSNR calculation                                 |

## Expected results (for your report)

- **Salt & Pepper** noise → **Median** filter works best.
- **Gaussian** noise → **Mean** or **Gaussian** filter works best.
- **Histogram Equalization** improves *contrast* but does **not** remove noise,
  so its PSNR is usually low — a good point to discuss.

Higher PSNR (in dB) means the restored image is closer to the original.

---

# Software Maintenance Project Report

This repository started from the existing `ImageRestoration` project. The original code was imported as the baseline, and then maintenance work was done with Git, branches, PyTest, a corrective bug fix, and GitHub.

## Session 1 — Maintenance categories for ImageRestoration

| Type | Change requested | Risk | How to verify |
|---|---|---|---|
| Corrective | Fix `psnr()` so images with different shapes raise `ValueError` instead of returning a wrong number. | Callers that pass different shapes will now get an error instead of a value. | Run `test_psnr_rejects_different_shapes` and the full `python -m pytest -v` suite. |
| Adaptive | Update the code if a newer Python or OpenCV version changes the API. | The GUI or filters might stop working after the library change. | Run `python -m pytest -v` and open the app to load and restore a sample image. |
| Perfective | Add an option to sort the PSNR comparison table by score. | The table rows may be in a different order or a column may display incorrectly. | Run a full comparison and check the table order and PSNR values. |
| Preventive | Refactor the duplicated noise clipping into one helper and keep tests for the noise functions. | The refactor could change clipping or the output dtype. | Run `python -m pytest -v` after the refactor. |

The corrective fix and preventive refactor were done in this project. The adaptive and perfective items are written examples.

## Session 2 — Repository setup

```text
$ git status
On branch main
nothing to commit, working tree clean

$ git log --oneline
2ca853d Import baseline ImageRestoration project
```

Staging means choosing which changes will go into the next commit. Committing means saving those staged changes as a snapshot in the project history.

## Session 3 — Three meaningful commits

- `e735c49` — `Add PSNR identical-image test`: adds a test that identical images return infinity PSNR.
- `8acd6ed` — `Refactor duplicated noise clipping`: moves the repeated clipping logic in `noise.py` into `_clip_uint8` while keeping the tests passing.
- `eee628a` — `Fix PSNR for different image shapes`: adds a regression test and makes `psnr()` raise `ValueError` when two images have different shapes.

## Session 4 — Branching, merge conflict, and resolution

```text
*   9287481 Merge pull request #2 from adham-samir/fix/psnr-shape
|\
| * eee628a (fix/psnr-shape) Fix PSNR for different image shapes
|/
* 8acd6ed (refactor/noise-clipping) Refactor duplicated noise clipping
* a1ddd94 (test/image-processing) Add fixture and parametrized filter/noise tests
*   698970a Resolve PSNR test merge conflict
|\
| * df33115 (test/psnr-edge) Add PSNR black-and-white edge test
* | e735c49 (test/psnr-basic) Add PSNR identical-image test
|/
* 2ca853d Import baseline ImageRestoration project
```

Commands used for the conflict:

```bash
git switch main
git merge test/psnr-basic
git merge test/psnr-edge
# test_psnr.py had a conflict; both tests were kept
git add test_psnr.py
git commit -m "Resolve PSNR test merge conflict"
python -m pytest -v
```

Testing after resolving a conflict is important because the resolved file may remove a test by mistake or still contain conflict markers. Both tests passed after resolution.

## Session 5 — PyTest tests

Tests are in `test_psnr.py`, `test_filters.py`, and `test_noise.py`.

```python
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
```

Final test run:

```text
$ python -m pytest -v
collected 13 items

test_filters.py::test_mean_filter_preserves_shape[3] PASSED
test_filters.py::test_mean_filter_preserves_shape[5] PASSED
test_filters.py::test_mean_filter_preserves_shape[7] PASSED
test_filters.py::test_mean_filter_preserves_shape[9] PASSED
test_filters.py::test_median_filter_preserves_shape PASSED
test_filters.py::test_hist_eq_preserves_shape PASSED
test_noise.py::test_salt_pepper_preserves_shape_and_dtype PASSED
test_noise.py::test_salt_pepper_zero_amount_returns_same_image PASSED
test_noise.py::test_gaussian_zero_sigma_returns_same_image PASSED
test_noise.py::test_speckle_zero_sigma_returns_same_image PASSED
test_psnr.py::test_psnr_identical_images_returns_infinity PASSED
test_psnr.py::test_psnr_black_and_white_images_is_zero_db PASSED
test_psnr.py::test_psnr_rejects_different_shapes PASSED

13 passed
```

## Session 6 — Fixture and parametrized test

```python
@pytest.fixture
def gray_image():
    return np.arange(32 * 32, dtype=np.uint8).reshape(32, 32)


@pytest.mark.parametrize("k", [3, 5, 7, 9])
def test_mean_filter_preserves_shape(gray_image, k):
    result = filters.mean(gray_image, k)
    assert result.shape == gray_image.shape
    assert result.dtype == gray_image.dtype
```

- Kernel size `3`, `5`, `7`, and `9` were chosen because these are all the kernel sizes the app offers.
- The `gray_image` fixture gives each test a fresh image array, so one test does not change the input for another test.

## Session 7 — Bug report and regression test

Bug report:

- **Title:** PSNR accepts images with different shapes
- **Environment:** Python 3.14.10, OpenCV 5.0.0, Linux, commit `8acd6ed`
- **Steps to reproduce:** create a `4 x 4 x 3` array and a `4 x 1 x 3` array, then call `psnr(a, b)`.
- **Expected result:** `ValueError`
- **Actual result:** `48.13` because NumPy broadcasts the shapes
- **Evidence:** `test_psnr_rejects_different_shapes` failed before the fix
- **Severity / impact:** a caller gets a wrong PSNR value instead of an error

Before the fix:

```text
collected 13 items
...
test_psnr.py::test_psnr_rejects_different_shapes FAILED

E       Failed: DID NOT RAISE <class 'ValueError'>

========================= 1 failed, 12 passed in 0.37s =========================
```

After the fix:

```text
collected 13 items
...
test_psnr.py::test_psnr_rejects_different_shapes PASSED

============================== 13 passed in 0.31s ==============================
```

The fix was done on branch `fix/psnr-shape`, not directly on `main`. This was a real defect already in the imported baseline, so no artificial defect was added to the shared `main` branch.

## Session 8 — GitHub issue, pull request, and review comments

Repository: https://github.com/adham-samir/ImageRestoration-Maintenance  
Issue: https://github.com/adham-samir/ImageRestoration-Maintenance/issues/1  
Pull request: https://github.com/adham-samir/ImageRestoration-Maintenance/pull/2

### Issue

**Title:** PSNR accepts images with different shapes

**Problem:** `psnr()` returns a number when the two images have different shapes because NumPy broadcasts them.

**Expected behavior:** `psnr()` should raise `ValueError` when the two images do not have the same shape.

**Acceptance criteria:**

- Images with different shapes raise `ValueError`.
- Images with the same shape still return the same PSNR as before.
- A regression test covers the different-shape case.

### Pull request

```markdown
## Purpose

Fix #1 so `psnr()` does not return a wrong value for images with different shapes.

## Changes

- Raise `ValueError` when the two images do not have the same shape.
- Add a regression test for different image shapes.

## Tests

- [x] `python -m pytest -v`
- [x] New regression test added

## Risk / notes

This only changes behavior when the two images have different shapes. Images with the same shape work as before.

Closes #1
```

### Review comments

1. **Correctness:** The shape check is in the right place, so images with different shapes now raise `ValueError` instead of returning a wrong PSNR value. Images with the same shape keep the same behavior.
2. **Testing:** The new regression test covers the different-shape case, and the existing identical-image and black-and-white tests still cover same-shape behavior. As a small improvement, the `raises` check could use `match='same shape'` to show the test fails for the intended reason.
3. **Optional maintainability:** The function is still short and easy to read. A short docstring saying it returns infinity for identical images and raises `ValueError` for different shapes could help future readers, but this is not blocking.
