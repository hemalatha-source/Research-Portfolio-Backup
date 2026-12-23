# Molecular Docking | Score Reporting

Descriptive reporting of pre-existing, synthetic docking-style scores.

**Status:** Educational portfolio demonstration · Synthetic example data · Not original publication code.

![Example output (synthetic data)](results/preview.png)

## What this project demonstrates

Validate tabular inputs, summarize scores by illustrative compound label and visualize score distributions.

## Run locally

Python 3.10+ is recommended. From the repository directory:

```bash
python -m pip install -r requirements.txt
python analyze.py
```

The default inputs are in `data/`; regenerated outputs are written to `results/`. Run `python analyze.py --help` for input and output options. The included outputs were generated from the supplied examples.

## Interpretation and limitations

This project does not perform docking, generate ligands, select a target, optimize binding, or establish affinity. Scores are entirely synthetic and are not experimental measurements.

## Provenance

The example data are synthetic and contain no patient data, biological sequences, or original experimental results. The code was prepared with AI assistance for portfolio development. It should be reviewed and understood by the portfolio owner before public release. For research use, validate against appropriate reference data and record software versions, parameters, and source provenance.
