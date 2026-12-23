# Methodology Framing & Viva Defense Notes (`taqrib-oriented`)

> **Max-Defence Scope Note:** For frozen Max-Defence deliverables ([MAX_DEFENCE_PROTOCOL.md](../research_protocol/MAX_DEFENCE_PROTOCOL.md), [RESEARCH_NARRATIVE.md](../research_protocol/RESEARCH_NARRATIVE.md)), core claims rest strictly on *Taqrīb* (`3076`) and *Taḥrīr* (`8246`) under **Configuration D** (`linear_v1`, `E₁` off). Section 4 (*al-Kāshif* `DEC-010`) is retained as historical supplementary reference only.

## 1. "Did You Annotate the Dataset Yourself?" (Label Provenance Defense)

**Short Answer:** **No.** Neither the *Taqrīb* baseline ranks nor the *Taḥrīr* verdict labels are manually invented or subjectively annotated by us.

### A. *Taqrīb al-Tahdhīb* (`3076`) Baseline Ranks (`5,680 / 8,827`)
- **Source of Standard:** Ibn Ḥajar al-ʿAsqalānī explicitly defined the 12 *marātib* (ranks `1–12`) and their canonical Arabic terms in the introduction of *Taqrīb al-Tahdhīb*.
- **Operationalization:** `build_task_a_deterministic_targets_v1_4.py` performs **deterministic rule-based mapping** of unambiguous entries onto Ibn Ḥajar's own 12-rank taxonomy (matching the quantitative approach in Bilgin, 2026).
- **Anti-Guessing Guard:** Rather than forcing subjective labels onto conditional or compound entries, `v1.4` **intentionally abstains** on `3,147` entries (e.g., `GUARD-R6-MAQBUL`: `1,581` entries where `مقبول` is conditional on corroboration; `GUARD-UNCOVERED-COMPLEX`: `813` multi-clause entries).

### B. *Taḥrīr Taqrīb al-Tahdhīb* (`8246`) Scholar-Authored Labels
- **Source of Labels:** Co-authored by Shaykh Shuʿayb al-Arnāʾūṭ and Dr. Bashshār ʿAwwād Maʿrūf, *Taḥrīr* systematically audits *Taqrīb* entry-by-entry using an explicit editorial convention stated in its introduction:
  - **No `•` bullet (`agreed_no_bullet`):** Explicit agreement with Ibn Ḥajar's *Taqrīb* entry (`5,766` entries).
  - **`• بل:` (`dissent_bal`):** Explicit scholarly override with a revised verdict (`2,621` entries, including `1,349` entries where *Taqrīb* `v1.4` abstained).
  - **`• قوله` / `•` (`qualification_qawluhu` / `other_commentary`):** Phrase-level qualification or correction (`111` + `325` entries).
- **Framing for Thesis & Viva:** Describe this as **"rule-based operationalization of classical and scholarly taxonomies"** (not manual annotation). The only empirical check required is **extraction accuracy** (verifying the parser reads the Arabic text accurately — already verified at `120/120` on the blind `v1.4` sample, and `99.95%` alignment with *Taḥrīr*).

### C. Why `main` v2.0's 120-Narrator Dual-Reviewer ESA Pilot Is Dropped (`DEC-007`)
- **Archival Notice:** Prior to the `taqrib-oriented` pivot (`DEC-004`), `origin/main` drafted a 120-narrator manual ESA pilot (`TRAIN_120_STRATIFIED_ESA_PILOT_WORKSHEET_V2_0.csv` with a `STOP-AND-APPROVE` gate under the earlier critic-level Task B framing). That pilot is **formally superseded (`DEC-007`)**.
- **Justification:** In the *Taqrīb* → *Taḥrīr* paradigm, reliability grades and overrides are authored directly by named classical and modern *ḥadīth* authorities (Ibn Ḥajar, al-Arnāʾūṭ, Maʿrūf), so inventing subjective dual-reviewer labels on modern summaries would replace scholarly ground truth with annotator opinion. Instead, label validity rests on: (1) blind extraction QA (`120/120` Bilgin rules, `99.95%` `3076↔8246` alignment, Gold-50 adjudication), and (2) independent external validation against al-Dhahabī's *al-Kāshif* (`1616`, `N = 1,994` `paired_clean` non-verbatim / non-citing narrators out of `5,640` linked).

---

## 2. *Taḥrīr* (`8246`) ↔ *Taqrīb* (`3076`) Alignment Coverage (`v1`)

- **Matched:** `8,823 / 8,827` (**99.95%**) via `extract_tahrir_taqrib_alignment_v1.py`.
- **Audit of the Remaining 4 Unmatched Entries (`0.05%`):**
  1. `E4397` (*ʿUbayd b. Naḍlah*): Present in `8246` Part 2, p. 423 with digit swap + spelling variant (`٣٤٩٧ - عبيد بن نضيلة`); no `•` bullet (*Taḥrīr* agrees: `ثقة`).
  2. `E7859` (*Yūsuf b. al-Ḥakam b. Abī ʿAqīl*): Present in `8246` Part 4, p. 132 as `٧٨٥٩ ب -`; no `•` bullet (*Taḥrīr* agrees: `مقبول`).
  3. `E8522` & `E8523`: *Mubhamāt* (unnamed narrators) formatted as `° -` cross-references in `8246`.

---

## 3. Corpus Alignment Digitization-Noise Audit (< 0.6%)

A systematic audit across all `8,827` aligned rows in `TAHRIR_TAQRIB_ALIGNED_8827_V1.csv` confirmed **>99.4%** structural cleanliness, with total Shamela `8246` digitization edge cases confined to ~45 entries (< 0.6%):
1. **Swallowed out-of-range OCR entry headers (`3` rows):** `E1803` swallowed `١١٨٠٤` (`1804`), `E5509` swallowed `٩٣١٠` (`5510`), and `E5339` swallowed `٩٣٤٠` (`5340`).
2. **Page-break missing-header bleed-over (`E2615` / `E2616`):** On `E2615` (*al-Aʿmash*), Shamela `8246` dropped the opening header of `E2616` (*Sulaymān b. Mūsā al-Ashdaq*) at a page break, attaching `2616`'s commentary (`• بل: فقيه صدوق حسن الحديث`) onto `E2615`. (In frozen v2, TC-GNN still scored *al-Aʿmash* accurately at `89.41`; in `v3`, `E2615`/`E2616` and the 28 name-fallback pairs are flagged `suspect_alignment` and excluded from evaluation.)
3. **ASCII `* بل:` / `° بل:` overrides (`11` rows):** Early entries (`E0138`, `E0143`–`E0145`, `E0153`, `E0155`, `E0159`, etc.) used ASCII `*` instead of Unicode `•`, leaving them marked `agreed_no_bullet`.
4. **Duplicate `normalized_name_fallback` collisions (`28` pairs = `56` rows):** Adjacent namesakes matched to an already-claimed `exact_entry_number` entry when the target entry's number was missing/corrupted in `8246`.

---

## 4. Defensible Rationale for `wuththiqa_policy="maqbul_r6"` in *al-Kāshif* (`DEC-010`)

When validating against al-Dhahabī's *al-Kāshif* (`1616`), bare passive **`وثق`** (*wuththiqa*, "he was deemed reliable") and **`وثق حب`** ("deemed reliable by Ibn Ḥibbān") map by default to **Tier 1 (`maqbul_r6`, Rank 6)** rather than **Tier 2 (`thiqah`, Rank 3)**, while active attributed verdicts (`ثقة`, `وثقه`, `وثقوه`) stay in Tier 2:

1. **Classical *Jarḥ wa Taʿdīl* Grounds:** Per *Muqaddimat al-Kāshif* (Part 1, p. 29) and Ibn Ḥajar's *Taqrīb* methodology, unattributed passive *wuththiqa* typically signals lenient/solitary documentation (often Ibn Ḥibbān's *al-Thiqāt*) without corroborated confirmation from major early critics, matching Ibn Ḥajar's Rank 6 (*maqbūl*) rather than unconditional *thiqah*.
2. **Methodological Conservatism (CS / Label-Hygiene Defense):** Treating an ambiguous passive tag as equal to unequivocal *thiqah* would over-promote uncertain ground-truth labels (contrary to `RESEARCH_PROTOCOL.md` §7). Conservatively placing bare *wuththiqa* in the intermediate Tier 1 avoids optimistic ceiling inflation while keeping the full alternative inspectable via `--wuththiqa-policy thiqah`.

---

## 5. Max-Defence Examiner Stress-Test Q&A

Concise, evidence-backed answers to the five highest-probability viva questions on the canonical Max-Defence freeze ([MAX_DEFENCE_PROTOCOL.md](../research_protocol/MAX_DEFENCE_PROTOCOL.md), [MAX_DEFENCE_FREEZE_2026_12_18.md](../results/MAX_DEFENCE_FREEZE_2026_12_18.md)).

### Q1 — "Is Stage 2 really Evaluative Stance Analysis (ESA), or just predicting *Taḥrīr*'s editorial shift?"
- **Direct answer:** Operationally, Stage 2 is **text-based prediction of *Taḥrīr* editorial outcomes/revisions** (`upgraded / unchanged / downgraded` and ordinal rank) using *Taqrīb* text and metadata — *not* an independently annotated universal classifier of classical Arabic critic stance.
- **Why keep the ESA term:** It distinguishes domain-specific scholarly evaluation modelling from generic social-media sentiment polarity (`M3a` CAMeLBERT sentiment achieves `0.6963` Shift MF1 / `0.7189` MAE vs. `M3b` AraBERT `0.7262` / `0.6597`), while matching the approved thesis title family (`DEC-001`, `DEC-012`).

### Q2 — "Metadata-only Random Forest (`M1c`) gets `71.66%` Shift F1 and AraBERT (`M3b`) gets `72.62%` — did the Arabic text actually matter?"
- **Direct answer (paired bootstrap, $B = 2{,}000$, on [STAGE2_TEST_PREDICTIONS_V3.csv](../results/max_defence/stage2/STAGE2_TEST_PREDICTIONS_V3.csv), `N = 1,077`, exploratory fixed split):**
  - On 3-class `Shift Macro-F1`, the `+0.96 pp` margin over metadata-only `M1c` (`0.7262` vs. `0.7166`) is **not statistically significant** (`95% CI [-0.0152, +0.0341]`, `p = 0.4460`), whereas `M3b` *does* significantly beat TF-IDF `M2b` (`0.7262` vs. `0.6917`, `Δ = +0.0345`, `CI [+0.0054, +0.0621]`, `p = 0.0160`).
  - Where AraBERT clearly beats metadata-only `M1c` is **ordinal rank calibration**: `Rank MAE` improves from `0.7097` to `0.6597` (`Δ = -0.0499`, `CI [-0.0789, -0.0187]`, `p = 0.0010`) and `QWK` rises from `0.8784` to `0.8892` (`Δ = +0.0109`, `CI [+0.0004, +0.0213]`, `p = 0.0470`).
  - Most decisively, on the **`observed_first_grade` slice (`N = 211`)** where Ibn Ḥajar abstained (`rank_B` absent), metadata-only `M1c` collapses (`BinAcc = 0.4739`, `3T-MF1 = 0.1607`, `Exact = 0.0000`, `MAE = 4.5486`), while AraBERT recovers substantial textual signal (`M3b`: `BinAcc = 0.6730`, `3T-MF1 = 0.3505`, `MAE = 1.9893`; `M3c`: `BinAcc = 0.6967`, `3T-MF1 = 0.3998`, `Exact = 0.1896`).

### Q3 — "Why did `G2a_Sem_Plus_SanadStruct_HistGBDT` collapse to `Rank MAE = 1.4331` in Stage 3 while getting `Shift MF1 = 0.7209`?"
- **Direct answer:** Architectural loss mismatch, not a data bug. In [run_stage3_tc_gnn_benchmarks_v3.py](../experiments/run_stage3_tc_gnn_benchmarks_v3.py), `G2a` fits a separate **unordered 12-class `HistGradientBoostingClassifier`** (`max_iter=250`, cross-entropy only, **no ordinal `SmoothL1` penalty**) on 112-dim dense features (`X_meta + X_sem + X_struct`), which overfits into near-one-hot probabilities (`795 / 1,077` test predictions collapse to exact integers vs. `32 / 1,077` for `G2b`, with `242 / 1,077` errors > 2 ranks; deterministic binning yields `std = 0.0` across seeds). Its separate 3-class shift head has only 3 balanced classes (`Shift MF1 = 0.7209`). That is why **`G2b_Sem_Plus_SanadStruct_MLP`** (sharing the exact same dual-head `CE + 0.35 SmoothL1` ordinal loss as `G4a–G4d`) is the fair 1-hop structural baseline (`MAE = 0.6552±0.0022`).

### Q4 — "Why does the dataset have `7,210` descriptive paired comparisons but `7,209` rows in the clean model cohort (`5,046 + 1,086 + 1,077`)?"
- **Direct answer:** The exact 1-row difference is **`S3076-P545-C001-E6868` (Muqātil b. Sulaymān)**. When the frozen `v2` splits were generated, `E6868` was unranked (`excluded_unranked`). In `v3` (`build_layered_scores_v3.py`), `E6868` was resolved to Rank 12 (`observed_agreement`, `rank_B = 12`, `rank_E2 = 12`), bringing total descriptive pairs to `7,210`, while preserving the frozen split assignments (`excluded_unranked`) so train/val/test membership never drifted.

### Q5 — "What about the 0–100 scale, test-set reuse, and `DEC-008` Shamela corpus files?"
- **0–100 scale (`linear_v1`):** Retain the 12-rank ordinal scale as primary; state explicitly that $S(r) = 100(12 - r) / 11$ is an equal-interval modelling convention, not a calibrated probability or measured historical distance.
- **Previously inspected test split:** Frame all test-split comparisons explicitly as **exploratory** on a fixed split (`DEC-011`, `DEC-012`); confirmatory generalization claims require an untouched evaluation cohort.
- **Shamela corpus licensing (`DEC-008`):** `data/1_raw/Shamela4_Full_DB/` currently tracks `37` files (`~107 MB` across 9 *rijāl* books, including modern critical editions such as *Taḥrīr* 1997 and *Tahdhīb al-Kamāl*). Keep the repository **private** until `DEC-008` is resolved; before any public release, untrack raw Shamela files (`git rm -r --cached` + history filter on explicit approval) and retain only acquisition instructions + SHA-256 checksums.

