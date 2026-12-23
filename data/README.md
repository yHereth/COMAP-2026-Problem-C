# Data provenance

| Path | Description |
| --- | --- |
| `raw/2026_MCM_Problem_C_Data.csv` | Original 421-row, 53-column contest dataset, one contestant-season per row with scores for each judge and week. |
| `source_spreadsheets/mmc5_version_0.ods` | Original processed spreadsheet snapshot without the row identifier. |
| `source_spreadsheets/mmc5_version_1.ods` | Original processed spreadsheet snapshot with row identifiers. |
| `processed/mmc5.csv` | Restored input for the two main R notebooks, exported from version 1 (4,631 rows, 21 columns). The blank row-ID header was named `X`; numeric values use the spreadsheet's stored precision. |

Version 1 was selected because it contains the row identifier present in the saved EM predictions. Both spreadsheet versions have the same set of contestant-week keys. For the 2,777 active rows, all shared columns in version 1 match the archived EM score and rank prediction tables (numeric comparisons use tolerance). The source spreadsheet snapshots have been retained unchanged. The original wide-to-long transformation is not fully reproducible from the supplied notebooks alone; `processed/mmc5.csv` is therefore the starting point for the primary model.

## Key fields in the processed dataset

| Field(s) | Meaning |
| --- | --- |
| `X` | Original row identifier (not a predictor of interest). |
| `season`, `week_number`, `celebrity_name` | Together identify a contestant-week observation. |
| `ballroom_partner`, `celebrity_industry`, `celebrity_homestate`, `celebrity_homecountry_region`, `celebrity_age_during_season` | Contestant and partner attributes. |
| `week_eliminated`, `season_duration`, `final_placement` | Competition outcome and timing fields. |
| `method_used` | Recorded voting-mechanism metadata (some missing). |
| `JS_weekly_sum_score` | Weekly total judges' score. |
| `JS_weekly_percentage_points` | Judges' weekly score share, stored as a fraction (approximately 0–1), despite the column name. |
| `JS_weekly_rank` | Judges' weekly ranking (lower positive rank is better). |
| `team_was_elim_this_week` | Observed elimination indicator. |
| `JS_rank_elim_pred`, `JS_prct_elim_pred` | Judges-only predicted elimination flags for rank and percentage. |
| `prct_pred_correct_week`, `rank_pred_correct_week` | Derived weekly prediction correctness flags. |

The EM notebook selects active observations where both the judge score share and rank are positive. Its saved predictions add `fan_share` (fraction), `fan_points` (share times 100), `em_loglik` and `em_converged`. Fan shares are inferred, not observed. The older experimental fan-score table has its own schema and should not be treated as an EM prediction file.

The problem statement and raw data are supplied COMAP materials. Confirm the applicable redistribution terms before publishing the files.
