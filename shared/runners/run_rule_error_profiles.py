"""Entry point for the national per-rule error profiles (issues #2 and #1 follow-up).

    python shared/runners/run_rule_error_profiles.py

Reads research/methods/anyerror_blended_holdout_2024/, reg_model_data.csv and
additional_data/qc_data/qc_pub_fy{2022,2023,2024}.sav; writes research/methods/rule_error_profiles/.
Mines nothing and changes no delivered list.
"""
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, REPO_ROOT)

from research.methods.rule_error_profiles import main  # noqa: E402

if __name__ == "__main__":
    if len(sys.argv) == 1:
        sys.argv += ["--stage", "3"]
    main()
