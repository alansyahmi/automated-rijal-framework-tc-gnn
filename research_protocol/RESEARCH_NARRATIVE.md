# A Multimodal Framework for Quantifying Narrator Reliability Assessments in ʿIlm ar-Rijāl Using Evaluative Stance Analysis and Graph Neural Networks

## Research narrative and scope

Status: Locked for thesis, poster and defence writing on 18 December 2026. This records the student-selected narrative for the frozen Max-Defence experiments. Revised objectives remain subject to supervisor confirmation.

## Central motivation

Traditional Jarḥ wa-Taʿdīl assessments use qualitative Arabic terms and qualifications. This study develops a transparent numerical representation of narrator assessments and evaluates how well computational methods can predict the selected scholarly reference. The aim is to establish a starting framework that future research can extend to assessments from more scholars and books.

## Narrative for the poster and defence

We mapped the 12 ranks in Taqrīb onto a consistent numerical scale. We then tested whether Arabic descriptions help predict how Taḥrīr reassessed narrators. Finally, we investigated whether recorded teacher–student relationships add predictive information. Arabic modelling showed a modest improvement over the strongest metadata baseline. Graph message passing showed no consistent additional benefit in our experiments. The framework provides a reproducible starting point for future work combining more scholarly assessments and validating how they should be weighted.

## Objectives and motivations

| Objective | Why we asked | What we hoped to learn | Frozen finding |
|---|---|---|---|
| PO1: Quantify qualitative assessments while preserving their order | Traditional grades need an explicit mapping for computational comparison. | Whether we can represent ranks consistently and trace each value to its source. | The 12 ranks map to 0–100 using an equal interval convention. |
| PO2: Evaluate evaluative stance analysis | Descriptions can contain praise, criticism and qualifications alongside the grade. | Whether contextual Arabic modelling helps predict Taḥrīr's changes compared with identity, metadata and lexical baselines. | AraBERT achieved 72.62% shift macro F1 versus 71.66% for the metadata random forest. |
| PO3: Investigate the contribution of TC-GNN | Recorded teacher–student links form a network that may contain additional predictive information. | Whether chronological graph message passing improves predictions beyond text and structural summaries. | The primary TC-GNN averaged 72.04% shift macro F1 over five seeds. It showed no consistent advantage. |

## Meaning of the scores

The deterministic index represents an ordered scholarly grade. The learned model estimates the selected reference grade and the direction of change. The 0–100 scale does not establish measured distances in historical reliability. Keep the source grade, text, provenance and missingness visible. Distinguish the Taqrīb index, mapped Taḥrīr reference and model prediction in tables.

The graph uses recorded relationships with a ṭabaqah filter. Chronological plausibility alone cannot establish a meeting or authenticate a transmission.

## Boundaries for future writing

- Focus on narrator assessments in Taqrīb and Taḥrīr. Predictions approximate the selected reference.
- Describe the modest text gain and the limited graph benefit accurately. A negative result answers PO3.
- Treat fine decimal differences as model estimates. Independent scholarly validation is still needed.
- Some reference labels follow mapping rules, and missing or suspect records limit coverage. The test split was previously inspected.
- Combining assessments from additional scholars, weighting criticism and praise, and accounting for changes in memory over time are future research directions. Their weighting rules have not been validated here.
- The current work scores narrators. It does not establish the authenticity of individual hadiths or resolve conflicting transmissions automatically.

## Evidence and precedence

Read the [research protocol](MAX_DEFENCE_PROTOCOL.md), [freeze record](../results/MAX_DEFENCE_FREEZE_2026_12_18.md), [core summary](../results/max_defence/CORE_SUMMARY.json), [ESA report](../results/max_defence/stage2/STAGE2_RESULTS_SUMMARY_V3.md) and [GNN report](../results/max_defence/stage3/STAGE3_RESULTS_SUMMARY_V3.md). The protocol and frozen evidence govern numerical claims. Historical README sections may describe earlier scoring configurations.

Use this narrative for communication. Record any proposed change to objectives or interpretation explicitly alongside supporting evidence and supervisor feedback.
