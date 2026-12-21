# Max-Defence research protocol

**Status:** Student-selected working scope, pending supervisor confirmation of revised objectives. Evidence snapshot: commit `902a4db`. This document supersedes the historical protocol for Max-Defence working deliverables only.

## Title
A Multimodal Framework for Quantifying Narrator Reliability Assessments in ʿIlm ar-Rijāl Using Evaluative Stance Analysis and Graph Neural Networks

## Objectives and questions

| Objective | Research question |
|---|---|
| PO1: To develop and evaluate a computational method for quantifying qualitative narrator reliability assessments while preserving their traditional ordinal hierarchy. | How can source-derived qualitative grades be represented consistently as numerical indices? |
| PO2: To evaluate the effectiveness of evaluative stance analysis in predicting scholarly narrator reliability reassessments. | Does Arabic contextual modelling improve prediction over identity, metadata and lexical baselines? |
| PO3: To investigate the contribution of text-classification-informed graph neural networks (TC-GNNs) incorporating chronological constraints to narrator reliability assessment prediction. | Does graph message passing add predictive value beyond text and simple structural features? |

TC-GNN retains the historical expansion **Text-Classification-informed Graph Neural Network**; chronology is an architectural constraint, not a new expansion of the acronym.

## Scope and artefact

Narrator-level study of Taqrib and Tahrir. Taqrib supplies original assessments, text and metadata; Tahrir supplies operationalised scholarly reference ranks. Teacher–student relations supply graph structure. Tahrir labels are supervision, not inference features. Predictions approximate the selected scholarly reference, not absolute historical reliability or hadith authenticity.

PO1 uses S(r) = (12-r)/11, also displayed as 100S. Rank 1 maps to 100 and rank 12 to 0. Equal intervals are an explicit modelling convention, not measured scholarly distances. Preserve source text, ordinal rank, provenance, missingness and conditional maqbul flags. E1 numerical adjustments are off; Al-Kashif and hukm_v1 remain historical supplementary experiments, not core requirements. Missing or suspect references are not observed labels. Five legacy baseline fallback scores are retained in the audited input for compatibility but omitted as reference scores in the Max-Defence prediction export.

## DSRM mapping

| Activity | Implementation |
|---|---|
| Problem identification | Heterogeneous qualitative assessments and uncertain value of contextual and relational features |
| Define objectives | PO1–PO3 above |
| Design and development | Source mapping, linear index, Arabic ESA dual-head model, chronology-aware graph models |
| Demonstration | Canonical 8,827-record dataset and model prediction exports |
| Evaluation | Integrity and coverage audits; comparative predictive experiments; graph ablations and uncertainty |
| Communication | Thesis, research poster, article summary and viva |

DSRM describes the research process; supervised benchmarking and ablation describe the experimental design.

## Evaluation and evidence

Canonical dataset: [Configuration D](../results/max_defence_e1_audit/D/MANIFEST.json), linear_v1, E1 off. The model input audit found all 45 compared checks equal between A and D. Fresh Max-Defence runs use the same canonical dataset hash and matching ESA feature hash.

PO1: 8,827 records; 7,262 Taqrib rank-score pairs; 7,468 Tahrir-layer pairs including suspect records. Valid paired rank comparisons across all splits: 7,210 (1,123 upgrades, 4,466 unchanged, 1,621 downgrades). These are descriptive, not predictive metrics. The clean model cohort is 7,209 (5,046 train, 1,086 validation, 1,077 test); first-grade slice N=211 is separate. Do not equate descriptive and model cohorts without a row-level reconciliation.

PO2: primary endpoint three-class shift macro F1; secondary rank MAE, quadratic weighted kappa and three-tier macro F1. Identity M0 shift F1 .2550; metadata RF .7166; TF-IDF HistGBDT .6917; generic sentiment .6963; AraBERT M3b .7262, rank MAE .6597. Name-stripped M3c rank MAE .6485, shift F1 .7183. Textual contribution over strongest metadata baseline is modest; name stripping does not prove absence of memorisation. Five-fold OOF training features feed Stage 3. First-grade slice M3c exact accuracy .1896 and three-tier macro F1 .3998; do not present estimates as validated scholarly grades.

PO3: primary G4a chronology-pruned directed Sanad model, compared with G0 ESA anchor and G2b structural MLP; G4b unpruned and G4d consolidated are ablations. Five-seed mean rank MAE / shift macro F1: G0 .6597/.7262; G2b .6552/.7229; G4a .6768/.7204; G4b .6797/.7208; G4d .6625/.7273. Ensemble bootstrap G4a vs G0 shift F1 delta -.0036, CI [-.0229,.0137], p=.703; binary accuracy delta .0121, p=.049 (exploratory, multiple comparisons). G4a vs G2b rank MAE delta +.0207, CI [.0133,.0278]; empirical bootstrap p rounded to zero, not literal probability zero. G4d vs G2b shift delta .0095, CI [-.0044,.0248], p=.178. No consistent incremental graph advantage. Chronology pruning retained 37,364 of 42,011 edges; exact-rank edge homophily .2725 vs class baseline .0474. Three G4a runs at seed 42 were bit-exact on CPU native backend; this does not establish universal determinism.

## Limitations and conclusion

Previously inspected test split: fresh training is a reproducibility exercise, not a new independent holdout. Source mapping and alignment may contain errors; sparse ranks and missing labels constrain evaluation. No external generalisation, calibrated cardinal reliability, independent scholarly adjudication, or hadith authentication claim. OSM/JSD feasibility is exploratory; do not claim learned boundaries were validated. Chronological plausibility does not prove transmission links. Graph findings are mixed and task-dependent. No architecture selection based on test results is justified as confirmatory.

Conclusion: the artefact provides transparent ordinal quantification and supports prediction of source-specific reassessments. Arabic contextual models show useful predictive performance; graph message passing does not consistently improve over simpler alternatives.

## Evidence links
- [Core summary](../results/max_defence/CORE_SUMMARY.json)
- [ESA report](../results/max_defence/stage2/STAGE2_RESULTS_SUMMARY_V3.md)
- [TC-GNN report](../results/max_defence/stage3/STAGE3_RESULTS_SUMMARY_V3.md)
- [Bootstrap comparisons](../results/max_defence/stage3/STAGE3_SUBGROUP_AND_SIGNIFICANCE_V3.csv)

Historical documents remain intact for traceability. Supervisor approval and final deliverable formatting remain outstanding.
