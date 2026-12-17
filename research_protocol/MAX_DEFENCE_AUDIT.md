# Max-defence: preliminary methodological audit

Status: proposed scope, pending supervisor approval and executable verification. Preserve all historical results. No change to the controlling thesis title.

## Minimal research story
Represent Taqrib and Tahrir assessments as source-derived ordinal labels; evaluate text-based estimation of Tahrir editorial outcomes; investigate incremental value of chronology-pruned narrator graph information. DSRM is the overall artefact development methodology, not the experimental design. Representation is the central contribution; prediction is a supporting extension. No claim of absolute narrator reliability or hadith authentication.

## Decisions and dependencies
| Component | Proposed disposition | Evidence / dependency |
|---|---|---|
| Taqrib B and Tahrir E2 ranks | Core | Stage 2 loads rank_B and rank_E2; Stage 3 consumes Stage 2 OOF features. Preserve source provenance, missingness and conditional maqbul rules. |
| hukm_v1 numeric spacing | Secondary representation | common/rank_scale.py contains project-specific values and thresholds. Prefer ordinal rank as primary analytical target; do not claim cardinal reliability or a validated probability. Preserve existing numeric outputs for reproducibility. |
| E1 qualifiers | Supplementary, not yet removed from implementation | build_layered_scores_v3.py uses score_E1 in E2 agreement, dissent, missingness and other branches; some rank_E2 assignments depend on score_E1 presence. Do not disable without comparing ranks, statuses, cohorts, and features. |
| Al-Kashif | Outside core scope, archive exploratory comparison | Stage 2/3 inspected code has no direct Kashif references; run_layered_experiments_v3.py loads Kashif audit unconditionally and uses it in sensitivity and Exp C. Keep legacy runner intact; separate core reporting before removing any runtime dependency. Audit upstream data lineage. |
| ESA | Core supporting experiment | Retain M3b and OOF handoff; identity, train-fitted lookup and TF-IDF baselines; name-stripped analysis supplementary. Predict editorial outcome, not independently annotated critic stance. |
| TC-GNN | Core supporting experiment | Retain G0, G2b and predesignated G4a, chronology checks, five seeds, paired comparisons. No superiority requirement. |
| Other variants | Supplementary | Preserve complete results including unfavorable outcomes. |

## Proposed objective alignment
1. Construct and audit a source-traceable computational representation of narrator assessments.
2. Evaluate Arabic text models for estimating Tahrir editorial outcomes.
3. Investigate whether chronology-pruned graph message passing adds predictive value over text-only and structural-feature baselines.

These are proposed replacements, not approved objectives. RESEARCH_PROTOCOL.md section 5 explicitly records proposed PO3 Option A as requiring Al-Kashif and awaiting approval. Earlier PO3 involved chain-level evaluation. Confirm formal scope with supervisor before replacing either. ALIGNMENT_MATRIX.md and DSRM_EXPERIMENT_MAP.md identify quantitative representation as the clarified central goal.

## Evaluation
- Representation: coverage, source-to-rank fidelity, alignment, explicit uncertainty, rule audit; no circular E2-versus-E2 accuracy claim.
- Prediction: preserve existing clean split and report shift macro-F1, rank MAE and QWK; include class-level results and uncertainty. Keep original predesignated comparisons, do not select winners using inspected test scores.
- Graph: compare G4a against G0 and G2b; distinguish graph-feature effects from message passing. Existing results are mixed and already inspected, hence exploratory under reframed objectives.
- External generalisability remains unestablished in the narrowed core. Retain prior Kashif findings in research history, including mixed outcomes; do not imply they were never conducted.

## Acceptance gates before changing implementation
- [ ] Supervisor confirms objective and title alignment.
- [ ] Trace upstream data inputs and ensure Kashif does not enter core labels/features.
- [ ] Audit E1-off versus current outputs: rank_B, rank_E2, status_E2, IDs, split membership, feature hashes; rerun affected experiments if any change.
- [ ] Audit train-only fitting, duplicate narrator/source overlap, target text leakage, OOF cache provenance, and graph evaluation assumptions.
- [ ] Separate core report from legacy Kashif-dependent runner without deleting artifacts.
- [ ] Verify reproducibility and record environment, seeds, input/output hashes and commands.
- [ ] Update protocol and thesis only after scope and evidence gates.

## Audit basis and limits
Static inspection of relevant sections of thesis/narrative_mvp/ALIGNMENT_MATRIX.md, DSRM_EXPERIMENT_MAP.md, research_protocol/RESEARCH_PROTOCOL.md, experiments/run_stage2_esa_benchmarks_v3.py, run_stage3_tc_gnn_benchmarks_v3.py, run_layered_experiments_v3.py, dataset_discovery/target_feasibility/build_layered_scores_v3.py and common/rank_scale.py. No execution, full lineage audit, source verification or independent review of approved proposal performed. This document changes no code, data or experimental results.
