# Stage 3: TC-GNN (Text-Classification-informed GNN) Ablation Report (v3)

- **Generated (UTC):** 2026-12-17 18:25:16Z
- **Elapsed:** 3101.9s | **Device:** CPU (`backend=mps_native`)
- **Clean Cohort (excluding `missing` + `suspect_alignment`):** `train = 5046`, `val = 1086`, `test = 1077`.
- **Ṭabaqah Chronology Pruning (`chrono_pruned`, Pure Sanad):** 42,011 → **37364** kept (`4647` pruned).
- **3-Run Determinism Check (`G4a`, `seed=42`):** `all_3_bit_exact = True`, `max_abs_diff = 0.0`.
- **Graph Homophily (`chrono_sanad`):** 12-rank edge=0.2725 (class=0.0474); 3-tier edge=0.5316 (class=0.1477).

## 1. 5-Seed Test Split Ablation Table (Mean ± Std + Ensemble)

| Model | Family | Rank MAE ↓ | QWK ↑ | Bin Acc ↑ | 3-Tier MF1 ↑ | Shift MF1 ↑ | R6 MAE ↓ | Ens MAE ↓ | Ens Shift MF1 ↑ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `G0_Stage2_AraBERT_NoGraph` | `stage2_esa_anchor` | 0.6597±0.0000 | 0.8892±0.0000 | 0.8951±0.0000 | 0.7919±0.0000 | 0.7262±0.0000 | 1.4947±0.0000 | 0.6597 | 0.7262 |
| `G2a_Sem_Plus_SanadStruct_HistGBDT` | `tabular_with_struct` | 1.4331±0.0000 | 0.6658±0.0000 | 0.7567±0.0000 | 0.6434±0.0000 | 0.7209±0.0000 | 1.8419±0.0000 | 1.4331 | 0.7209 |
| `G1_GraphOnly_NoText` | `graph_only` | 1.3331±0.0133 | 0.7087±0.0042 | 0.8162±0.0020 | 0.6517±0.0018 | 0.5335±0.0049 | 1.7368±0.0159 | 1.3263 | 0.5392 |
| `G2b_Sem_Plus_SanadStruct_MLP` | `tabular_with_struct` | 0.6552±0.0022 | 0.8890±0.0007 | 0.9051±0.0018 | 0.7953±0.0032 | 0.7229±0.0047 | 1.4778±0.0090 | 0.6537 | 0.7206 |
| `G3a_Undirected_GCN` | `undirected_gnn` | 0.6731±0.0149 | 0.8886±0.0023 | 0.9081±0.0018 | 0.7987±0.0032 | 0.7196±0.0078 | 1.4788±0.0126 | 0.6692 | 0.7178 |
| `G3b_Undirected_GraphSAGE` | `undirected_gnn` | 0.6830±0.0177 | 0.8869±0.0024 | 0.9062±0.0026 | 0.7970±0.0012 | 0.7243±0.0034 | 1.4708±0.0177 | 0.6812 | 0.7185 |
| `G3c_Undirected_GATv2` | `undirected_gnn` | 0.6713±0.0143 | 0.8873±0.0017 | 0.9053±0.0033 | 0.7984±0.0050 | 0.7208±0.0043 | 1.4733±0.0158 | 0.6697 | 0.7144 |
| `G4a_Directed_TC_GNN_Sanad` | `directed_tc_gnn_primary` | 0.6768±0.0125 | 0.8863±0.0010 | 0.9044±0.0026 | 0.7962±0.0018 | 0.7204±0.0034 | 1.4891±0.0241 | 0.6743 | 0.7225 |
| `G4b_Directed_TC_GNN_UnprunedSanad` | `ablation_unpruned_edges` | 0.6797±0.0095 | 0.8874±0.0018 | 0.9049±0.0018 | 0.7959±0.0011 | 0.7208±0.0020 | 1.4777±0.0147 | 0.6773 | 0.7199 |
| `G4c_MV_TC_GNN_Sanad_Plus_kNN` | `ablation_semantic_knn` | 0.6712±0.0038 | 0.8878±0.0021 | 0.9058±0.0022 | 0.7966±0.0017 | 0.7197±0.0049 | 1.4865±0.0102 | 0.6699 | 0.7232 |
| `G4d_Directed_TC_GNN_Consolidated` | `ablation_consolidated_edges` | 0.6625±0.0042 | 0.8916±0.0013 | 0.9068±0.0014 | 0.7992±0.0036 | 0.7273±0.0025 | 1.4579±0.0051 | 0.6610 | 0.7301 |
