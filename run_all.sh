#!/usr/bin/env bash
# Projeyi ham veriden baştan üretir (reproducibility). Kullanım: bash run_all.sh
set -e
mkdir -p data/processed
python3 src/01_extract_cbp_pdf.py data/raw/cbp_monthly_fy2000_fy2020.pdf data/processed/tucson_monthly_fy2000_fy2020.csv
python3 src/02_clean_and_merge.py
python3 src/03_sensitivity_test.py
python3 src/04_principal_moments.py
python3 src/05_distribution_plots.py
python3 src/06_normalization_experiment.py
python3 src/07_categorical_encoding.py
python3 src/08_categorical_plots.py
python3 src/09_outlier_analysis.py
python3 src/10_outlier_impact.py
python3 src/11_feature_engineering.py
python3 src/12_pca_feature_selection.py
python3 src/13_causal_eda_plots.py
python3 src/14_hypothesis_tests_regression.py
python3 src/15_hotspot_forecast.py
python3 src/16_slide_figures.py
python3 src/17_linear_clt_randomness.py
python3 src/18_classification.py
python3 src/19_clustering.py
python3 src/20_slide_figures_ek.py
python3 src/21_context_figures.py
python3 src/22_missing_scaling_experiments.py
