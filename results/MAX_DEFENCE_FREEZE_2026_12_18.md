# Max-Defence freeze record

Date 2026-12-18

## Decision

Freeze the current research implementation and evidence for thesis writing and defence preparation. The three objectives in MAX_DEFENCE_PROTOCOL.md have technical evidence for their stated evaluation questions. Supervisor confirmation of the revised objectives and final thesis formatting remain outstanding.

## PO1 — Quantification

The canonical configuration D maps the 12 ordinal ranks using S(r) = 100(12-r)/11. Source text, rank, provenance and status are retained in the source and audit outputs. The 8,827 records include 7,210 valid paired rank comparisons across splits. The scale assumes equal intervals for modelling. It does not establish measured distances in reliability. E1 numeric adjustments are off.

## PO2 — Evaluative stance analysis

The clean cohort contains 5,046 training, 1,086 validation and 1,077 test records. On the previously inspected test split, AraBERT M3b achieved shift macro F1 72.62% and rank MAE 0.6597. Metadata random forest achieved 71.66% shift F1 and TF-IDF HistGBDT 69.17%. The gain over metadata is modest. Name removal and the first-grade slice remain supplementary analyses.

## PO3 — Transmission graph

The chronology-pruned graph retained 37,364 of 42,011 links. The primary directed TC-GNN averaged 72.04% shift macro F1 over five seeds, with rank MAE 0.6768. AraBERT achieved 72.62% and 0.6597. The ensemble comparison found no clear shift F1 gain, with a 95% interval for the difference of -2.29 to +1.37 percentage points. The structural MLP averaged 72.29% shift F1 and 0.6552 rank MAE. Graph message passing showed no consistent advantage.

## Exploratory validation diagnostics

On 343 records marked observed_dissent, upgrade recall was 61.90% for AraBERT and 60.71% for TC-GNN. On 65 such records with a maqbul target span, recall was 47.69% and 43.08%, respectively. The 73 validation records assigned rank 7 by the uncommented maqbul rule form a separate group. These subgroup analyses were selected after inspecting results and support discussion of limitations.

## Limitations

- The test split had been inspected before the latest runs. Results provide evidence from a fixed split, with limited independence for further tuning.
- Source alignment, grade mapping and conditional classifications can introduce errors. Some reference grades follow explicit mapping rules.
- Missing and suspect labels restrict coverage. The first-grade slice has limited predictive performance.
- Scores represent an ordinal index or predicted rank mapped to a scale. Independent scholarly validation would be needed to interpret fine decimal differences as differences in actual reliability.
- The study covers Taqrib and Tahrir. External generalisation, absolute narrator reliability and hadith authenticity remain unvalidated.
- Chronological plausibility does not establish a historical transmission relationship. No consistent incremental graph benefit was demonstrated.
- Revised objectives remain subject to supervisor confirmation.

## Evidence

See [protocol](../research_protocol/MAX_DEFENCE_PROTOCOL.md), [core summary](max_defence/CORE_SUMMARY.json), [ESA report](max_defence/stage2/STAGE2_RESULTS_SUMMARY_V3.md), [GNN report](max_defence/stage3/STAGE3_RESULTS_SUMMARY_V3.md) and [canonical manifest](max_defence_e1_audit/D/MANIFEST.json).

The freeze preserves the existing model configuration and outputs. Future experiments should be recorded separately from this evidence snapshot.

## Writing guide

Use the [locked research narrative](../research_protocol/RESEARCH_NARRATIVE.md) for the thesis, poster and defence.
