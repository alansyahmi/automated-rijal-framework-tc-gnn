# Thesis Draft: Results & Discussion Chapters (Max-Defence)

> **Scope & Provenance Notice:** All quantitative figures below come directly from the canonical **Max-Defence freeze** ([MAX_DEFENCE_PROTOCOL.md](../research_protocol/MAX_DEFENCE_PROTOCOL.md), [RESEARCH_NARRATIVE.md](../research_protocol/RESEARCH_NARRATIVE.md), [MAX_DEFENCE_FREEZE_2026_12_18.md](../results/MAX_DEFENCE_FREEZE_2026_12_18.md); evidence snapshot `902a4db`):
> - [CORE_SUMMARY.json](../results/max_defence/CORE_SUMMARY.json)
> - [STAGE2_RESULTS_SUMMARY_V3.md](../results/max_defence/stage2/STAGE2_RESULTS_SUMMARY_V3.md)
> - [STAGE3_RESULTS_SUMMARY_V3.md](../results/max_defence/stage3/STAGE3_RESULTS_SUMMARY_V3.md) & [STAGE3_SUBGROUP_AND_SIGNIFICANCE_V3.csv](../results/max_defence/stage3/STAGE3_SUBGROUP_AND_SIGNIFICANCE_V3.csv)
> - Canonical dataset (**Configuration D**, `linear_v1`, `E₁` off): [MANIFEST.json](../results/max_defence_e1_audit/D/MANIFEST.json)
>
> Revised `PO1–PO3` wording remains pending supervisor confirmation. All test-split model comparisons are **exploratory** on a fixed, previously inspected test split (`N = 1,077`).

---

## Chapter 4: Results

### 4.1 Source-Traceable Ordinal Quantification (`Configuration D`: `linear_v1`, `E₁` Off)

Across the `8,827` entries of Ibn Ḥajar al-ʿAsqalānī's *Taqrīb al-Tahdhīb* (`3076`), aligned `8,823 / 8,827` (**99.95%**) with al-Arnāʾūṭ & Maʿrūf's *Taḥrīr Taqrīb al-Tahdhīb* (`8246`), the canonical Max-Defence representation maps the 12 *marātib* onto the equal-interval normalized index:

$$S(r) = \frac{12 - r}{11}, \qquad 100 \cdot S(r) \in [0, 100]$$

with Rank 1 → `100` and Rank 12 → `0`, and `E₁` numerical adjustments turned **off**. Equal intervals are an **explicit modelling convention**, not measured historical distances in reliability or calibrated probabilities. Source text, ordinal rank, provenance, missingness, and conditional *maqbūl* flags are retained explicitly.

- **Record & status counts (`N = 8,827`):** `7,262` *Taqrīb* (`B`) rank-score pairs; `7,468` *Taḥrīr* (`E₂`) pairs including suspect records.
- **Status breakdown:** `4,177` `observed_agreement`, `2,398` `observed_dissent`, `398` `observed_maqbul_to_r7`, `211` `observed_first_grade`, `181` `observed_no_grade`, `56` `observed_qualification`, `1,339` `abstained`, `10` `missing`, and `57` `suspect_alignment`.
- **Descriptive paired rank shifts across all splits (`7,210`):** `1,123` upgrades, `4,466` unchanged, `1,621` downgrades.
- **Clean modelling cohort (`7,209`):** `5,046` train, `1,086` validation, `1,077` test (`observed_first_grade` slice `N = 211` evaluated separately). *Note:* the 1-row difference between descriptive paired comparisons (`7,210`) and the clean model cohort (`7,209`) should be reconciled row-level before final submission. Five legacy baseline fallback scores (`S3076-P337-C014-E3822`, `E4397`, `E4595`, `E5919`, `E7859`) are retained in the audited input for compatibility and omitted as reference scores in the Max-Defence export.

---

### 4.2 Stage 2 Evaluative Stance Analysis (ESA) vs. Baselines

In the Max-Defence scope, **ESA** is operationally defined as **text-based prediction of *Taḥrīr* editorial outcomes/revisions** (`upgraded / unchanged / downgraded` and ordinal rank) from *Taqrīb* text and metadata — not an independently annotated universal classifier of classical Arabic critic stance. Table 4.1 summarizes the frozen Max-Defence test split (`N = 1,077`, previously inspected; primary endpoint: `shift_macro_f1`).

**Table 4.1 — Stage 2 Max-Defence Clean Test Results (`N = 1,077`)**

| Model | Family | Rank MAE ↓ | QWK ↑ | Exact Acc ↑ | Bin Acc ↑ | 3-Tier MF1 ↑ | **Shift MF1 ↑** | Active MF1 ↑ | R6 MAE ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `M0_Identity_Baseline` | baseline | 0.7233 | 0.8603 | 0.6193 | 0.7994 | 0.6980 | 0.2550 | 0.0000 | 1.9780 |
| `M1a_Meta_Linear` | metadata_only | 0.7607 | 0.8833 | 0.6119 | 0.9025 | 0.7679 | 0.6957 | 0.6110 | 1.5370 |
| `M1b_Meta_HistGBDT` | metadata_only | 0.7194 | 0.8832 | 0.6147 | 0.8877 | 0.7727 | 0.6824 | 0.5799 | 1.5224 |
| `M1c_Meta_RandomForest` | metadata_only | 0.7097 | 0.8784 | 0.6240 | 0.8812 | 0.7751 | 0.7166 | 0.6299 | 1.5825 |
| `M2a_TFIDF_Full_Linear` | tfidf_plus_meta | 0.8095 | 0.8822 | 0.5237 | 0.8997 | 0.7497 | 0.6996 | 0.6101 | 1.5142 |
| `M2b_TFIDF_Full_HistGBDT` | tfidf_plus_meta | 0.7195 | **0.8911** | 0.6221 | 0.8932 | 0.7808 | 0.6917 | 0.5895 | 1.4943 |
| `M3a_CAMeLBERT_Sentiment_Plus_Meta` | generic_sentiment | 0.7189 | 0.8865 | 0.6082 | 0.8877 | 0.7704 | 0.6963 | 0.6005 | 1.5576 |
| **`M3b_AraBERTv02_Full_DualHead`** | **esa_transformer** | 0.6597 | 0.8892 | 0.6314 | 0.8951 | 0.7919 | **0.7262** | **0.6410** | 1.4947 |
| `M3c_AraBERTv02_NameStripped_DualHead` | supplementary | **0.6485** | 0.8910 | **0.6425** | **0.9053** | **0.7997** | 0.7183 | 0.6314 | **1.4663** |

Three empirical findings emerge:
1. **Modest Textual Gain Over Strongest Metadata Baseline:** `M3b_AraBERTv02_Full_DualHead` achieves the highest `Shift MF1` (`0.7262`, `Active MF1 = 0.6410`), outperforming generic-sentiment `M3a` (`0.6963`), TF-IDF `M2b` (`0.6917`), and `M0_Identity` (`0.2550`). However, its margin over metadata-only `M1c_Meta_RandomForest` (`0.7166`) is **modest (`+0.96 pp` Shift MF1)**, though `M3b` lowers `Rank MAE` substantially (`0.6597` vs. `0.7097`).
2. **Name-Stripped Ablation (Supplementary):** `M3c` achieves `Rank MAE = 0.6485`, `BinAcc = 0.9053`, `3T-MF1 = 0.7997`, and `Shift MF1 = 0.7183`. While consistent with evaluative text carrying predictive signal, name stripping alone does not prove complete absence of memorisation.
3. **`observed_first_grade` Slice (`N = 211`, Supplementary):** On entries where *Taqrīb* abstained and *Taḥrīr* supplied an initial grade, metadata/TF-IDF tree models and `M3a` collapse (`BinAcc = 0.4739`, `3T-MF1 = 0.1607`, `Exact = 0.0000`). `M3b` reaches `Rank MAE = 1.9893`, `QWK = 0.3218`, `Exact = 0.1374`, `BinAcc = 0.6730`, `3T-MF1 = 0.3505`; `M3c` reaches `Rank MAE = 2.0600`, `QWK = 0.2950`, `Exact = 0.1896`, `BinAcc = 0.6967`, `3T-MF1 = 0.3998`. These estimates are not validated scholarly grades.

---

### 4.3 Stage 3 TC-GNN Ablations & Chronology-Pruned *Sanad* Heterophily

Stage 3 ran end-to-end across 5 seeds (`42–46`) on CPU (`backend=mps_native`, `3,101.9 s`), with `G4a` seed-42 determinism verified across 3 runs (`all_3_bit_exact = True`, `max_abs_diff = 0.0`). *Ṭabaqah* chronology pruning (`chrono_pruned`) retains **`37,364` of `42,011` pure-*sanad* edges** (`4,647` pruned). Exact **12-rank edge homophily is `0.2725`** (class baseline **`0.0474`**; 3-tier edge homophily `0.5316`, class baseline `0.1477`), confirming strong transmission heterophily.

**Table 4.2 — Stage 3 Max-Defence 5-Seed Test Results (`N = 1,077`, Mean ± SD & Ensemble)**

| Model | Family | 5-Seed Mean MAE ± SD | 5-Seed Mean Shift MF1 ± SD | Ens MAE ↓ | Ens QWK ↑ | Ens BinAcc ↑ | Ens 3T-MF1 ↑ | Ens Shift MF1 ↑ | Ens R6 MAE ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `G0_Stage2_AraBERT_NoGraph` | esa_anchor | 0.6597±0.0000 | 0.7262±0.0000 | 0.6597 | 0.8892 | 0.8951 | 0.7919 | 0.7262 | 1.4947 |
| `G1_GraphOnly_NoText` | graph_only | 1.3331±0.0133 | 0.5335±0.0049 | 1.3263 | 0.7091 | 0.8189 | 0.6532 | 0.5392 | 1.7278 |
| `G2b_Sem_Plus_SanadStruct_MLP` | 1hop_struct_mlp | **0.6552±0.0022** | 0.7229±0.0047 | **0.6537** | 0.8893 | 0.9081 | 0.7952 | 0.7206 | 1.4751 |
| `G3a_Undirected_GCN` | undirected_gnn | 0.6731±0.0149 | 0.7196±0.0078 | 0.6692 | 0.8896 | **0.9090** | **0.8011** | 0.7178 | 1.4711 |
| `G3b_Undirected_GraphSAGE` | undirected_gnn | 0.6830±0.0177 | 0.7243±0.0034 | 0.6812 | 0.8867 | 0.9081 | 0.7979 | 0.7185 | 1.4687 |
| `G3c_Undirected_GATv2` | undirected_gnn | 0.6713±0.0143 | 0.7208±0.0043 | 0.6697 | 0.8873 | 0.9071 | 0.7997 | 0.7144 | 1.4708 |
| **`G4a_Directed_TC_GNN_Sanad`** | **primary_gnn** | 0.6768±0.0125 | 0.7204±0.0034 | 0.6743 | 0.8871 | 0.9071 | 0.8001 | 0.7225 | 1.4853 |
| `G4b_Directed_TC_GNN_UnprunedSanad` | ablation_unpruned | 0.6797±0.0095 | 0.7208±0.0020 | 0.6773 | 0.8868 | 0.9071 | 0.7969 | 0.7199 | 1.4736 |
| `G4c_MV_TC_GNN_Sanad_Plus_kNN` | ablation_knn | 0.6712±0.0038 | 0.7197±0.0049 | 0.6699 | 0.8876 | **0.9090** | 0.8002 | 0.7232 | 1.4838 |
| `G4d_Directed_TC_GNN_Consolidated` | ablation_consolidated | 0.6625±0.0042 | **0.7273±0.0025** | 0.6610 | **0.8919** | 0.9071 | 0.7993 | **0.7301** | **1.4559** |

**Paired Bootstrap Comparisons (`B = 2,000`, ensemble, [STAGE3_SUBGROUP_AND_SIGNIFICANCE_V3.csv](../results/max_defence/stage3/STAGE3_SUBGROUP_AND_SIGNIFICANCE_V3.csv)):**
- **`G4a` vs. `G0` (text anchor):** `Shift MF1` `Δ = -0.0036`, 95% CI `[-0.0229, +0.0137]`, `p = 0.703`; `Rank MAE` `Δ = +0.0146`, CI `[-0.0007, +0.0304]`, `p = 0.066`; `BinAcc` `Δ = +0.0121`, CI `[+0.0009, +0.0232]`, `p = 0.049` *(exploratory, multiple comparisons)*.
- **`G4a` vs. `G2b` (1-hop structural MLP):** `Rank MAE` `Δ = +0.0207`, CI `[+0.0133, +0.0278]`, empirical `p = 0.0` *(rounded to zero, not literal zero probability)*; `Shift MF1` `Δ = +0.0020`, CI `[-0.0089, +0.0131]`, `p = 0.737`.
- **`G4d` vs. `G2b`:** `Shift MF1` `Δ = +0.0095`, CI `[-0.0044, +0.0248]`, `p = 0.178`; `QWK` `Δ = +0.0026`, CI `[-0.0021, +0.0078]`, `p = 0.283`.
- **Overall finding:** Graph message passing showed **no consistent incremental advantage** over simpler text (`G0`) or 1-hop structural-feature (`G2b`) baselines.

**Exploratory Validation Diagnostics ([MAX_DEFENCE_FREEZE_2026_12_18.md](../results/MAX_DEFENCE_FREEZE_2026_12_18.md)):**
On `343` validation records marked `observed_dissent`, upgrade recall was `61.90%` for AraBERT and `60.71%` for TC-GNN; on `65` such records with a `maqbūl` target span, recall was `47.69%` and `43.08%`, respectively. The `73` validation records assigned rank 7 by the uncommented `maqbūl` rule form a separate group. These subgroup analyses were selected post hoc and support discussion of limitations.

---

### 4.4 Supplementary Historical Sensitivity Analyses (Outside Max-Defence Core)

For traceability, three pre-freeze experiments remain preserved outside the canonical Max-Defence core:
1. **`E₁` Audit & `hukm_v1` Scale (`results/max_defence_e1_audit/`):** The four-configuration audit (`A–D`) verified rank, status, and split-membership invariance (`rank_status_split_gate = true` in [audit.json](../results/max_defence_e1_audit/audit.json)), and the model-input audit confirmed all `45` compared checks equal between Configurations `A` and `D`. The non-linear `hukm_v1` scale (`DEC-009`) remains archived in `common/rank_scale.py`.
2. **Archived *al-Kāshif* (`1616`) Exploratory Comparison (`DEC-010`):** Preserved under [LAYERED_EXPERIMENTS_REPORT_V3.md](../results/layered_experiments_v3_2026-11-21/LAYERED_EXPERIMENTS_REPORT_V3.md). It is **not** a core Max-Defence validation claim.

---

## Chapter 5: Discussion & Limitations

### 5.1 Interpreting the Modest Text Gain & Operational Scope of ESA
Because *Taqrīb* metadata (`rank_B`, *ṭabaqah*, sigils, conditional *maqbūl* flags) already carries strong predictive signal for *Taḥrīr* revisions, `M1c_Meta_RandomForest` reaches `0.7166` `Shift MF1`. Fine-tuned `AraBERTv02` (`M3b`) improves `Shift MF1` modestly (`+0.96 pp` to `0.7262`) while lowering `Rank MAE` (`0.6597` vs. `0.7097`) and recovering signal on the `observed_first_grade` slice (`N = 211`) where metadata models collapse. In future writing, ESA must be described precisely as **text-based prediction of *Taḥrīr* editorial reassessments**, not universal classical Arabic stance classification.

### 5.2 Graph Heterophily and the Negative Message-Passing Result
Exact 12-rank edge homophily on the `chrono_pruned` *sanad* graph (`0.2725` vs. class baseline `0.0474`) explains why conventional multi-hop message passing does not consistently outperform the non-message-passing 1-hop MLP (`G2b`: `0.6552` mean MAE vs. `G4a`: `0.6768`, ensemble `Δ = +0.0207`). Major teachers transmitted to students across the full reliability spectrum, so smoothing neighbor representations degrades exact rank prediction. Reporting this negative result directly answers `PO3`.

### 5.3 Key Limitations
1. **Previously inspected test split:** All reported test-split results come from a fixed split that had already been inspected before the final Max-Defence runs. Treat them as exploratory; confirmatory claims require an untouched evaluation cohort.
2. **Equal-interval scale convention:** `linear_v1` ($100(12-r)/11$) preserves rank order for modelling convenience but does not measure true scholarly distances or probabilities.
3. **Scope & external generalisability:** The core study covers *Taqrīb* and *Taḥrīr* only. External generalisation, absolute historical reliability, and hadith authentication remain unvalidated.
4. **Source alignment & mapping rules:** Alignment, grade mapping, and conditional classifications (`missing = 10`, `suspect_alignment = 57`) can introduce errors; chronological plausibility (`chrono_pruned`) does not prove historical meetings or direct transmission.
5. **Pending governance items:** Revised `PO1–PO3` wording remains subject to supervisor confirmation, and `DEC-008` (raw Shamela corpus licensing/tracking in Git) remains `Proposed` and should be resolved before treating the repository as a public research artefact.
