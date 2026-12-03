# Licensing

This repository is **dual-licensed**. The license depends on which part you use.

## Summary

| Path | What it is | License |
|---|---|---|
| `src/` | the two engines | **MIT** |
| `tools/` | traceability and English-only gates | **MIT** |
| `paper/paper_5.tex`, `paper/paper_5.pdf` | the manuscript | **CC BY 4.0** |
| `paper/figs/` | figures (pgfplots sources and PDFs) | **CC BY 4.0** |
| `logs/` | run logs | **CC BY 4.0** |
| `README.md`, `REPRODUCE.md`, `RELEASE_NOTES.md`, `docs/` | documentation | **CC BY 4.0** |

- Full MIT text: [`LICENSE`](LICENSE)
- Full CC BY 4.0 legal code: [`LICENSE-CC-BY-4.0.txt`](LICENSE-CC-BY-4.0.txt)

## Why this split

Software under MIT is the norm in this field and keeps the reproducibility artifact practical.
The manuscript and the logs are the scientific claim itself, so they carry the attribution
requirement of CC BY 4.0. `tools/verify_paper5_numbers.py` is covered by MIT because it is
software infrastructure rather than a result.

In short: the code should be usable and forkable without friction, while the written argument
and the numbers it rests on should carry attribution.
