# Contribution of far-red-light photosynthesis to the ecology of a sabkha ecosystem

This repository is part of the supplement for [paper](https://wikipedia.org) and provides the necessary code to reproduce its figures. The data used for the figures in the publication can be downloaded [here](https://figshare.com/s/89113994175005fa0eaa)
).

## Features

- Load `.lif` files via `readlif` and build a hypercube `(H, W, L)`.
- Compute wavelength vector and summed intensity maps.
- Threshold low-signal pixels.
- Far-red deviation: `sum(712–750) / sum(600–768)` → classify pixels.
- RGB overlay (R: others, G: non-FaRLiP, B: FaRLiP) scaled by saturation.
- ROI panel plots (image + raw normalized spectrum).
- Group summaries with Savitzky–Golay smoothed spectra.
  
## Installation

- Create virtual environment (venv, conda, etc.)
- Activate virtual environment
- Install `lambdascan`-package
- Make environment available for jupyeter notebooks (`python -m ipykernel install --user --name lambdascan`)

## Usage

- Download data and place in `./Data`
- Start jupyter notebook
- Make sure the correct kernel is selected
- Execute cells

## Contact

If you have any questions regarding this repository please contact [Shujie](shujiewu77@gmail.com).

