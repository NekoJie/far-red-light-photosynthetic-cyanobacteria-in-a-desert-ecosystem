# Far-Red-Light Photosynthetic Cyanobacteria in a Desert Ecosystem: Visualization and Analysis

This repository contains the code and notebooks to reproduce figures and analyses for the accompanying [paper](https://doi.org/10.1093/ismeco/ycag370).  
Raw data for the published figures can be downloaded from [Figshare](https://figshare.com/s/89113994175005fa0eaa)

## Features

- Load Leica `.lif` lambda-scan files via `readlif` and assemble a hyperspectral cube `(H, W, L)`.
- Build wavelength vectors; visualize summed fluorescence maps.
- Threshold low-signal pixels.
- Compute **far-red deviation** `sum(712–750) / sum(600–768)` and classify pixels (FaRLiP / non-FaRLiP / others).
- Generate RGB overlays (R: others, G: non-FaRLiP, B: FaRLiP) scaled by saturation.
- Plot per-ROI panels (image + **raw** normalized spectrum). *ROIs are selected manually.*
- Plot group summaries with **Savitzky–Golay–smoothed** spectra.
  
## Installation

> Works on macOS/Linux/Windows. Python **3.10+** recommended (3.11/3.12 also fine).

```bash
### 1) Clone the repo
git clone https://github.com/NekoJie/far-red-light-photosynthetic-cyanobacteria-in-a-desert-ecosystem.git
cd far-red-light-photosynthetic-cyanobacteria-in-a-desert-ecosystem

### 2) Create & activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate           # Windows: .venv\Scripts\activate

### 3) Upgrade build tools
python -m pip install --upgrade pip setuptools wheel

### 4) Install the package in editable mode (installs dependencies)
pip install -e .

### 5) (Optional) Jupyter & kernel registration
python -m pip install jupyterlab ipykernel
python -m ipykernel install --user --name lambdascan-venv --display-name "Python (lambdascan .venv)"
```
## Usage

- Download data and place in `./data`(eg:data/WS17-envir.lif)
- Launch Jupyter from the activated venv
```bash
python -m jupyter lab
```

###In JupyterLab:
- Select the kernel “Python (lambdascan .venv)”.
- Open the notebooks in notebooks/.
- Update the path to your .lif file if needed (e.g., data/WS17-envir.lif).
- Run all cells to reproduce figures and overlays.

## Contact

If you have any questions regarding this repository please contact [Shujie Wu](shujiewu77@gmail.com).

