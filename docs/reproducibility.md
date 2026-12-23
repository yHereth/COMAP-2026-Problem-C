# Reproducibility and archive notes

## What was reorganized

- Original report files, source data, spreadsheets, figures and result tables were retained byte-for-byte with clearer paths.
- The primary EM notebook was renamed, its data input was redirected to the recovered CSV, its output paths were moved to ignored `runs/em/`, and interactive-only `View()` calls were guarded. An R launcher and dependency installer were added.
- The inverse-optimization notebook was renamed and its input path and `View()` calls were updated. It is an alternative analysis, not a dependency of the main model.
- Earlier experiments were deliberately kept together in `analysis/experimental/`. They contain unfinished code and references to missing historical inputs (including `Problem C.csv`, `problem_c_team_week.csv`, `mmc2.csv`, and `mmc4.csv`). They are **not** executed by the launcher.
- Exact duplicate prediction CSVs and nested copies of the EM metrics archive were omitted. The hidden autosave, zero-byte report, blank template, unrelated coursework/article and undocumented frame-coordinate data were excluded from the upload package. They remain in the original user-supplied zip. See [file_inventory.csv](file_inventory.csv) for the complete mapping, including exclusions.
- The report's PDF and editable DOCX copy are both supplied artifacts; the editable copy has not been assumed to match the PDF page-for-page.

## Verification performed

`python scripts/validate_repository.py` checks the original raw and processed row counts; active contestant-week keys and shared fields against both saved prediction files; the conversion from shares to points; normalization of the 335 active weekly distributions per model; and the presence of all 34 season plots.

The available environment did not contain R, so the R dependency installer and model launcher were not executed. The saved model metrics and outputs were not regenerated or independently confirmed. Package versions from the original run were not supplied, so the installer lists required libraries without claiming a locked environment.

## Scientific caveats

- Actual eliminations are used when estimating latent fan support. High historical agreement is therefore not evidence of independent prediction or uniquely identified real fan votes.
- The recovered input stores `JS_weekly_percentage_points` on the 0–1 scale. The main source code adds this to fan points on a 0–100 scale in the score-based combination. This potential unit mismatch should be reviewed before presenting conclusions as a balanced percentage-point model. The original modeling equations were deliberately **not** silently changed, to preserve provenance.
- The main notebook has separate evaluations with different handling of multi-elimination weeks; compare like-defined metrics when reporting model performance. The README table uses the original `summary_metrics.csv` specifically.
- The original report references generalized linear modeling of contestant characteristics, but a separate complete GLM analysis script and its outputs were not found in the supplied archive.
- The experimental code may contain inconsistent input names and assumptions; its historical contents were not repaired or verified.

## Before a public GitHub release

1. Check that all team members agree to publish the project and that the author attribution is appropriate.
2. Review the source dataset and problem statement redistribution permissions; replace them with source links and download instructions if required.
3. Review the original PDF, DOCX and planning files for any information you do not want publicly visible.
4. Rerun the analysis on your computer, inspect errors and compare the results with the archived outputs. Address the score-scale issue in a separately documented change.
5. Add a license only after authorization from the relevant rights holders; none is included by default.
