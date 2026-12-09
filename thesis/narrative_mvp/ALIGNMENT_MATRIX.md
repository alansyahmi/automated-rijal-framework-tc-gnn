# FYP Evolution and Storyboard Alignment

This note compares the three supplied report documents with the current repository framing. It uses the FYP2 report's chapter sequence to order the presentation while keeping its earlier research framing separate from the current project goal.

## Evolution of the project

| Stage | Main objective and proposed work | What changed or carried forward |
|---|---|---|
| FYP1 proposal | Proposed a broad end-to-end system: Arabic narrator extraction, entity linking and knowledge graph construction, reliability scoring, and chain-level evaluation. It proposed a 0–1 reliability score, NER, graph methods, geospatial checks, and about 1,500 biographies plus 1,000 hadith chains. | Established the ambitious multi-modal direction and fixed thesis-title family. The scope included several separate research problems. |
| FYP1 revised edition | Retained the same three-part plan: map qualitative judgments to a 0–1 score, build a narrator relationship graph with GNN/geospatial analysis, and compare chain scores with published hadith grades. Its report structure remained Introduction → Literature Review → Methodology. | The supplied proposal and revised FYP1 remain close in objectives and structure; the revised document does not show a clear narrowing to score representation alone. |
| FYP2 report v5 | Presented a more developed experimental programme: text modelling, a controlled graph/multimodal comparison, and downstream chain validation. It reports zero-leakage and temporal-filtering controls, three ordinal tiers, text and graph cohorts, a 13-arm experiment, implementation details, results, and a seven-chapter report structure. Its title uses “Evaluative Stance Analysis” in place of FYP1's “Semantic Sentiment Analysis.” | The work moved from a proposed system toward multiple evaluated experiments, with stronger data controls and explicit results. Its central aim still extends beyond score representation into model prediction and chain evaluation. |
| Current repository and clarified goal | The repository pivoted toward *Taqrīb* targets aligned with *Taḥrīr*, a traceable layered scoring track, and a learned ESA/TC-GNN track. The student's clarified main goal is to represent traditional qualitative *ʿilm al-rijāl* labels as quantitative scores. | Keep score representation central. Treat learned prediction as supporting or exploratory unless it directly serves that goal. Resolve whether the current numeric values, qualifier weights, and layered design are adopted from prior work before presenting them as established methods. |

## Report structure adopted for the slides

The order below follows the main chapters of [FYP2 report v5](<../previous_reports/fyp2_report_v5.docx>). Front matter is omitted from the presentation.

| Slide | Report section | Presentation role |
|---|---|---|
| 1 | Title | Fixed thesis title and central question. |
| 2 | Chapter 1: Introduction | Problem, main objective, and scope. |
| 3 | Chapter 2: Literature Review | Brief domain context, relevant prior methods, adopted work, and a narrowly stated gap. |
| 4 | Chapter 3: Project Methodology | Sources, dataset construction, extraction, alignment, and quality checks. |
| 5 | Chapter 3: Project Methodology | Source-label representation and scoring transformation, with every step tied to prior work or clearly marked for resolution. |
| 6 | Chapters 4–5: Experimental Design and Implementation | Cohorts, controls, models, metrics, and only the implementation details needed to interpret results. |
| 7 | Chapter 6: Results and Analysis | Main score/data findings first; model results as supporting or exploratory. |
| 8 | Chapter 7: Conclusion | Objective completion, contribution, limitations, and next steps. |

## Current narrative fit and open issues

| Narrative point | Evidence in the repository | Current fit | Follow-up |
|---|---|---|---|
| Main goal is quantitative representation of qualitative narrator grades. | User's clarified project goal; [DEC-004/005 and DEC-011](../../governance/DECISION_LOG.md). | This is the intended narrative. Some existing protocol language still gives editorial-shift prediction a central role. | Revise the protocol and slide narrative so score representation leads; keep model work only where it supports the goal. |
| Numeric mapping is established prior work. | [`common/rank_scale.py`](../../common/rank_scale.py) and [DEC-009](../../governance/DECISION_LOG.md) document `hukm_v1` values selected for this project and rationale anchored to source interpretation. | Not established as written. The order/labels are source-based, while specific intermediate values and qualifier weights are project choices unless an exact prior precedent is cited. | Trace each transformation to a published source; if unsupported, discuss adopting a published mapping or using source ordinal ranks directly with the supervisor. |
| Records preserve their source evidence and alignment decisions. | [Bilgin-grounded targets report](../../data/2_interim/rijal_fyp_modelling_pipeline/bilgin_grounded_targets_v2_2026-11-20/BILGIN_GROUNDED_TARGETS_REPORT_V2.md), [alignment report](../../data/2_interim/rijal_fyp_modelling_pipeline/tahrir_taqrib_alignment_v1_2026-11-20/TAHRIR_TAQRIB_ALIGNMENT_REPORT_V1.md). | Supported for the current data products. | Show source, extraction/alignment, and uncertainty flags succinctly. |
| Earlier extraction involved iterative rule refinement and human review. | [Pipeline TODO](../../data/2_interim/rijal_fyp_modelling_pipeline/TODO.md) records 1,211 entries without exact inventory hits and 148 suggested candidate strings for human review. | Supported when described as human-in-the-loop candidate discovery; the suggested phrases were not automatically accepted labels. | Keep this process distinct from final v2 target construction. |
| The model track is the primary contribution. | [Repository README](../../README.md), stage reports, and [DEC-011](../../governance/DECISION_LOG.md). | Mixed: model experiments exist, but the user's clarified goal is score representation, and existing test results are exploratory under that framing. | Present models as an extension only if their role in representing or estimating source grades is made explicit. |
| External scholarly comparison validates the scoring scale. | [Overlap-controlled *al-Kāshif* results](../../results/layered_experiments_v3_2026-11-21/LAYERED_EXPERIMENTS_REPORT_V3.md). | Too strong. Results are mixed and agreement is a comparison, not ground truth. | Describe exactly what the comparison checks and its limitations. |

## Sources reviewed

- [FYP Project 1 Proposal](<../previous_reports/FYP Project 1 Proposal.docx>)
- [FYP Project 1 Revised Edition](<../previous_reports/FYP Project 1 Revised Edition.docx>)
- [FYP2 report v5](<../previous_reports/fyp2_report_v5.docx>)
- Current repository decisions, source reports, and score implementation linked above.
