# Flagship Literature Synthesis (`taqrib-oriented`)

> **Canonical Max-Defence Scope Notice:** Numerical comparisons in Section 2 are reconciled to the frozen Max-Defence evaluation (`Configuration D`, `linear_v1`, `E₁` off; clean cohort `N = 7,209`, `test = 1,077`, previously inspected split — exploratory). See [MAX_DEFENCE_PROTOCOL.md](../research_protocol/MAX_DEFENCE_PROTOCOL.md) and [MAX_DEFENCE_FREEZE_2026_12_18.md](../results/MAX_DEFENCE_FREEZE_2026_12_18.md).

Critical comparative synthesis positioning our framework against the 6 flagship references registered in [FLAGSHIP_REFERENCES_REGISTER.csv](../literature/flagship_references/FLAGSHIP_REFERENCES_REGISTER.csv).

---

## 1. Comparative Positioning Matrix

| Reference | Domain / Task | Dataset & Scale | Core Method | Key Reported Metrics | Key Limitation Addressed by Our Framework |
|---|---|---|---|---|---|
| **Bilgin (2026)** (*OMÜİFD*) | Descriptive census of *Taqrīb al-Tahdhīb* | `8,826` entries (`8,260` assigned across 12 *marātib*) | Manual document analysis & descriptive statistics | Counts & % shares across 6 *Taʿdīl* + 6 *Jarḥ* ranks | Purely descriptive; cites *Taḥrīr* only qualitatively (p. 243) without quantifying overrides or modeling transmission graphs. |
| **Wahba et al. (2026)** (*Discover AI*) | Hadith narrator reliability classification (6-tier / binary) | Small curated corpus from 3 classical texts (explicitly notes dataset-size limitation, p. 25) | Classical lexicon rules + NB, SVM, RF, CNN | Test Acc = `88.89%`, Prec = `79.48%`, Rec = `88.89%` | Small dataset, bag-of-words/CNN without modern Arabic transformers (`AraBERTv02`), and no transmission graph structure. |
| **Alturayeif et al. (2024)** (*ArabicNLP — StanceEval*) | Arabic stance detection (`Favor / Against / None`) | `MAWQIF` (`4,121` Arabic tweets) | Shared task; top systems fine-tuned Arabic transformers (`AraBERT` / `MARBERT`) + TF-IDF fusion | Macro-F1 (`84.38%` top shared-task score) | Social-media MSA/dialectal text only; no ordinal rank hierarchy or graph structure. |
| **Mahmoud et al. (2024)** (*Neural Comput. & Appl.*) | Narrator disambiguation in Sanad chains | `AR-Sanad 280K-v2` + `NarratorsKG` | Sanad graph querying + `AraBERT` re-ranking | `94.6%` disambiguation accuracy | Resolves *who* a narrator is in a chain, not *how reliable* they are or whether classical *Taqrīb* grades require revision. |
| **Zeng et al. (2024)** (*Data Sci. & Eng.*) | Multi-view heterogeneous GNN (`MV-HGNN`) for node classification | Citation networks (`ACM`, `DBLP`) | Graph diffusion + global feature similarity (`kNN`) + transformer view aggregation | Micro/Macro-F1 on node classification | General citation/academic benchmark; untested on asymmetric historical transmission chains with temporal impossibility noise. |
| **OUP DSH (2025)** *(Paywalled — metadata/abstract only)* | Knowledge graph-transformer narrator disambiguation | Hadith networks | Knowledge graph + Transformer | *Full text unavailable (paywalled)* | Targets entity disambiguation rather than scholar-verified *Taqrīb* vs. *Taḥrīr* reliability enrichment. |

---

## 2. How Our Framework Extends Each Reference (Max-Defence Figures)

1. **Quantifying Bilgin (2026)'s Qualitative *Taḥrīr* Critique:**
   - We adopt Bilgin (2026)'s peer-reviewed 12-rank *Taqrīb* taxonomy directly as Baseline `B`, then operationalize what Bilgin leaves qualitative: aligning **8,823 / 8,827 (99.95%)** *Taqrīb* entries with al-Arnāʾūṭ & Maʿrūf's *Taḥrīr Taqrīb al-Tahdhīb* (`8246`) to yield `7,468` *Taḥrīr*-layer pairs (`7,209` clean model cohort; `7,210` descriptive paired comparisons) with **zero subjective self-annotation**.

2. **Scaling & Upgrading Wahba et al. (2026):**
   - Instead of a small manually compiled set, we evaluate across the **`N = 7,209` clean cohort** (`test = 1,077`) with strict split isolation and name-stripped ablations (`M3c`).
   - On the aligned Binary *Taʿdīl* (`1–6`) vs. *Jarḥ* (`7–12`) benchmark, our fine-tuned **Name-Stripped AraBERTv02 (`M3c`: `BinAcc = 0.9053`, `MAE = 0.6485`)**, **`M3b` (`BinAcc = 0.8951`, `MAE = 0.6597`, `QWK = 0.8892`)**, and **Stage 3 models (`G4a` ens `BinAcc = 0.9071`, `G4d` ens `QWK = 0.8919`, `MAE = 0.6610`)** exceed Wahba et al.'s `0.8889` test accuracy while predicting full 12-rank ordinal grades.

3. **Adapting Alturayeif et al. (2024 — StanceEval) to Editorial Reassessment:**
   - We cast *Taḥrīr*'s revision relative to Ibn Ḥajar as a 3-class shift task (`upgraded` / `unchanged` / `downgraded`) and evaluate with **3-class Macro-F1** and **Active-Shift Macro-F1**, reaching **`0.7262` Shift Macro-F1** with `M3b` (`0.6410` Active MF1) and **`0.7301`** ensemble Shift MF1 with `G4d` (`G4a`: 5-seed mean `0.7204`, ens `0.7225`).

4. **Extending Mahmoud et al. (2024) from Identity to Chronology-Checked Reliability:**
   - Whereas Mahmoud et al. combine Sanad graphs with `AraBERT` for narrator *identification*, we pair 5-fold OOF `AraBERTv02` ESA representations with **ṭabaqah chronology pruning** (`chrono_pruned`: $\Delta\text{ṭabaqah} \le -2$, removing `4,647` noisy edges: `42,011 → 37,364`) and **directional edge-conditioned `GATv2`** in a **Text-Classification-informed GNN (TC-GNN)**. Crucially, multi-hop message passing showed **no consistent advantage** over the text anchor (`G0`) or the 1-hop structural-feature MLP (`G2b`), reflecting strong 12-rank heterophily (`edge = 0.2725`, `class = 0.0474`).

5. **Testing Zeng et al. (2024)'s Multi-View Similarity Insight on Sparse Historians:**
   - Adding Zeng et al.'s **Semantic kNN (`k=8`) view (`G4c`)** reduces 5-seed Rank MAE variance (`0.0125 → 0.0038`) and yields ensemble `BinAcc = 0.9090` (`p = 0.030` vs. `G0`, exploratory), while still not outperforming `G2b` on Rank MAE (`0.6699` vs. `0.6537`).
