# Protein Structure Modeling | Comparative Evaluation

A coordinate-based comparison of illustrative structural models.

**Status:** Educational portfolio demonstration · Synthetic example data · Not original publication code.

![Example output (synthetic data)](results/preview.png)

## What this project demonstrates

Rigid-body alignment using the Kabsch algorithm; matched-point RMSD and per-point displacement.

## Run locally

Python 3.10+ is recommended. From the repository directory:

```bash
python -m pip install -r requirements.txt
python analyze.py
```

The default inputs are in `data/`; regenerated outputs are written to `results/`. Run `python analyze.py --help` for input and output options. The included outputs were generated from the supplied examples.

## Interpretation and limitations

This is a geometry evaluation example, not a protein structure prediction engine. The point sets are synthetic, not real atomic structures. Correspondence is supplied rather than inferred.

## Provenance

The example data are synthetic and contain no patient data, biological sequences, or original experimental results. The code was prepared with AI assistance for portfolio development. It should be reviewed and understood by the portfolio owner before public release. For research use, validate against appropriate reference data and record software versions, parameters, and source provenance.

## Related publication

[Mani et al., Bioengineering (2023), PMID 37760106](https://pubmed.ncbi.nlm.nih.gov/37760106/). This example is independent of the published analysis.
