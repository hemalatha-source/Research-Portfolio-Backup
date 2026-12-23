# RNA-seq Bioinformatics | Exploratory Analysis

A count-matrix QC and exploratory expression analysis example.

**Status:** Educational portfolio demonstration · Synthetic example data · Not original publication code.

![Example output (synthetic data)](results/preview.png)

## What this project demonstrates

Library-size normalization (CPM), log transformation, sample PCA and descriptive group contrasts.

## Run locally

Python 3.10+ is recommended. From the repository directory:

```bash
python -m pip install -r requirements.txt
python analyze.py
```

The default inputs are in `data/`; regenerated outputs are written to `results/`. Run `python analyze.py --help` for input and output options. The included outputs were generated from the supplied examples.

## Interpretation and limitations

CPM and group-mean contrasts are exploratory, not a differential-expression significance test. No p-values, FDR or biological conclusions are produced. A real study needs a suitable count model, metadata, design and batch assessment.

## Provenance

The example data are synthetic and contain no patient data, biological sequences, or original experimental results. The code was prepared with AI assistance for portfolio development. It should be reviewed and understood by the portfolio owner before public release. For research use, validate against appropriate reference data and record software versions, parameters, and source provenance.
