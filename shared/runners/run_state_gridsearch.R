# Non-interactive runner for state_threshold_gridsearch_v2.R
reg_model_data <- readRDS("additional_data/reg_model_data.rds")
cat(sprintf("reg_model_data loaded: %d rows, %d cols\n",
            nrow(reg_model_data), ncol(reg_model_data)))
source("research/state_threshold_gridsearch_v2.R", echo = FALSE)
cat("\n=== state grid search complete ===\n")
