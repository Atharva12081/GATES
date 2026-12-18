# Independent adversarial evidence audit for GATES-ACT

**Audit date:** 2026-10-29 (Asia/Kolkata)

**Scope:** public evidence available by the audit date; no author contact; no large archive retrieval; no canonical files changed

**Disposition:** **NO ELIGIBLE INDEPENDENT DATA FOUND**

## Executive finding

No inspected independent source qualifies as category A under the frozen external-confirmation contract. The public sources fail for different, decisive reasons:

- **Kapucu et al. (2022):** well-linked acute pharmacology exists, but each drug is tested at one fixed concentration at one mature culture day. The longitudinal component is untreated development, not a multi-dose post-treatment trajectory.
- **Bradley et al. (2018):** the paper reports four or more concentrations in triplicate and a 1-hour post-dose readout, but no public replicate-level file, stable well identities, or matched-control mapping was found.
- **Pavlinek et al. (2025–26):** the 2.03 MB package is genuinely accessible and contains rich well-average longitudinal data, plate/culture metadata in some files, and treatment annotations. It does not contain a multi-concentration drug grid; some files also lack a plate key. It is useful only for narrow culture-shift, batch, baseline, and fixed-treatment-history stress tests.
- **Rockley et al. (2026):** the paper contains an important nonmonotonic acute response, but the public article has categorical summaries, one biological replicate per client study, and no public underlying data. It cannot be replayed through GATES-ACT.

The strongest adversarial observation is Rockley candidate Y: burst frequency increased at 1 and 3 µM, network-burst frequency increased at 3 µM, several measures were suppressed at 10 µM, and synchronous firing disintegrated above 30 µM. A generic high-dose-first screen could therefore miss lower-dose excitation. This does **not** directly falsify the released GATES-ACT selector, whose canonical policy is cost-aware conditional maximum variance rather than high-dose-first. It does challenge the separate fixed `(5,6,7)` high-dose development hypothesis.

No validation metrics were computed from these sources. Reporting coverage, false negatives, protected recall, uncertainty, or savings from an ineligible or noncommensurate dataset would create false precision.

## 1. Frozen claim and eligibility boundary

The repository, not the research prompt, defines the test. The canonical external-confirmation contract is `protocols/gates_act_external_confirmation_v1.json`, frozen before new outcomes. It requires:

- stable `laboratory_id`, `plate_or_experiment_id`, `well_or_specimen_id`, `chemical_id`, concentration value/unit, recording time, and vehicle-control link;
- numeric per-well outcomes;
- at least four repeated times for the same experimental unit;
- at least two biological experiments per chemical;
- same-unit longitudinal mapping and matched plate-time controls;
- no figure digitization.

The frozen budget is four times, with one vehicle and three treated cells at each time: 16 observed of 32 physical assay cells. Future days cannot be visible at selection time. Early stopping is disabled. The primary selector is **cost-aware conditional maximum variance**, updated within each batch; it is not a high-dose-first rule.

The frozen confirmation gate requires, among other conditions, at least +5 percentage points and +2 active chemicals versus conditional maximum variance, effect precision at least 95%, protected recall at least 95%, no increase in wrong decisions, and no worse active-chemical sensitivity than direct high-dose observation. Splitting is ordered by laboratory, experiment/plate, chemical, then well/specimen. Uncertainty is prespecified as exact chemical-level Clopper–Pearson intervals and a hierarchical chemical-then-experiment cluster bootstrap.

The release manifest was frozen 2026-10-28 and records `actual_session_savings: 0.0`, early stopping disabled, and no possessed eligible HESI or BrainSphere row-level outcomes. The existing 76-group result—97.87% group-weighted protected recall, 32.04% group-weighted effect precision, and hidden-response NRMSE 0.334—is external-to-development evidence drawn from EPA/NFA-related sources and is excluded from this independent search.

## 2. Evidence table

| Source | Primary URLs | Publication/deposit dates | Verified public access and files | Decisive eligibility finding | Category |
|---|---|---|---|---|---|
| Kapucu et al., *Scientific Data* | [Paper](https://doi.org/10.1038/s41597-022-01242-4); [G-Node deposit](https://doi.org/10.12751/g-node.wvr3jf); [repository](https://gin.g-node.org/NeuroGroup_TUNI/Comparative_MEA_dataset) | Paper 2022-03-30; deposit created 2021-05-13, updated 2022-04-28 | Repository tree, README, six experiment logs, and two processed well-level mean-firing-rate CSVs inspected. Full deposit is about 2.3 TiB and was not downloaded. | Pharmacology uses baseline → drug → TTX stages at one DIV, but only one concentration per drug. Developmental series are longitudinal without repeated drug dosing. Useful for a narrow acute well-linkage/cross-species response check only. | **B** |
| Bradley et al., *Toxicological Sciences* | [Paper](https://doi.org/10.1093/toxsci/kfy029); [Oxford article](https://academic.oup.com/toxsci/article/163/1/240/4844105) | Published online 2018-02-08; issue May 2018 | Public abstract and indexed full-text fragments inspected. The attempted PDF retrieval returned a 5.4 KB HTML security page, not a PDF. No supplementary download or independent repository was found. | Paper-level methods establish ≥4 concentrations for active compounds, triplicate wells, triplicate DMSO controls per plate, baseline normalization, and a 1-hour post-dose measurement. The public record does not expose original replicate rows, stable wells, plates, or control links. | **D** |
| Pavlinek et al. dataset/paper | [Dataset](https://doi.org/10.18742/30394168); [paper](https://doi.org/10.1016/j.crmeth.2026.101371) | Figshare package published 2025-11-25, updated 2026-02-24; paper online 2026-03-27 / Apr 2026 issue | README plus six CSVs downloaded and parsed; related raw deposits are approximately 2.88 GB each and were not downloaded. | Rich longitudinal well averages, cell lines, batches, ages, and fixed-treatment conditions exist. No multi-concentration grid exists. Plate identity is present in the NAP development file but absent from the main development file, where literal well IDs repeat. Suitable for prespecified culture/batch/baseline audits, not dose selection. | **B** |
| Rockley et al., *Pharmacology Research & Perspectives* | [Paper](https://doi.org/10.1002/prp2.70317); [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13552492/) | Published online 2026-09-08; Oct 2026 issue | Europe PMC JATS XML inspected: 6 tables, 2 figures, 0 supplementary-material nodes. Data availability says data are available on request and not public because of privacy/ethical restrictions. | Acute baseline and 1-hour post-treatment assay, categorical percentage-change bins, technical wells, one biological replicate per client study. Nonmonotonic evidence is mechanistically important but not replayable row-level data. | **C** |
| HESI multi-laboratory MEA study | [Paper](https://doi.org/10.1016/j.neuro.2026.103519) | 2026 | Publisher files `mmc1.pptx`, `mmc2.xlsx`, and `mmc3.xlsx` were inspected in the pre-existing repository audit. Workbooks provide site-aggregated endpoint summaries across species, concentrations, and compounds. | Anonymous/aggregate site structure lacks stable lab-to-row, well, plate, replicate, batch, and matched-control provenance required by the frozen gate. EPA endpoint `10.23719/d-6pnm` was not publicly downloadable without login during the audit. Narrow descriptive source-shift evidence only. | **B** |
| Saavedra et al. acute MEA | [Paper](https://doi.org/10.1093/toxsci/kfab008); [EPA dataset](https://doi.org/10.23719/1518437) | 2021 | Existing local eligibility audit inspected the public workbook: 12 compounds/species, seven concentrations, five endpoints. | EPA source is excluded as independent by the task. In addition, plate/well and stable cross-concentration replicate identities are absent and replicate counts vary. Acute only. | **D** |
| Carstens et al. BrainSphere | [Paper](https://doi.org/10.1007/s00204-025-04043-x) | 2025 | `MOESM1_ESM.xlsx`, three supplementary PDFs, one JPG, and the article PDF were inspected in the pre-existing audit. The workbook contains baseline, method, hit/AC50, endpoint-map, and variability summaries; numeric per-well dose-by-time data are not public. | Multiple chemicals and times are described, but the public release lacks the per-well longitudinal outcome table and control linkage. No author contact was made. | **C** |
| Digitized in-vitro neurotoxicity compilation | [Article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11010968/); [Mendeley dataset](https://doi.org/10.17632/9sz8c8dhjj.1) | 2024 | Public filtered tables, including MEA records. | Values were manually digitized from published plots and are means, not original well-level observations. Frozen protocol forbids figure digitization. | **D** |

No searched Dryad, Zenodo, Figshare, G-Node, institutional, or data.gov result outside the excluded EPA family exposed all required elements: independent per-well data, multiple concentrations of the same chemical, at least four meaningful repeated post-treatment times, matched plate-time controls, and stable biological/batch identities.

## 3. File- and schema-level audit

### 3.1 Kapucu inspected subset

All six experiment logs have 48 rows and 9 columns:

`Project, Experiment.Date, Plate.SN, DIV, Well, Treatment, Size, Dose, Units`

| File | Rows × columns | Distinct wells / treatments | Schema interpretation |
|---|---:|---:|---|
| `Rat_50618_MEA2Baseline_DIV22_expLog.csv` | 48 × 9 | 48 / 2 | Same plate and DIV as later rat stages; baseline/control annotations. |
| `Rat_50618_MEA2Pharma_DIV22_expLog.csv` | 48 × 9 | 48 / 7 | Fixed treatments including kainic acid 5 µM, GABA 10 µM, CNQX 50 µM, D-AP5 50 µM, and gabazine 30 µM; no within-drug concentration series. |
| `Rat_50618_MEA2TTX_DIV22_expLog.csv` | 48 × 9 | 48 / 3 | TTX stage at 1 µM plus untreated/control annotations. |
| `hPSC_120618_MEA3Baseline_DIV29_expLog.csv` | 48 × 9 | 48 / 2 | Same plate and DIV as later hPSC stages. |
| `hPSC_120618_MEA3Pharma_DIV29_expLog.csv` | 48 × 9 | 48 / 7 | Same fixed-concentration design; no concentration series per drug. |
| `hPSC_120618_MEA3TTX_DIV29_expLog.csv` | 48 × 9 | 48 / 4 | TTX stage at 1 µM plus control annotations. |
| `Rat_50618_MEA2Pharma_meanfiringrate_by_active_electordes.csv` | 38 × 3 | 38 / 6 | `well, treatment, divDIV22`; processed one-value-per-retained-well endpoint. |
| `hPSC_120618_MEA3Pharma_meanfiringrate_by_active_electordes.csv` | 24 × 3 | 24 / 6 | `well, treatment, divDIV29`; processed one-value-per-retained-well endpoint. |

The README documents 12-well developmental plates and 48-well pharmacology plates. HDF5 recordings use well/electrode data groups plus metadata such as excluded wells, inactive channels, DIV, plate type, sampling, and duration. These details support stable within-plate well linkage, but not a multi-concentration, four-time drug trajectory. Treating developmental DIVs as post-drug times would be a category error.

### 3.2 Pavlinek package

| File | Rows × columns | Identity/time fields | Verified structure and limitations |
|---|---:|---|---|
| `metadata.csv` | 1,152 × 6 | `recording_filename_well, treatment_timepoint, condition, cell_line, batch, age_DPD` | 1,152 unique recording-well strings; 6 ages; 3 batch numbers; naming yields 7 literal cell-line labels. No concentration field. |
| `Well_averages_developmenttimecourse.csv` | 3,048 × 60 | `batch, age_DPD, well_id, cell_line` | 4 cell lines, 3 batch numbers, 28 ages, 24 literal well IDs; 96 line×batch×well groups. No plate field, and repeated literal wells create 3,048 rows but only 2,472 unique line×batch×well×age keys. Contains 56 electrophysiology/network metrics after identifiers. |
| `Well_averages_developmenttimecourse_withNAP.csv` | 920 × 96 | `recording_filename_well, plate_number, batch, age_DPD, well_id, cell_line` | 9 plates, 6 cell lines, 3 batch numbers, 5 ages, 24 literal wells. This is the best-resolved culture-shift file. It adds activity, synchrony, graph, and NMF/network metrics. No drug dose grid. |
| `Well_averages_chLTP.csv` | 816 × 61 | `file_name, timepoint, hours_post_treatment, replicate, well_id, condition` | 34 files, 2 replicate labels, 24 literal wells, 4 conditions, and 21 distinct post-treatment hours from baseline through 144 h. Conditions are fixed treatment histories, not multiple concentrations. |
| `Well_averages_chLTP_withNAP.csv` | 96 × 91 | `recording_filename_well, well_id, condition, cell_line, Treatment_timepoint, Replicate` | 96 unique recording-well strings, 2 replicate labels, 4 conditions, and treatment times 0/6. Adds electrophysiology, graph, and NMF metrics. |
| `Well_Averages_E2.csv` | 744 × 62 | `batch, measurement, treatment_day, age_DPD, well_id, cell_line, treatment` | 4 cell lines, 2 batches, 8 ages, 24 literal wells, 2 measurements. Treatments are `E2 [10 nM]` and `Vehicle [0 ]`: one fixed E2 concentration. |
| `README.txt` | 8,713 bytes | Documentation | RTF-formatted README describes 5-minute recordings, 2023–2025 acquisition, development ages, chLTP history, and fixed E2/vehicle conditions. It notes incomplete raw-timepoint availability because of storage. |

The package supports a defensible prespecified partial stress test: quantify batch/cell-line shifts in baseline endpoint distributions using only files with unambiguous plate or recording identities, and keep whole plates/recording files out of calibration folds. It does **not** support a GATES-ACT dose-selection comparison because concentration is invariant within each treatment and the GATES 4×8 dose-time target is absent.

### 3.3 Rockley article XML

`article.xml` is valid JATS XML (105,382 bytes), with 6 tables, 2 figures, and no supplementary-material nodes. Relevant method fields are present only as article text/tables:

- 15-minute baseline recording;
- 1-hour incubation followed by a 15-minute post-treatment recording;
- 0.1% DMSO vehicle on every plate;
- percentage change from same-well baseline;
- categorical bins: no change 0–29%, moderate 30–49%, strong >50%;
- one biological replicate per client study, with technical well replicates reported by case;
- amoxapine at 1, 3, and 10 µM with 4 technical wells per dose;
- candidate X/Y at 1, 3, 10, 30, and 100 µM in Table 4.

The XML contains no per-well numeric table, no well identifiers, and no raw baseline/post-dose values. The paper's data-availability statement explicitly says the supporting data are available on request and not publicly available.

### 3.4 Bradley access artifact

`raw/bradley/kfy029.pdf` is **not a PDF**. File inspection identifies a 5,540-byte HTML security/verification page (SHA-256 below). It was rejected and never treated as scientific data. Publicly indexed article text establishes the design but does not make the underlying rows downloadable. The article reports that active compounds were tested at four or more concentrations in triplicate, negative compounds at one concentration, DMSO controls in triplicate on every plate, and responses at 1 hour post-dose. A plotted curve—for example picrotoxin at five concentrations—does not substitute for replicate-level data.

### 3.5 Previously inspected candidate files re-audited for this decision

- **HESI `mmc1.pptx`:** presentation describing the multi-laboratory design and named contributors; it does not supply row-level outcomes. **`mmc2.xlsx` and `mmc3.xlsx`:** 11 compound sheets per species, 42 rows × 36 columns per sheet, five concentration labels, 39 endpoints, and anonymous site columns. Human sheets expose five nominal site blocks (one linopirdine header duplicates `Site 4` rather than identifying a fifth site); rat sheets expose six. Missing fields include named site mapping, plate/well/replicate/culture batch, timing/sequence, baseline provenance, and within-site uncertainty. This is an aggregate schema, not per-well data.
- **Saavedra `MEA data_figures_normalized.xlsx`:** official EPA workbook hash `b8eb6ede15a195ab59a81610623df7c836101a40c738431065be8e32ace30cfa`; 12 compounds per species, seven concentrations (`0.03`–`30` µM), and five named MEA endpoints. The workbook has neither plate/well identifiers nor stable replicate identities across concentration rows, and the finite treatment counts vary rather than preserving the reported six replicates per concentration.
- **BrainSphere `MOESM1_ESM.xlsx`:** eight sheets: `ReadMe` (20 × 1), baseline statistics (12 × 5), tcpl methods (20 × 15), rat-NFA hit/AC50 (191 × 7), endpoint mapping (26 × 6), BrainSphere variability (11 × 8), rat-NFA variability (18 × 12), and BrainSphere hit/AC50 (111 × 5). No sheet contains laboratory/plate/well/dose/time/control row identities. `MOESM2_ESM.pdf` through `MOESM5_ESM.pdf`/JPG are figures or graphical trajectories, not a numeric per-well table.

These files remain in their pre-existing quarantined evidence locations. They were not copied into this audit directory or integrated into canonical results.

### 3.6 Reproducibility hashes for newly inspected local evidence

| File | SHA-256 |
|---|---|
| `raw/kapucu_metadata/README.md` | `5ab21aacc0b0c82eecdacd2a12ef67ac152f0e5d80d614601227ac958d1dc7f9` |
| `raw/kapucu_metadata/Rat_50618_MEA2Baseline_DIV22_expLog.csv` | `5d8fa6a80670aae140fb9d4648e46dd599630e849cebd5043d92e6edc29e19d1` |
| `raw/kapucu_metadata/Rat_50618_MEA2Pharma_DIV22_expLog.csv` | `c80d5585238da6263409511ec3e7244a920c2a560fa9c4e01ea773ec54a6c03f` |
| `raw/kapucu_metadata/Rat_50618_MEA2Pharma_meanfiringrate_by_active_electordes.csv` | `e68e92697d98461cbc9dd64bf61c7ae3178f1c3dcf329ef0b57c0a65548a5dbe` |
| `raw/kapucu_metadata/Rat_50618_MEA2TTX_DIV22_expLog.csv` | `d62bda3e8a5aa9c3309297265e747299c08afcdf3a485c0f98caa402e5d823db` |
| `raw/kapucu_metadata/hPSC_120618_MEA3Baseline_DIV29_expLog.csv` | `90a32d3eed619a4dd08a452c4a258a6eaaed84d6b68bdf25d6f8b8d9f4085096` |
| `raw/kapucu_metadata/hPSC_120618_MEA3Pharma_DIV29_expLog.csv` | `a06ac6b3673e71548d2159c6c299786480299d020d7a6fe7d8c4227eeb4367c0` |
| `raw/kapucu_metadata/hPSC_120618_MEA3Pharma_meanfiringrate_by_active_electordes.csv` | `9a77ec7ec622ce0d61f2e833847500b994c4e190b470cb8f3763e882d7e5f1a8` |
| `raw/kapucu_metadata/hPSC_120618_MEA3TTX_DIV29_expLog.csv` | `dcdb4ae411c990898243ffb119bc78b6e766814b6122d15375bdc900926a7b8c` |
| `raw/pavlinek/README.txt` | `1ed86ff7534fd20453ec9dd3657bde06c215eff9381e0e112e478504d24e68e1` |
| `raw/pavlinek/metadata.csv` | `2555678ac958c991214d20922db4a99acb48ec5ee33b69ef5ecfe4ecad110794` |
| `raw/pavlinek/Well_averages_developmenttimecourse.csv` | `de5c6bdc13e74cf967174865469e94d72077f5d3093bd1822d9f8bfba834230a` |
| `raw/pavlinek/Well_averages_developmenttimecourse_withNAP.csv` | `00c9ca3ad0fd0686c2a687666ef83b48969b9ac296aec444e5299cee3373660c` |
| `raw/pavlinek/Well_averages_chLTP.csv` | `c1199b52062bf9563a39a2383fc5e71e712f85fd40aead4f8d6c9be09525a09b` |
| `raw/pavlinek/Well_averages_chLTP_withNAP.csv` | `23c7dc45cfc05c1a902c796c4793579b43c17ab5c26b74de2ab54707ad23d131` |
| `raw/pavlinek/Well_Averages_E2.csv` | `94af4d6a9b6756145d565bb933682f62de160a32ce1c49c3dddfabc3ed889ac0` |
| `raw/rockley/article.xml` | `b38e625148c2e46b8f28c90f0698ea3525530682780b44e12e08dbee4f30a3fc` |
| rejected `raw/bradley/kfy029.pdf` HTML | `0484f3b75958ae2aeee26d335f868f31b5db5240312dfe4b7b68e7ec82e4fd7a` |

## 4. Verified facts, inferences, and unresolved questions

### Verified facts

- The canonical selector is conditional maximum variance per cost, not high-dose-first; later assay days are hidden until selection.
- The frozen external gate requires row-level, same-unit, four-time dose trajectories with matched controls and at least two biological experiments per chemical.
- Kapucu pharmacology provides well IDs and baseline/drug/TTX stages, but only one fixed concentration per drug at one DIV.
- Pavlinek's small package is downloadable and parseable; it contains longitudinal well-average outcomes, explicit cell lines/batches, and fixed treatment/control annotations, but no concentration series.
- Rockley candidate Y is nonmonotonic across concentration in the published categorical table; the study is acute and the public release lacks row-level data.
- Bradley reports concentration-response experiments but no inspected public file exposes the original replicate rows and identities.
- The public competitor repository `logxio/ooc-evaluation-audit` has no commits after the ledger-pinned SHA `6c5007237cf29031cb670ef952ec2974c5f3235e`: GitHub comparison of that SHA to `main` returned `identical`, 0 commits, and 0 changed files on 2026-10-29.
- The GATES-ACT release manifest reports zero actual session savings. Its 16/32 budget is a computational observation budget unless a physical allocation experiment is prospectively verified.

### Inferences, explicitly limited

- Pavlinek is likely valuable for testing calibration robustness to cell-line, batch, age, and baseline-distribution shifts. This is an inference about a possible new partial analysis; no GATES transfer result has been computed.
- Kapucu could test whether an acute baseline-normalized endpoint pipeline preserves well linkage and whether a model shifts between rat and hPSC networks. It cannot test longitudinal dose selection.
- Rockley candidate Y shows why monotonicity and “high dose is most informative” should never be assumed. It does not establish how often this occurs, and it does not show that conditional maximum variance would make the same mistake.
- HESI aggregated multi-site summaries may reveal qualitative laboratory heterogeneity, but anonymous aggregation prevents the hierarchical split and uncertainty analysis required for confirmation.

### Unresolved questions

- Whether Bradley's original per-well spike descriptors, plate maps, and vehicle-control assignments still exist in a nonindexed or private archive.
- Whether a future public HESI/EPA release will expose stable laboratory, plate, well, baseline, timing, and replicate identities rather than aggregated sheets.
- Whether the BrainSphere authors can release numeric per-well longitudinal outcomes with the dose/time/control map.
- In Pavlinek, the exact plate identity behind repeated `well_id` values in the main development file where no `plate_number` field is supplied.
- Whether the related Pavlinek raw deposits add missing identity metadata; their multi-gigabyte size did not justify downloading them because the documented design still has no multi-concentration drug grid.

## 5. Strongest potential falsification case

**Case:** Rockley clinical candidate Y.

Published Table 4 reports:

- 1 µM: moderate increase in burst frequency;
- 3 µM: strong increases in burst frequency and network-burst frequency;
- 10 µM: strong decrease in weighted mean firing rate, no change in burst or network-burst frequency, and strong decreases in network-burst duration/spikes;
- 30 and 100 µM: unreadable/unscorable (`X`), described as complete disintegration of synchronous firing above 30 µM.

This is a direct adversarial pattern: lower-dose excitation is masked by high-dose suppression or network collapse. A policy that observes only the top concentrations could incorrectly infer inactivity or only nonspecific toxicity and miss the seizurogenic window.

**Limitations:** it is a 1-hour acute assay, not a repeated longitudinal exposure; outcomes are categorical aggregates; the article says all MEA data are one biological replicate from client studies; well rows and raw values are unavailable; the dose grid, cell model, endpoint scale, and decision target are not GATES-ACT's. Therefore this is category C mechanistic falsification evidence, not a valid GATES-ACT validation result.

The defensible defense statement is: **Rockley falsifies a universal high-dose-first assumption, but GATES-ACT does not make that assumption in its canonical policy. It motivates retaining low/mid-dose sentinels and nonmonotonic stress tests in future independent validation.**

## 6. Experiment eligibility and exact next protocol

### Current state

**No valid experiment is currently possible with the publicly available inspected files.** There is no category A source, so the frozen evaluation must not be run and no independent-validation label can be awarded.

### Next justified experiment once eligible data are released

The first public release that supplies every frozen identity and timing field should be evaluated without revising the protocol:

1. **Quarantine and hash before outcomes:** record source URL, version/date, byte size, SHA-256, file schema, missingness, units, and identity uniqueness before numerical inspection.
2. **Eligibility gate:** require numeric per-well outcomes; ≥4 repeated post-treatment times on the same unit; ≥2 biological experiments per chemical; stable lab/plate/well/chemical/dose/unit/time/control keys; matched vehicle at every plate-time; no digitized values. Reject the complete source if any decisive field is inferred rather than present.
3. **Target construction:** map one comparable primary MEA endpoint without cross-source scale pooling. Use the frozen normalized-response threshold of 0.40 only when the normalization is commensurate; otherwise freeze a training-control-derived threshold before calibration/test inspection.
4. **Held-out truth:** reveal the complete dose×time grid only for scoring. At selection time, expose only the scheduled day and prior observed days. No elapsed/future time may influence selection.
5. **Grouping and splits:** hold out in order laboratory → experiment/plate → chemical → well/specimen. All rows from a biological experiment and all matched controls remain in one fold.
6. **Budget parity:** at each of four times expose exactly one vehicle and three treated cells, 16/32 total. Compare conditional maximum variance with `highest_three_direct_only`, `highest_three_gates_agreement_release`, middle-high sentinels, maximin, and seeded random at identical physical-cell and time budgets.
7. **Decision rules:** keep direct effects, agreement release, abstention, thresholds, and early-stopping prohibition frozen. Do not tune on the held-out source.
8. **Metrics:** report active-chemical sensitivity, effect precision, specificity, protected recall, wrong decisions, decisive coverage, direct-effect capture, hidden-effect recall, and worst-source performance. Report exposure observations, physical cells, plates, elapsed times, and sessions as separate costs.
9. **Uncertainty:** exact Clopper–Pearson chemical intervals plus hierarchical bootstrap by chemical then biological experiment. Report paired differences versus each baseline.
10. **Success gate:** require the prespecified +5-point and +2-active-chemical gain versus CMV, ≥95% effect precision, ≥95% protected recall, no increase in wrong decisions, and no worse sensitivity than direct high-dose. Anything else is a failed or unresolved independent test, not validation.

Physical-well or laboratory-session savings may be claimed only if the external experiment's allocation model proves that unobserved cells were never plated/assayed and the same decision was obtained at lower physical cost. Computationally hiding already measured wells is observation saving, not physical saving.

## 7. Competitor check: substantive changes only

Previous evidence pinned [logxio/ooc-evaluation-audit](https://github.com/logxio/ooc-evaluation-audit) at commit [`6c5007237cf29031cb670ef952ec2974c5f3235e`](https://github.com/logxio/ooc-evaluation-audit/commit/6c5007237cf29031cb670ef952ec2974c5f3235e). A native GitHub comparison against current `main` on 2026-10-29 returned `identical`, `ahead_by: 0`, `behind_by: 0`, `total_commits: 0`, and no changed files.

**Substantive change relative to the previous ledger: none.** The prior receipt remains the applicable evidence: its verifier reproduced repository-internal outputs at the pinned commit, but the task, endpoints, decision units, acquisition schedule, and cost accounting are not a head-to-head GATES-ACT comparison. README claims were not promoted to independent results.

## 8. Defense-ready conclusion

**NO ELIGIBLE INDEPENDENT DATA FOUND.**

GATES-ACT has not been independently validated on a genuinely new public neural-MEA dataset satisfying its frozen per-well, multi-concentration, four-time, matched-control, multi-biological-experiment contract. Kapucu and Pavlinek provide useful but partial independent stress-test material; Rockley supplies a compelling mechanistic warning about nonmonotonic high-dose masking; Bradley reports an appropriate acute concentration-response design but does not expose the underlying identifiable replicate data. None supports the frozen confirmation experiment.

What is supported today is narrower:

- the repository's canonical policy, metrics, and stopping prohibition are internally frozen and auditable;
- public independent evidence confirms that assay, laboratory, cell-line, batch, and concentration-response shifts are scientifically material;
- a universal high-dose-first assumption is unsafe;
- no evidence justifies claiming independent confirmation, longitudinal transfer, early stopping, physical well savings, or laboratory-session savings.

The next justified action is to obtain a public, versioned row-level release—without private outcome preview—that contains the frozen identity fields and complete dose×time/control grid, then run the exact prospective protocol above once. Until then, the correct scientific status is **unconfirmed, with defined partial stress tests and a prespecified path to falsification**.
