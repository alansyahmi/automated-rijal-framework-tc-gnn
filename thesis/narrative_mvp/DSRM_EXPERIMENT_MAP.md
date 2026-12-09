# DSRM and the Current Experiment Set

## What DSRM contributes

The previous FYP reports identify Design Science Research Methodology (DSRM) as the overall methodology. Peffers et al. describe six activities: identify and motivate a problem; define solution objectives; design and develop an artefact; demonstrate it; evaluate it; and communicate the work ([Peffers et al., 2007](https://doi.org/10.2753/MIS0742-1222240302)).

DSRM is the **outer research process**. It does not itself prescribe a train/test split, model family, metric, or ablation. Those details belong to the empirical evaluation carried out within the DSRM evaluation activity. For this project, the most accurate wording is: **DSRM frames the design and evaluation of the computational artefact; controlled comparative experiments evaluate particular parts of it.**

## Map the six DSRM activities to this project

| DSRM activity | Meaning here | Current material | Alignment with the clarified goal |
|---|---|---|---|
| 1. Problem identification and motivation | Traditional narrator grades are qualitative source labels; the project needs a traceable way to represent them computationally. | Thesis problem framing; the student's clarification that the aim is to represent existing *ʿilm al-rijāl* labels quantitatively. | Make this the central problem. Avoid framing the thesis as producing new narrator verdicts. |
| 2. Define solution objectives | State what the representation pipeline must do: apply a cited source taxonomy or mapping, preserve provenance and uncertainty, and avoid silently filling abstentions. | The current protocol's proposed PO1–PO3 are marked as awaiting supervisor approval. Its focus still includes predicting *Taḥrīr* revisions. | Reword objectives around representing and auditing grades. Any exact score table needs an identified prior source or explicit supervisor agreement. |
| 3. Design and develop | Assemble the data and implement the transformations and any computational extensions. | *Taqrīb*/*Taḥrīr* alignment; Bilgin-grounded 12-rank labels; Track R `B → B+E₁ → B+E₁+E₂`; Stage 2 ESA and Stage 3 TC-GNN in Track L. | The 12-rank source mapping and *Taḥrīr* verdicts are source-grounded. The specific `hukm_v1` intermediate values, E₁ weights, and layer arrangement include project design choices that need prior-work support or supervisor approval. |
| 4. Demonstrate | Apply the artefact in its intended setting and show the records it produces. | Apply the data and scoring pipeline across the 8,827 *Taqrīb* entries; align 8,823 entries with *Taḥrīr*; retain abstained, missing, and suspect cases as explicit statuses. | Directly demonstrates the proposed representation pipeline. Counts show coverage; they do not establish that a numeric spacing is uniquely correct. |
| 5. Evaluate | Check whether the artefact meets its stated objectives using suitable comparisons, controls, and measures. | The current evaluation suite below includes layer comparisons, sensitivity checks, *al-Kāshif* comparison, text-model benchmarks, and graph ablations. | Keep representation checks central. Treat text/GNN prediction as a separate extension because the current target is primarily *Taḥrīr* ranks and revisions. Existing test results have already been inspected, so under a reframed objective they are exploratory. |
| 6. Communicate | Report the artefact, evidence, decisions, and limitations so the work can be reviewed and reproduced. | FYP2 report sequence and the eight-slide storyboard. | Follow the FYP2 chapter order; state clearly which rules came from sources and which are implementation choices. |

## Place the existing experiments inside DSRM evaluation

| Existing experiment or check | What it currently tests | Role in DSRM evaluation | Fit to the clarified main goal |
|---|---|---|---|
| Track R `B` baseline and Exp A baselines | Describes or predicts the source rank and compares it with simple majority and lookup-table baselines. | Establishes a reference point for later comparisons. | The deterministic mapping is core. Predictive comparison is secondary; it does not by itself validate the score scale. |
| Track R `B+E₁` and E₁ sensitivity (`default`, `halved`, `doubled`, `off`) | Measures the effects of context qualifiers and how the output changes under alternative project weights. | Sensitivity analysis of the designed artefact. | Useful only if E₁ is retained and its rule is justified. Sensitivity shows dependence on the chosen weights; it does not show the weights are historically prescribed. |
| Track R `B+E₁+E₂` / Exp C | Adds *Taḥrīr* editorial evidence and compares *Taqrīb* and *Taḥrīr* representations with an overlap-controlled *al-Kāshif* subset. | Source-based demonstration and external agreement check. | Relevant supporting evidence. Report it as agreement with another scholarly source, not proof of a uniquely correct scale or ground truth. |
| Exp B / Stage 2 ESA model ladder | Compares identity, metadata, TF-IDF, generic-sentiment, and AraBERT models for predicting *Taḥrīb* rank and upgrade/unchanged/downgrade outcomes. | Evaluates the text-estimation extension. | Does not directly test whether qualitative labels were represented faithfully. Keep secondary unless prediction of missing grades is made an explicit objective. |
| Exp D / Stage 3 graph ablations | Compares text-only, graph-feature, and GNN variants for predicting the same source ranks/revisions; checks graph ablations and heterophily. | Evaluates the graph-estimation extension. | Also secondary to the clarified goal. It answers whether graph information helps predict the target, not whether the score conversion is valid. |
| Data provenance, alignment, missingness, and rule audits | Checks source coverage, matching, uncertainty flags, and retention of evidence. | Evaluation of the artefact's data and implementation quality. | Directly relevant and suitable for the core narrative. |

## Existing controls and measures

The current model experiments use disjoint `70/15/15` train/validation/test partitions stratified by *Taḥrīr* rank and shift, with seed 42. Stage 2 creates five-fold out-of-fold features for the Stage 3 handoff; Stage 3 uses five seeds. The protocol calls for baselines, modality ablations, leakage controls, per-class reporting, and documented seeds. Rank prediction is summarized with rank MAE/QWK and tier metrics; revision prediction uses shift Macro-F1. The external *al-Kāshif* check uses a paired, overlap-controlled subset and agreement measures.

These are the **experimental controls and measurements nested within DSRM's evaluation step**. They are established empirical ML practices recorded in the current protocol; DSRM does not supply them as a fixed recipe.

## Recommended interpretation for the thesis and slides

Describe the methodology in two levels:

1. **Overall methodology:** DSRM, because the project builds/applies a computational artefact and evaluates it in its intended data setting.
2. **Evaluation design:** a controlled comparative evaluation with deterministic rule checks, sensitivity analysis, an external source comparison, and separate text/graph prediction experiments.

For the clarified thesis goal, make data fidelity and source-traceable representation the primary evaluation. Keep ESA and TC-GNN as a separate estimation extension. Do not use their prediction scores as evidence that the numeric mapping itself is correct. Before presenting the current `hukm_v1` table or E₁ weights as adopted methods, identify a prior source for the exact choices or record the decision as a project adaptation requiring supervisor review.

The current saved test results have already been inspected. Reframing them under this goal does not make them a fresh confirmatory test; describe the existing model comparisons as exploratory unless an untouched evaluation cohort is available.

## Source documents

- [Current research protocol](../../research_protocol/RESEARCH_PROTOCOL.md)
- [Current implementation plan](../../research_protocol/IMPLEMENTATION_PLAN_LAYERED_SCORE_V3.md)
- [Stage 1 and Stage 2 methodology](../../notes/STAGE1_AND_STAGE2_METHODOLOGY.md)
- [Stage 3 methodology](../../notes/STAGE3_TC_GNN_METHODOLOGY.md)
- [Experiments A–D report](../../results/layered_experiments_v3_2026-11-21/LAYERED_EXPERIMENTS_REPORT_V3.md)
