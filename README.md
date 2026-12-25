# 2026 MCM Problem C — Data With the Stars

An R-based mathematical modeling project for the 2026 Mathematical Contest in Modeling (MCM), Problem C, by Team 2629894. The project estimates unobserved audience vote shares in *Dancing with the Stars* and examines how rank-based and percentage-based voting systems affect weekly elimination outcomes. I lead the team to answer the first tasks: estimating fan votes and analysis of two methods. My team won an Honorable mention and was ranked 7th out of the the 72 teams from United States competing in 2026 for problem C, and in the top 30% of the teams globally. [View certificate](results/Competition%20Results/2629894-honorable-mention.pdf)


**[Read the competition report](report/COMAP_2026_Problem_C_Report.pdf)** · [Problem statement](docs/competition/2026_MCM_Problem_C.pdf) · [Data notes](data/README.md) · [Reproducibility notes](docs/reproducibility.md) · [Official Results](https://www.contest.comap.com/undergraduate/contests/mcm/contests/2026/results/2026_MCM_Problem_C_Results.pdf)

## Research objectives

- Infer weekly fan support from observed judges' scores, rankings, and eliminations.
- Compare rank-based and percentage-based voting mechanisms across 34 seasons.
- Measure elimination consistency and uncertainty using likelihood, entropy, calibration, and prediction metrics.
- Explore alternative scoring rules and the relationship between contestant characteristics, judges' scores, and inferred fan support.

## Methods

The main R Markdown notebook implements an EM-style estimation procedure in which weekly fan votes are latent shares on the probability simplex. It fits two separate elimination models: a score-based model using combined judge and estimated fan points, and a rank-based model using combined rankings. The notebook also contains model diagnostics, a sensitivity sweep, voting-rule comparisons, and season-by-season judges' rank visualizations. An alternative inverse-optimization notebook and earlier experiments are kept for reference.

## Saved results

The following values are from the team's original [saved summary-metrics table](results/em_metrics/summary_metrics.csv), not from a new model run.

| Model | Elimination weeks scored | Top-1 agreement | Mean recall at k | Mean Brier score |
| --- | ---: | ---: | ---: | ---: |
| Score-based | 260 | 100.00% | 100.00% | 0.01889 |
| Rank-based | 260 | 98.85% | 98.65% | 0.01848 |

These are **in-sample consistency measures**: the estimation procedure uses actual historical eliminations. They are not evidence of out-of-sample predictive accuracy or recovery of actual fan vote counts. The real vote totals are unavailable.

### Example visualization

![Judges' ranking trajectories for season 1](figures/season_rank/season_1_rank.png)

[See all 34 season figures](figures/season_rank/).

## Repository structure

```text
.
├── analysis/
│   ├── em_fan_vote_estimation.Rmd
│   ├── inverse_optimization.Rmd
│   └── experimental/
├── data/
│   ├── raw/                    # Supplied competition CSV
│   ├── processed/              # Recovered mmc5.csv modeling input
│   └── source_spreadsheets/     # Original ODS snapshots
├── docs/
│   ├── competition/           # Supplied problem statement
│   ├── planning/              # Original project planning notes
│   ├── file_inventory.csv      # Archive-to-repository map
│   └── reproducibility.md
├── figures/
│   └── season_rank/            # 34 original PNGs
├── report/                     # Original PDF and editable DOCX copy
├── results/
│   ├── Competition Results/   # Contest's results
│   ├── predictions/           # EM fan estimates
│   ├── weekly_diagnostics/
│   ├── em_metrics/
│   ├── voting_rule_comparison/
│   └── experimental/
├── scripts/
│   ├── install_dependencies.R
│   ├── run_em.R
│   └── validate_repository.py
├── .gitattributes
├── .gitignore
└── README.md
```

## Getting started

Install R (with `Rscript` on your PATH). Run the following commands in a terminal **from the repository root**. R packages are installed from CRAN.

```bash
Rscript scripts/install_dependencies.R
Rscript scripts/run_em.R
```

The launcher extracts the R chunks from the main notebook with `knitr` and executes them with the repository root as the working directory. New files go to `runs/em/`, which is ignored by Git. Original results remain intact. You can also open the notebooks in RStudio or VS Code; keep the working directory at the repository root. The notebooks were reorganized but have not been rerun in this packaging environment.

To check the included data and prediction artifacts without installing R, use Python 3 (standard library only):

```bash
python scripts/validate_repository.py
```

## Results and data

- [Primary model predictions](results/predictions/) — inferred weekly shares and points for 2,777 active contestant-week observations per model.
- [Weekly diagnostics](results/weekly_diagnostics/) — convergence, likelihood, elimination checks, and weekly performance.
- [EM metrics](results/em_metrics/) — aggregate, weekly, season-level, calibration, and sensitivity-sweep tables.
- [Voting-rule comparisons](results/voting_rule_comparison/) — per-week and per-season comparisons between percentage and rank rules.
- [Data provenance and column guide](data/README.md).
- [File inventory](docs/file_inventory.csv) — original archive names, destinations, duplicates, and exclusions.

## Limitations and publication

The repository preserves historical model results, rather than claiming a newly reproduced run. Important implementation and provenance caveats are documented in [reproducibility notes](docs/reproducibility.md). Some intermediate and GLM-specific analysis files referenced by the original work were not supplied.

The contest problem statement and dataset were supplied as part of the COMAP materials; their original ownership is unchanged. Verify permission to redistribute them and obtain team approval before making this repository public. No open-source license has been assumed or applied. The original report includes its AI-use disclosure; earlier AI-assisted experiments are labeled accordingly.

Competition: COMAP, 2026 MCM/ICM, Problem C, *Data With the Stars*. See [COMAP](https://www.comap.org/) and the report's references for attribution.
