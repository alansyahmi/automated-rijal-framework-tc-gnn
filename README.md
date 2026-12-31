# A Multimodal Framework for Quantifying Narrator Reliability Assessments in ʿIlm ar-Rijāl Using Evaluative Stance Analysis and Graph Neural Networks

The study asks how to preserve scholarly assessments numerically, how well Arabic descriptions predict reassessment, and whether teacher–student links improve those predictions.

| Stage | Objective and implementation | Result |
| --- | --- | --- |
| 1. Numerical quantification | Preserve the order of twelve original and mapped reference ranks. Configuration D assigns each available rank an index of 100 × (12 − rank) / 11 and retains qualifications separately. | 8,827 records, 7,262 assigned original ranks and 7,210 usable pairs |
| 2. Evaluative stance analysis | Compare AraBERT with metadata and lexical baselines for predicting reference rank and direction of change. Generate training features in five folds. | Shift macro-F1 reached 72.62% for AraBERT and 71.66% for the metadata random forest. |
| 3. TC-GNN | Test whether directional attention adds predictive information. The primary model combines all 56 exported features with metadata and structural summaries across 37,364 retained links. | Across five seeds, shift macro-F1 averaged 72.04% for TC-GNN and 72.29% for the structural MLP. Message passing showed no consistent gain. |

The supervised cohort comprises 5,046 training, 1,086 validation and 1,077 test records. The test split had already been inspected. Held-out folds informed checkpoint selection, and the graph includes test nodes during training. These conditions limit claims of independence and generalisation. The index assumes equal intervals. Predictions estimate the selected reference and cannot establish historical reliability or authenticate hadith.

## Sources and access

Original grades and biographies come from Ibn Ḥajar’s *Taqrīb at-Tahdhīb* (3076). Mapped reassessments come from *Taḥrīr Taqrīb at-Tahdhīb* (8246). Transmission links draw on Sanadset and Bukhari records. See the [input manifest](results/max_defence_e1_audit/D/MANIFEST.json), [data policy](data/README.md) and [protocol](research_protocol/MAX_DEFENCE_PROTOCOL.md). Keep missing and suspect references distinct from predictions. Check each provider’s permissions before redistributing texts, corpora or model weights. Obtain any missing inputs from authorised sources.

## Verify the saved evidence

From the repository root, use Python 3.11 and a fresh output directory. The summary script checks the existing dataset, manifests and selected output hashes. It does not train models.

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-cpu.txt
python experiments/run_max_defence_summary.py --dataset-only
run=$(mktemp -d)
python experiments/run_max_defence_summary.py --out "$run/CORE_SUMMARY.json"
~~~

## Reproduce the learned stages

Use the same shell. The first run may download pretrained models from Hugging Face. Dependencies specify minimum versions. Hardware and library differences can affect results.

~~~bash
python experiments/run_stage2_esa_benchmarks_v3.py --max-defence --device cpu --allow-hf-download --out-dir "$run/stage2"
python experiments/run_stage3_tc_gnn_benchmarks_v3.py --max-defence --device cpu --stage2-dir "$run/stage2" --out-dir "$run/stage3"
python experiments/run_max_defence_summary.py --stage2-dir "$run/stage2" --stage3-dir "$run/stage3" --out "$run/retrained.json"
~~~

## Submission and archive

The submission is tagged `v1.0.0`. The [December freeze](results/MAX_DEFENCE_FREEZE_2026_12_18.md) is tagged `frozen-max-defence-2026-12-18` at `f5ea7217d`. The [evidence snapshot](https://github.com/alansyahmi/automated-rijal-framework-tc-gnn/tree/902a4db) contains the [saved summary](results/max_defence/CORE_SUMMARY.json). The experimental history remains on `max-defence`. Earlier work is preserved on `archive/pre-final-main` and `docs/supervisor-review`.

See the [supplementary analysis archive](research_protocol/SUPPLEMENTARY_ANALYSES.md) for statistical scripts and outputs.
