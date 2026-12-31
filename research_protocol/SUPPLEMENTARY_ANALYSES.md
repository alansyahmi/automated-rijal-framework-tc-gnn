# Supplementary analyses

The submission preserves the scripts in their original directories so relative imports and data paths continue to work. Use the submission tag to retrieve these versions.

| Analysis | Source and evidence |
| --- | --- |
| Paired bootstrap and subgroup comparisons | [Stage 3 runner](../experiments/run_stage3_tc_gnn_benchmarks_v3.py), function `paired_bootstrap_vs_ref`. The [saved comparisons](../results/max_defence/stage3/STAGE3_SUBGROUP_AND_SIGNIFICANCE_V3.csv) use the frozen runner’s 2,000 resamples. |
| Name removal and first-grade cases | [Stage 2 runner](../experiments/run_stage2_esa_benchmarks_v3.py) and [first-grade results](../results/max_defence/stage2/STAGE2_ABSTAINED_FIRST_GRADE_SLICE_V3.csv) |
| Qualification sensitivity | [Configuration audit](../experiments/audit_max_defence_e1.py) and [comparison results](../results/max_defence_e1_audit/audit.json) |
| Exploratory rank spacing | [Rank-gap feasibility](../experiments/run_po1_rank_gap_feasibility.py) and [Wasserstein analysis](../experiments/run_po1_wasserstein.py) |

The exploratory analyses do not change Configuration D or provide independent validation.
