# Narrative MVP — Storyboard Draft

**Purpose:** Test whether the FYP's main argument can be explained simply before making a polished deck or writing the full report.

**Fixed title:** *A Multi-Modal Framework for Quantifying Narrator Reliability in ʿIlm ar-Rijāl Using Evaluative Stance and Graph Neural Networks*

**Order:** Follow the main chapter sequence of `fyp2_report_v5.docx`: introduction, literature review, methodology, experimental design, implementation, results, and conclusion. The title slide comes first; report front matter is not reproduced as presentation slides.

**One-sentence story:** This project applies a data science workflow to structure and analyze source-based narrator grades, then explores computational estimation when direct source evidence is unavailable.

## Slide 1 — Title

**Takeaway:** An applied data science workflow can make source-based narrator grades structured, traceable, and computable.

**Show:** The fixed thesis title and a plain-language question: “How can source-based narrator grades be represented and analyzed as data?”

**Evidence:** Thesis title and the project pipeline.

## Slide 2 — Chapter 1: Introduction

**Takeaway:** The project focuses on representing existing scholarly grades as quantitative data while preserving their sources.

**Explain:** Give the problem, main objective, and scope in a few sentences. Define the source grades only enough for the audience to understand what the dataset contains. Rank 1 denotes Companion status rather than a reliability grade.

**Working RQ1:** How can narrator grades in *Taqrīb al-Tahdhīb* and editorial verdicts in *Taḥrīr Taqrīb al-Tahdhīb* be encoded as transparent, source-linked quantitative scores while preserving the original labels, qualifying context, and unresolved cases?

**Show:** One problem statement, the main objective, and a compact scope summary. Keep the traditional background brief.

**Evidence:** Current project framing and the source/target definitions in the repository.

## Slide 3 — Chapter 2: Literature Review

**Takeaway:** The project synthesizes existing work on the source grading scheme and computational representations, then applies it to its current data and goal.

**Explain:** Review only the prior work needed to justify the selected labels, score representation, and any text or graph model extension. State what is adopted from each source. Describe the research gap narrowly; do not claim that numeric narrator scoring has never been attempted.

**Show:** A small “prior work → adopted component → role here” diagram and one focused gap statement. Use a short domain note rather than a history of the traditional sciences.

**Evidence:** Cited prior studies and the specific method or taxonomy adopted from each.

## Slide 4 — Chapter 3: Project Methodology — Data

**Takeaway:** Data preparation turns records from the source works into a structured, traceable dataset.

**Framework:** Position the work under DSRM at a high level: problem → solution objectives → design/development → demonstration → evaluation → communication. The data pipeline belongs to design/development; applying it to the corpus is demonstration.

**Show:** A compact pipeline from source texts and datasets through extraction, cleaning, alignment, quality checks, and analysis. Current v2 counts: 8,827 narrator entries; 7,262 observed *Taqrīb* grades and 1,565 abstentions. Explain the domain in one sentence: the grades are ordered labels from established reference works.

**Include only if it helps explain data preparation:** Earlier extraction used iterative rule refinement and computer-assisted candidate discovery to narrow cases for human review. The 148 candidate phrase strings were suggestions, not automatically accepted labels. Keep that historical development separate from final v2 targets.

**Evidence:** [Bilgin-grounded targets report](../../data/2_interim/rijal_fyp_modelling_pipeline/bilgin_grounded_targets_v2_2026-11-20/BILGIN_GROUNDED_TARGETS_REPORT_V2.md), [alignment report](../../data/2_interim/rijal_fyp_modelling_pipeline/tahrir_taqrib_alignment_v1_2026-11-20/TAHRIR_TAQRIB_ALIGNMENT_REPORT_V1.md), and [master dataset report](../../data/2_interim/rijal_fyp_modelling_pipeline/taqrib_v2_master_dataset_2026-11-20/TAQRIB_V2_MASTER_REPORT.md).

## Slide 5 — Chapter 3: Project Methodology — Score Representation

**Takeaway:** Keep each source grade visible and traceable. Present its numeric value as a documented representation.

**Show:** A source-label-to-rank-to-score diagram and, if useful, one worked example. Keep Rank 1 separate as Companion status. Retain the original label, source, qualifying context, and unresolved status beside the numeric value. Keep the *Taqrīb* grade, qualifier information, and *Taḥrīr* verdict visible as separate layers.

**Limitation to state:** The current `hukm_v1` mapping is source-informed, but its exact numeric gaps have not been calibrated using independent data. Explain the 0–100 values as an operational score representation. Their distances have no independent calibration, and they do not estimate probabilities of reliability. Keep the source rank as the primary label. Treat the current E₁ weights and layered combination as project design choices unless exact prior support is cited.

**Evidence:** [`rank_scale.py`](../../common/rank_scale.py), [score decision log](../../governance/DECISION_LOG.md), [layered score report](../../data/2_interim/rijal_fyp_modelling_pipeline/layered_scores_v3_2026-11-21/LAYERED_SCORES_REPORT_V3.md), and the cited source record for the worked example.

## Slide 6 — Chapters 4–5: Experimental Design and Implementation

**Takeaway:** DSRM supplies the overall design-and-evaluation process; controlled comparisons, ablations, splits, and metrics are the empirical methods inside its evaluation stage.

**Show:** Only the design details needed to interpret the results: cohort and split, baselines, primary metrics, leakage controls, and a short implementation summary. Separate the deterministic representation checks from the text and graph prediction experiments. Present ESA and TC-GNN as extensions supporting computational estimation, not as proof that a numeric scale is valid. Put secondary model variants and engineering detail in backup slides.

**Evidence:** [DSRM and experiment map](DSRM_EXPERIMENT_MAP.md), the current research protocol, experiment configuration, and implementation records. The protocol's central editorial-shift framing still needs correction to match the student's stated goal.

## Slide 7 — Chapter 6: Results and Analysis

**Takeaway:** Report what the data and current evaluations show, with limits attached to each result.

**Show:** Lead with results about dataset coverage, traceability, and the score representation once its method is settled. The current layered report records 231 E₁ qualifier adjustments and 2,744 E₂ rank changes among eligible comparisons; 57 suspect alignments and 10 missing records are kept out of that comparison. These counts describe the current implementation and do not by themselves validate its weights.

If model results are included, label the already-inspected test results exploratory for the clarified framing. Current examples include Stage 2 AraBERT rank MAE `0.6597`, and graph rank MAE values `0.6558` for G2b and `0.6760` for G4a. Do not present these as a fresh confirmatory evaluation.

**Evidence:** [Layered score report](../../data/2_interim/rijal_fyp_modelling_pipeline/layered_scores_v3_2026-11-21/LAYERED_SCORES_REPORT_V3.md), [layered experiments report](../../results/layered_experiments_v3_2026-11-21/LAYERED_EXPERIMENTS_REPORT_V3.md), [Stage 2 results](../../results/stage2_esa_benchmarks_v3_2026-11-21/STAGE2_RESULTS_SUMMARY_V3.md), and [Stage 3 results](../../results/stage3_tc_gnn_benchmarks_v3_2026-11-21/STAGE3_RESULTS_SUMMARY_V3.md).

## Slide 8 — Chapter 7: Conclusion

**Takeaway:** The project applies data preparation, source alignment, label representation, and computational analysis to an established body of narrator grades.

**State clearly:** The source grades remain scholarly judgments. The numeric values represent an operational mapping whose category spacing has not been independently calibrated. Rank 1 remains Companion status. Model estimates remain marked as estimates, and agreement with *al-Kāshif* is not ground truth.

**Show:** Which objectives were completed, the most defensible result, the main limits, and next steps. List independent calibration of category spacing, with uncertainty checks, as future work. Keep the central conclusion tied to the stated goal of representing traditional qualitative grades quantitatively.

**Evidence:** Final project outputs and the limitations identified in the report.

## Story gaps to close before polishing

1. Align the final score presentation with the current `hukm_v1` implementation. Keep its uncalibrated spacing explicit, and cite support for any E₁ weights or layered combination presented as established methods.
2. Add the original Arabic evidence and full citation for the worked example.
3. Correct the current protocol wording, which still centers editorial-shift prediction.
4. Decide which ESA and GNN results are necessary to support the main goal and move other model details to supplementary slides.
5. Reconcile any supervisor-approved scope decisions not reflected in the supplied reports before finalizing the narrative.

**Future-work direction:** Use independent expert ratings or an appropriate ordinal measurement study to estimate category spacing and report its uncertainty. This study's numeric mapping remains a transparent operational representation.
