# Molecular Dynamics | Output Analysis

A small parser and reporting workflow for GROMACS-style XVG time series.

**Status:** Educational portfolio demonstration · Synthetic example data · Not original publication code.

![Example output (synthetic data)](results/preview.png)

## What this project demonstrates

Parse single-series XVG files, calculate descriptive summaries and visualize RMSD, RMSF and radius of gyration.

## Run locally

Python 3.10+ is recommended. From the repository directory:

```bash
python -m pip install -r requirements.txt
python analyze.py
```

The default inputs are in `data/`; regenerated outputs are written to `results/`. Run `python analyze.py --help` for input and output options. The included outputs were generated from the supplied examples.

## Interpretation and limitations

The series are synthetic and no molecular simulation is performed. Time-series standard deviation is descriptive; it is not uncertainty across independent replicates. No convergence claims are made.

## Provenance

The example data are synthetic and contain no patient data, biological sequences, or original experimental results. The code was prepared with AI assistance for portfolio development. It should be reviewed and understood by the portfolio owner before public release. For research use, validate against appropriate reference data and record software versions, parameters, and source provenance.

Input convention: time in ns, values in nm. Convert real XVG units explicitly if different.

Related publication: [Mani et al., 2023](https://pubmed.ncbi.nlm.nih.gov/37760106/). No published simulation data are included.
