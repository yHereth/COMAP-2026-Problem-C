# From the repository root: Rscript scripts/run_em.R
notebook <- "analysis/em_fan_vote_estimation.Rmd"
if (!file.exists(notebook) || !file.exists("data/processed/mmc5.csv")) {
  stop("Run this script from the root of the repository.")
}
required <- c("dplyr", "tidyr", "purrr", "ggplot2", "knitr")
missing <- required[!vapply(required, requireNamespace, logical(1), quietly = TRUE)]
if (length(missing)) {
  stop("Missing packages: ", paste(missing, collapse = ", "),
       ". First run Rscript scripts/install_dependencies.R")
}
script <- tempfile(fileext = ".R")
knitr::purl(notebook, output = script, documentation = 0, quiet = TRUE)
tryCatch(
  source(script, echo = FALSE, print.eval = TRUE),
  finally = unlink(script)
)
message("Run complete. New results are in runs/em/.")
