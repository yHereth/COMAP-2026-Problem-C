# Main EM and inverse-optimization notebooks + command-line launcher.
packages <- c("dplyr", "tidyr", "purrr", "ggplot2", "knitr")
missing <- packages[!vapply(packages, requireNamespace, logical(1), quietly = TRUE)]
if (length(missing)) install.packages(missing, repos = "https://cloud.r-project.org")
