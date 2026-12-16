#!/usr/bin/env bash
# Reproduce the analyses. Run from the repository root:  bash run_all.sh [fast|bounds|sequential|all]
#   fast        steps 1-5 (cone model, rho, null-space contrast, observers, primaries sweep) + tests   ~1 min
#   bounds      information-gap diagnostics (carrier-size curve, calibration-precision curves)           ~15 min
#   sequential  sequential Bayesian test + bias analysis (APPENDS to data/results_step7/8.json)          about 1 hour
#   all         everything above, then figures and summary tables
set -euo pipefail
export PLANES=0,3,6,9,12 PEAKS=430,505,545,580,620     # stimulus planes (assumed M shifts, nm) and primary peak wavelengths (nm)
MODE=${1:-fast}; L=data/logs; mkdir -p $L

fast() {
  python tests/test_model.py                                   | tee $L/tests.txt
  python src/step1_rho.py                                       | tee $L/step1_rho_govardovskii.txt        # SUPERSEDED (placeholder templates)
  python src/step2_nullspace_contrast.py                        | tee $L/step2_nullspace_govardovskii.txt  # SUPERSEDED
  python src/step3_observers.py                                 | tee $L/step3_observers_placeholder.txt   # SUPERSEDED
  python src/step4_real_model.py                                | tee $L/step4_real_model.txt              # Stockman-Rider model + Asano SDs
  python src/step5_primaries_sweep.py                           | tee $L/step5_primaries_sweep.txt
}
bounds() {   # information-gap diagnostics (deterministic seeds)
  PLANES=0 python src/diag_identifiability.py 1.0               | tee $L/diag_nominal_plane_5primaries.txt      # nominal-silent plane only
  PEAKS=430,470,505,545,580,620,650 PLANES=0 python src/diag_identifiability.py 1.0 | tee $L/diag_nominal_plane_7primaries.txt
  COHORTS=variable,strong python src/diag_identifiability.py 1.0 | tee $L/diag_matchrange_variable_strong6.txt  # match-range planes 0..12 nm
  PLANES=0,3,6,9,12,15 COHORTS=carrier3,carrier9 python src/diag_identifiability.py 1.0   | tee $L/diag_carrier3_9.txt
  PLANES=0,3,6,9,12,15 COHORTS=carrier12,carrier15 python src/diag_identifiability.py 1.0 | tee $L/diag_carrier12_15.txt
  for d in 3 6 12; do python src/calib_test.py $d 3,1,0.5,0.2,0.1,0.05 8 | tee $L/calib_carrier${d}.txt; done
}
sequential() {   # args: COHORT F NOBS K SEED  (step7)  /  COHORT BIAS_NM FOP FPRE NOBS K SEED (step8). Seeds below are the ones used.
  python src/step7_sequential.py variable 0.2 60 800 2;   python src/step7_sequential.py variable 0.2 130 800 21; python src/step7_sequential.py variable 0.2 140 800 22
  python src/step7_sequential.py carrier6 0.2 30 800 3;   python src/step7_sequential.py carrier6 0.2 70 800 31
  python src/step7_sequential.py carrier12 0.2 30 800 4;  python src/step7_sequential.py carrier12 0.2 70 800 32
  python src/step7_sequential.py pooled 0.2 40 800 5;     python src/step7_sequential.py pooled 0.2 70 800 51
  python src/step7_sequential.py lowgain 0.2 30 800 6;    python src/step7_sequential.py lowgain 0.2 40 800 52
  python src/step7_sequential.py carrier6 0.5 30 800 7;   python src/step7_sequential.py carrier6 0.5 70 800 33
  python src/step7_sequential.py carrier6 1.0 30 800 8;   python src/step7_sequential.py carrier6 1.0 70 800 34
  python src/step7_sequential.py variable 0.5 130 800 41; python src/step7_sequential.py variable 1.0 130 800 42
  # step 8 (bias; adaptive only). NOTE: the +0.3, -0.3 and +0.75 nm carrier cells were originally run with an unrecorded random seed in 81-85.
  python src/step8_bias.py carrier6 0.3 0.2 0.2 40 800 81;  python src/step8_bias.py carrier6 -0.3 0.2 0.2 40 800 82; python src/step8_bias.py carrier6 0.75 0.2 0.2 40 800 83
  python src/step8_bias.py carrier6 -0.75 0.2 0.2 40 800 91; python src/step8_bias.py carrier6 1.5 0.2 0.2 40 800 92; python src/step8_bias.py carrier6 -1.5 0.2 0.2 40 800 93
  python src/step8_bias.py variable 1.5 0.2 0.2 40 800 101; python src/step8_bias.py variable -1.5 0.2 0.2 40 800 102; python src/step8_bias.py variable 3.0 0.2 0.2 40 800 103
  python src/step8_bias.py carrier6 0 0.2 1.0 40 800 111;  python src/step8_bias.py carrier6 0 1.0 0.2 40 800 112;     python src/step8_bias.py carrier6 3.0 0.2 0.2 40 800 113
}
roc() {   # ROC data (appends to data/results_step9_roc.json); args: COHORT F NOBS K SEED
  python src/step9_roc.py variable 0.2 140 800 901; python src/step9_roc.py variable 0.2 130 800 902; python src/step9_roc.py variable 0.2 60 800 903
  python src/step9_roc.py carrier6 0.2 100 800 911; python src/step9_roc.py carrier12 0.2 100 800 912; python src/step9_roc.py carrier6 0.5 60 800 913; python src/step9_roc.py variable 0.5 130 800 921
}
finish() { python src/summarize_results.py | tee $L/summary_tables.md; python src/make_figs_a.py; python src/make_fig6.py; python src/make_fig7.py; python src/make_fig8_9.py; }
case $MODE in fast) fast;; bounds) bounds;; sequential) sequential;; roc) roc;; all) fast; bounds; sequential; roc; finish;; *) echo "usage: $0 [fast|bounds|sequential|roc|all]";; esac
