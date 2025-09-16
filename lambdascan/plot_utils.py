from scipy import signal

import numpy as np
from matplotlib import pyplot as plt


def roi_spectrum(cube, roi_slice, normalize=True, smooth=False, win=15, poly=3):
    """Sum ROI over (Y,X) → 1D spectrum; optional normalization and Savitzky–Golay smoothing."""
    spec = cube[roi_slice].sum(axis=(0, 1))  # (L,)
    if normalize:
        smin, smax = spec.min(), spec.max()
        spec = (spec - smin) / (smax - smin + 1e-12)
    if smooth:
        n = spec.size
        w = min(win, n if n % 2 == 1 else n - 1)  # odd and <= n
        if w < 3:
            return spec
        if w % 2 == 0:
            w -= 1
        p = min(poly, max(1, w - 1))
        spec = signal.savgol_filter(spec, window_length=w, polyorder=p)
        if normalize:
            smin, smax = spec.min(), spec.max()
            spec = (spec - smin) / (smax - smin + 1e-12)
    return spec


def plot_roi_panel(cube, roi_slice, wavelengths, title_prefix="ROI", cmap="viridis", smooth=False):
    """Left: summed image in ROI; Right: ROI spectrum (raw or smoothed)."""
    fig, (ax_img, ax_spec) = plt.subplots(1, 2, figsize=(8, 4), dpi=320)

    img = cube.sum(axis=2)[roi_slice]
    ax_img.imshow(img, cmap=cmap, origin="upper")
    ax_img.set_title(f"{title_prefix} summed intensity")
    ax_img.set_xlabel("X index"); ax_img.set_ylabel("Y index")

    spec = roi_spectrum(cube, roi_slice, normalize=True, smooth=smooth)
    ax_spec.plot(wavelengths, spec)
    ax_spec.set_ylim(0, 1.0)
    ax_spec.set_xlim(wavelengths.min(), wavelengths.max())
    ax_spec.set_xlabel("Wavelength (nm)")
    ax_spec.set_ylabel("Intensity (normalized)")
    ax_spec.set_title(f"{title_prefix} spectrum ({'smoothed' if smooth else 'raw'})")

    plt.tight_layout()
    plt.show()


def summary_plot(cube, roi_items, wavelengths, title, smooth=True, legend_fontsize=11):
    """Overlay spectra for a list of (name, roi_slice)."""
    plt.figure(figsize=(7, 6), dpi=320)
    for name, roi in roi_items:
        spec = roi_spectrum(cube, roi, normalize=True, smooth=smooth)
        plt.plot(wavelengths, spec, label=name)
    plt.ylim(0, 1.02)
    plt.xlim(600, 770)
    plt.xlabel("Wavelength (nm)", fontsize=13)
    plt.ylabel("Intensity (normalized to max.)", fontsize=13)
    plt.title(title)
    plt.legend(frameon=False, fontsize=legend_fontsize)
    plt.tick_params(axis="both", which="major", labelsize=12)
    plt.tight_layout()
    plt.show()
