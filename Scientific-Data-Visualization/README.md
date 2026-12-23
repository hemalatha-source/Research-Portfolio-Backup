# Scientific Data Visualization | Reproducible Figures

A reusable example of replicate-aware descriptive figures.

**Status:** Educational portfolio demonstration · Synthetic example data · Not original publication code.

![Example output (synthetic data)](results/preview.png)

## What this project demonstrates

Show individual observations alongside group means and sample standard deviations; export PNG and vector SVG.

## Run locally

Python 3.10+ is recommended. From the repository directory:

```bash
python -m pip install -r requirements.txt
python analyze.py
```

The default inputs are in `data/`; regenerated outputs are written to `results/`. Run `python analyze.py --help` for input and output options. The included outputs were generated from the supplied examples.

## Interpretation and limitations

The values are synthetic arbitrary units. Error bars are sample standard deviations, not confidence intervals. No significance test is performed.

## Provenance

The example data are synthetic and contain no patient data, biological sequences, or original experimental results. The code was prepared with AI assistance for portfolio development. It should be reviewed and understood by the portfolio owner before public release. For research use, validate against appropriate reference data and record software versions, parameters, and source provenance.
