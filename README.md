# A Multi-Modal Framework for Quantifying Narrator Reliability in *ʿIlm ar-Rijāl* Using Evaluative Stance and Graph Neural Networks

**Repository:** `alansyahmi/automated-rijal-framework-tc-gnn` · **Canonical branch / freeze:** `max-defence` / `frozen-max-defence-2026-12-18` (evidence snapshot `902a4db`)

> **Governing Evidence & Precedence:** For all thesis, poster, and defence claims, the canonical Single Source of Truth is:
> - [MAX_DEFENCE_PROTOCOL.md](research_protocol/MAX_DEFENCE_PROTOCOL.md) — controlling Max-Defence objectives, scope, and evaluation rules *(revised PO1–PO3 pending supervisor confirmation)*
> - [RESEARCH_NARRATIVE.md](research_protocol/RESEARCH_NARRATIVE.md) — locked research narrative (18 December 2026)
> - [MAX_DEFENCE_FREEZE_2026_12_18.md](results/MAX_DEFENCE_FREEZE_2026_12_18.md) — freeze record, exploratory diagnostics, and limitations
> - [CORE_SUMMARY.json](results/max_defence/CORE_SUMMARY.json) · [Stage 2 ESA Report](results/max_defence/stage2/STAGE2_RESULTS_SUMMARY_V3.md) · [Stage 3 TC-GNN Report](results/max_defence/stage3/STAGE3_RESULTS_SUMMARY_V3.md)
>
> Earlier `v2` and `v3` configurations (`hukm_v1`, `E₁` numeric adjustments, and *al-Kāshif* external comparison) are preserved intact as **historical supplementary archives** and do not govern core Max-Defence claims.

---

## 1. Canonical Max-Defence Architecture (Configuration D: `linear_v1`, `E₁` Off)

The central contribution is a **source-traceable ordinal quantification** of *Taqrīb al-Tahdhīb* (`3076`, `8,827` entries) and *Taḥrīr Taqrīb al-Tahdhīb* (`8246`, `8,823/8,827 = 99.95%` aligned). Stage 2 **Evaluative Stance Analysis (ESA)** and Stage 3 **TC-GNN** serve as supporting predictive and relational investigations that never overwrite observed scholarly verdicts.

| Track | Component | Learned? | Source & Rule (Configuration D) |
|---|---|---|---|
| **Track R** | **B** (`score_B`) | Deterministic | Ibn Ḥajar's *Taqrīb* 12 *marātib* mapped onto the equal-interval `linear_v1` index $S(r) = 100 \times (12 - r) / 11$ (Rank 1 → `100`, Rank 12 → `0`; explicit modelling convention, **not** measured scholarly distances or probabilities). `7,262` *Taqrīb* rank-score pairs; `1,339` `abstained` preserved explicitly. |
| **Track R** | **E₂** (`score_E2`) | Deterministic | Operationalized editorial verdicts of *Taḥrīr Taqrīb al-Tahdhīb* (`8246`, al-Arnāʾūṭ & Maʿrūf): `7,468` *Taḥrīr*-layer pairs including suspect records; `4,177` agreements, `2,398` dissents, `398` agreed *maqbūl* → rank 7, `211` `observed_first_grade`, `181` `observed_no_grade`, `56` `observed_qualification`, `10` `missing`, `57` `suspect_alignment`. `E₁` numeric adjustments are **off** in Configuration D. |
| **Track L** | **Stage 2: ESA** (`M3b`) | Learned | Text-based prediction of *Taḥrīr* editorial outcomes/revisions from *Taqrīb* text + structured metadata (`AraBERTv02` DualHead; 5-fold OOF features feed Stage 3). Not an independently annotated universal critic-stance classifier. |
| **Track L** | **Stage 3: TC-GNN** (`G4a`) | Learned | **Text-Classification-informed GNN** over the directed, chronology-pruned *sanad* graph (`chrono_pruned`: `42,011 → 37,364` edges; $\Delta\text{ṭabaqah} \le -2$ removed). Never overwrites observed *Taḥrīr* verdicts. |

```mermaid
flowchart LR
    T["Taqrib 3076 Entry"] --> B["Layer B (linear_v1: 100*(12-r)/11)"]
    H["Tahrir 8246 Verdict"] --> E2["Layer E2 (Observed Scholarly Reference)"]
    B --> E2
    T --> ESA["Track L Stage 2: ESA (AraBERTv02)"]
    ESA --> GNN["Track L Stage 3: TC-GNN (chrono_pruned Sanad)"]
    GNN -->|If E2 observed| Diag["Diagnostic Comparison (No Overwrite)"]
    GNN -->|If E2 absent/abstained/suspect| Est["Model Estimate (score_G_estimate)"]
```

---

## 2. Key Frozen Max-Defence Results (`N = 7,209` Clean Cohort; `test = 1,077`)

> **Exploratory Split Notice:** All test comparisons below come from a fixed, previously inspected test split (`train = 5,046`, `val = 1,086`, `test = 1,077`; `observed_first_grade` slice `N = 211` separate). Treat them as **exploratory** evidence rather than a new independent holdout.

- **PO1 — Source-Traceable Quantification (`Configuration D`, `linear_v1`, `E₁` off):**
  - `8,827` total records; `7,262` *Taqrīb* (`B`) rank-score pairs; `7,468` *Taḥrīr* (`E₂`) pairs including suspect records.
  - `7,210` valid paired rank comparisons across all splits (`1,123` upgrades, `4,466` unchanged, `1,621` downgrades) vs. **`7,209`** in the clean model cohort (`5,046 / 1,086 / 1,077`; 1-row difference noted in [MAX_DEFENCE_PROTOCOL.md](research_protocol/MAX_DEFENCE_PROTOCOL.md)). Five legacy baseline fallback scores are retained in the audited input for compatibility but omitted as reference scores in the Max-Defence export.
- **PO2 — Stage 2 ESA vs. Baselines (`N = 1,077` clean test; primary endpoint `shift_macro_f1`):**
  - `M0_Identity_Baseline`: `Rank MAE = 0.7233`, `QWK = 0.8603`, `Shift MF1 = 0.2550`.
  - `M1c_Meta_RandomForest` *(strongest metadata-only)*: `Rank MAE = 0.7097`, `QWK = 0.8784`, `Shift MF1 = 0.7166`, `Active MF1 = 0.6299`.
  - `M2b_TFIDF_Full_HistGBDT`: `Rank MAE = 0.7195`, `QWK = 0.8911`, `Shift MF1 = 0.6917`.
  - `M3a_CAMeLBERT_Sentiment_Plus_Meta` *(generic-sentiment baseline)*: `Rank MAE = 0.7189`, `QWK = 0.8865`, `Shift MF1 = 0.6963`.
  - **`M3b_AraBERTv02_Full_DualHead` *(primary ESA anchor)*:** `Rank MAE = 0.6597`, `QWK = 0.8892`, `BinAcc = 0.8951`, `3T-MF1 = 0.7919`, **`Shift MF1 = 0.7262`**, `Active MF1 = 0.6410` — a **modest `+0.96 pp` Shift MF1 gain** over metadata-only `M1c`.
  - `M3c_AraBERTv02_NameStripped_DualHead` *(supplementary)*: `Rank MAE = 0.6485`, `QWK = 0.8910`, `BinAcc = 0.9053`, `3T-MF1 = 0.7997`, `Shift MF1 = 0.7183`. *(Name stripping does not prove absence of memorisation.)*
  - `observed_first_grade` slice (`N = 211`, supplementary): `M3b` reaches `BinAcc = 0.6730`, `3T-MF1 = 0.3505`, `Exact = 0.1374`; `M3c` reaches `BinAcc = 0.6967`, `3T-MF1 = 0.3998`, `Exact = 0.1896` (vs. metadata/TF-IDF trees collapsing to `BinAcc = 0.4739`, `3T-MF1 = 0.1607`, `Exact = 0.0000`). Do not present as validated scholarly grades.
- **PO3 — Stage 3 TC-GNN (`N = 1,077`, 5 seeds CPU `mps_native`, bit-exact `G4a` seed-42 check):**
  - Chronology pruning (`chrono_pruned`) retains **`37,364` of `42,011` edges** (`4,647` pruned). Exact 12-rank edge homophily is **`0.2725`** (class homophily **`0.0474`**), indicating strong heterophily.
  - 5-seed mean `Rank MAE` / `Shift MF1` (ensemble in parentheses):
    - `G0_Stage2_AraBERT_NoGraph`: `0.6597` / `0.7262`
    - `G2b_Sem_Plus_SanadStruct_MLP` *(1-hop baseline)*: **`0.6552±0.0022`** / `0.7229±0.0047` (ens `0.6537` / `0.7206`)
    - **`G4a_Directed_TC_GNN_Sanad` *(primary)*:** `0.6768±0.0125` / `0.7204±0.0034` (ens `0.6743` / `0.7225`)
    - `G4b_Directed_TC_GNN_UnprunedSanad`: `0.6797±0.0095` / `0.7208±0.0020` (ens `0.6773` / `0.7199`)
    - `G4c_MV_TC_GNN_Sanad_Plus_kNN`: `0.6712±0.0038` / `0.7197±0.0049` (ens `0.6699` / `0.7232`)
    - `G4d_Directed_TC_GNN_Consolidated`: `0.6625±0.0042` / `0.7273±0.0025` (ens `0.6610` / `0.7301`)
  - **Paired bootstrap (`B = 2,000`, ensemble):**
    - `G4a` vs `G0`: Shift MF1 `Δ = -0.0036`, 95% CI `[-0.0229, +0.0137]`, `p = 0.703`; Rank MAE `Δ = +0.0146`, CI `[-0.0007, +0.0304]`, `p = 0.066`; BinAcc `Δ = +0.0121`, CI `[+0.0009, +0.0232]`, `p = 0.049` *(exploratory, multiple comparisons)*.
    - `G4a` vs `G2b`: Rank MAE `Δ = +0.0207`, CI `[+0.0133, +0.0278]`, empirical `p = 0.0` *(rounded to zero, not literal zero probability)*; Shift MF1 `Δ = +0.0020`, CI `[-0.0089, +0.0131]`, `p = 0.737`.
    - `G4d` vs `G2b`: Shift MF1 `Δ = +0.0095`, CI `[-0.0044, +0.0248]`, `p = 0.178`; QWK `Δ = +0.0026`, CI `[-0.0021, +0.0078]`, `p = 0.283`.
  - **Finding:** Graph message passing showed **no consistent incremental advantage** over the ESA text anchor (`G0`) or the 1-hop structural-feature MLP (`G2b`).

---

## 3. Quick-Start Verification & Reproduction Commands

```bash
# Verification suite (CPU)
pytest -q -m "not gpu"

# Canonical Max-Defence Stage 2 ESA & Stage 3 TC-GNN runners
python experiments/run_stage2_esa_benchmarks_v3.py --max-defence --device auto --allow-hf-download
python experiments/run_stage3_tc_gnn_benchmarks_v3.py --max-defence --device cpu

# Legacy v3 scripts (retained intact for historical reproducibility: hukm_v1, E1, al-Kashif)
python dataset_discovery/target_feasibility/build_layered_scores_v3.py
python dataset_discovery/target_feasibility/build_kashif_validation_v1.py
python experiments/run_layered_experiments_v3.py
```

---

## 4. Repository Navigation & Historical / Supplementary Archives

- **Canonical Max-Defence:** [MAX_DEFENCE_PROTOCOL.md](research_protocol/MAX_DEFENCE_PROTOCOL.md) · [RESEARCH_NARRATIVE.md](research_protocol/RESEARCH_NARRATIVE.md) · [MAX_DEFENCE_FREEZE_2026_12_18.md](results/MAX_DEFENCE_FREEZE_2026_12_18.md) · [CORE_SUMMARY.json](results/max_defence/CORE_SUMMARY.json) · [Configuration D Manifest](results/max_defence_e1_audit/D/MANIFEST.json)
- **Active Thesis Notes:** [notes/README.md](notes/README.md) · [THESIS_MAPPING.md](notes/THESIS_MAPPING.md) · [RESULTS_AND_DISCUSSION_DRAFT.md](notes/RESULTS_AND_DISCUSSION_DRAFT.md) · [METHODOLOGY_AND_VIVA_DEFENSE.md](notes/METHODOLOGY_AND_VIVA_DEFENSE.md)
- **Governance:** [DECISION_LOG.md](governance/DECISION_LOG.md) (`DEC-001`–`DEC-012`) · [CHANGELOG.md](governance/CHANGELOG.md)
- **Historical / Supplementary Archives (preserved, not governing Max-Defence):**
  - Pre-freeze `v3` (`hukm_v1`, `E₁` active, *al-Kāshif* `1616` exploratory comparison): [LAYERED_EXPERIMENTS_REPORT_V3.md](results/layered_experiments_v3_2026-11-21/LAYERED_EXPERIMENTS_REPORT_V3.md) and [RESEARCH_PROTOCOL.md](research_protocol/RESEARCH_PROTOCOL.md).
  - Pre-freeze `v2` methodology snapshots: [STAGE1_AND_STAGE2_METHODOLOGY.md](notes/STAGE1_AND_STAGE2_METHODOLOGY.md), [STAGE3_TC_GNN_METHODOLOGY.md](notes/STAGE3_TC_GNN_METHODOLOGY.md).
  - Git snapshots: `frozen-max-defence-2026-12-18` (`f5ea7217d`), `v2.0-taqrib-frozen` (`935bd09`), `frozen-v1` (`7dd7a4d`).
