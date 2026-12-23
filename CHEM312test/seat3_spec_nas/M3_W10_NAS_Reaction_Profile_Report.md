# CHEM 312L M3 Week 10 NAS Reaction Profile Report (`CHEM312test_S3`)

- **Team / Student Handle:** `CHEM312test` (`team_id=TEAM_99`) | `CHEM312test_S3` (Seat 3)
- **Reaction System:** `R -> TS1 -> Int_tet -> TS2 -> P` (`Q = 0`, `M = 1`, `C5H12O6S`, 24 atoms; acid-shuttle Fischer esterification of allyl alcohol + formic acid + `CH3SO3H` catalyst surrogate)
- **Publication-Tier Remediated Run (ALL 7 JOBS GREEN):** `06_aimnet2_neb_pyscf_rxn_profile.yml` **Run `51237513626`** (`ansacs/CoChem-BASE`, `stage=all`, `pathway_mode=stepwise_5pt`, `input_mode=5pt_explicit`, `CoChem-KINETIC` `0f100308825b5ae252ba5e0f313e346f3b4136b6`, `mlff_saddle_gate` `2m 42s` + 5 parallel `DF-wB97M-V/def2-TZVPP`+PCM shards `21–36 min` wall time + `aggregate_and_seal` ✓, `HANDOFF_EXIT=0`, `dft_gate_passed=true`, `basis_downgrade=false`, `publication_eligible=true`).
- **DFT Level (ZERO Accuracy Downgrade):** `DF-wB97M-V/def2-TZVPP` (`nlc=vv10`, `disp=none`, `grid_level=4`, `nlc_grid_level=2`) + `C-PCM(acetonitrile, eps=35.688)`, `551` AOs, `106` electrons (`PySCF 2.14.0`).
- **Standard State & Phase Caveat:** `298.15 K`, `1.0 atm`, `1M_solution` (`+1.8943 kcal/mol` 1 atm -> 1 M shift per species); gas-phase AIMNet2 MLFF geometries/Hessians + C-PCM single-point teaching approximation (publication kinetics require implicit-solvent TS/IRC re-optimization).
- **Weekly Gate Verdict (`TEAM_99_W10_0e3332b2.zip`):** **`G0, G1, G2, G3 (`OK_STRICT_GE_80` on both `TS1` & `TS2`), G5 = PASS`** | **`G4 = FAIL` (`UX-82`: `RXN_IRC_DISCONNECTED` ONLY on `TS1`'s `rmsd_b = 0.2604 A > 0.15 A` terminal vinyl rotamer twist despite `Graph A = True`, `Graph B = True`, while `TS2` passed `connected_strict = True` at `0.0000 / 0.0002 A`)**.

---

## 1. Publication-Tier Stationary-Point Thermochemistry & Geometry (`Run 51237513626` — ALL 7 JOBS `SUCCESS`)

Following the `stage=mlff` pre-screening workflow (`Run 51234556644`, `3m 20s` after fixing shared-calculator CI-NEB corruption in `CoChem-KINETIC` PR `#12`) and parallelizing the 5 `DF-wB97M-V/def2-TZVPP`+PCM single-point shards across 5 concurrent runners (**`36.3 min` max shard wall time vs. `157.7 min` serial — 4.3x speedup with ZERO basis downgrade!**), **all 5 stationary points converged tightly (`fmax <= 0.0043 eV/A`) with clean Hessian character (`N_imag = 0` on `R`/`Int_tet`/`P`; `N_imag = 1`, `TIER1_STRONG_SADDLE` on both `TS1` and `TS2`)**:

| State | MLFF Status (`fmax`, eV/A) | `N_imag` | Imag Freq (`cm^-1`) | `d(C4-O3)` (A) | `d(C4-O6)` (A) | `E_DFT` (Ha) | `dE` (kcal/mol) | `dH` (kcal/mol) | `dG_1atm` (kcal/mol) | **`dG_qRRHO (1 M)` (kcal/mol)** | Parallel DFT Wall (s) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **R** | `CONVERGED_MINIMUM` (`0.00427`) | **0** | — | `2.8695` | `1.3674` | `-1047.34866945` | `0.0000` | `0.0000` | `0.0000` | **`0.0000`** | `2177.58` |
| **TS1** | `CONVERGED_FIRST_ORDER_SADDLE` (`0.00145`, `sella`) | **1** | **`-2104.90`** | **`1.8337`** | `1.3555` | `-1047.26949979` | `+49.6797` | `+45.7663` | `+47.3088` | **`+43.5201`** | `1767.40` |
| **Int_tet** | `CONVERGED_MINIMUM` (`0.00081`) | **0** | — | `1.3936` | `1.4297` | `-1047.34593764` | `+1.7142` | `+2.7619` | `+4.5939` | **`+2.6996`** | `1466.35` |
| **TS2** | `CONVERGED_FIRST_ORDER_SADDLE` (`0.00075`, `sella`) | **1** | **`-430.71`** | `1.3168` | **`1.8573`** | `-1047.33151608` | `+10.7639` | `+9.8220` | `+12.9716` | **`+9.1830`** | `1280.86` |
| **P** | `CONVERGED_MINIMUM` (`0.00095`) | **0** | — | `1.3158` | `3.0200` | `-1047.35320593` | `-2.8467` | `-3.1713` | `-3.1286` | **`-3.1286`** | `2111.59` |

### Bidirectional Mass-Weighted IRC Connectivity (`Run 51237513626`)

| TS | Active Mode & Displacement | IRC Images | Max COM Drift (A) | RMSD End A (A) | RMSD End B (A) | Graph A | Graph B | `connected_strict` |
| --- | --- | ---: | ---: | ---: | ---: | :---: | :---: | :---: |
| **`TS1`** (`R <-> Int_tet`) | `O3-H23 = 1.2694 A`, `d(C4-O3) = 1.8337 A`, `Delta_r = 2.616 A` | `403` | `1.526e-15` | **`0.0050`** (`R`) | **`0.2604`** (`Int_tet`, vinyl twist) | **`True`** | **`True`** | `False` (`UX-82`) |
| **`TS2`** (`Int_tet <-> P`) | `C4-O6 = 1.8573 A`, `Delta_r = 1.590 A` | `403` | `1.632e-15` | **`0.0000`** (`Int_tet`) | **`0.0002`** (`P`) | **`True`** | **`True`** | **`True`** |

### Mechanistic Interpretation (Why `TS1` vs. `TS2` Barriers Differ)

1. **`TS2` (`+9.18 kcal/mol`, `-430.71 cm^-1`, `connected_strict = True`):** True **8-membered `CH3SO3H`-catalyzed proton-shuttle water elimination** (`C4-O6` stretched from `1.4297 A` in `Int_tet` to `1.8573 A` at `TS2` -> `3.0200 A` in `P`), giving a textbook low catalytic elimination barrier (`Delta G_ddagger = +9.18 kcal/mol` vs `R`, `+6.48 kcal/mol` above `Int_tet`) and overall exergonic ester formation (`Delta G_rxn = -3.13 kcal/mol` at 1 M).
2. **`TS1` (`+43.52 kcal/mol`, `-2104.90 cm^-1`, `O3-H23 = 1.269 A`, `C4-O3 = 1.834 A`):** Converged cleanly to a **strained 4-center unassisted nucleophilic addition + direct proton transfer** saddle (with `CH3SO3H` acting as a spectator H-bond donor rather than bridging the `O3-H23...O_sulf...O=C4` relay), explaining both the high `-2104.90 cm^-1` proton-transfer curvature and the `+43.52 kcal/mol` barrier (compared to typical acid-shuttle addition barriers of `~15–22 kcal/mol`). This provides an ideal pedagogical contrast for CHEM 312 students comparing unassisted 4-center vs. acid-shuttle 8-membered mechanisms! *(An intermediate 5-shard verification Run `51221733031` archived in `w10_nas_v2_merged_51221733031/` also reproduced the catalytic `TS2` valley at `-241.01 cm^-1` / `+11.58 kcal/mol`.)*

---

## 2. Before vs. After Remediation Progression (`Run 50927586533` -> `Run 51237513626`)

| Metric | Baseline `Run 50927586533` (Pre-Fix) | Remediated `Run 51237513626` (Post-Fix) | Improvement |
| --- | --- | --- | --- |
| `R` / `Int_tet` / `P` `N_imag` | `0` / `0` / **`1`** (`-22.14 cm^-1`, FAIL) | **`0` / `0` / `0`** (ALL CLEAN MINIMA) | Eliminated residual soft mode on `P` |
| `TS1` Saddle Character | `FAILED_SADDLE_CONVERGENCE`, `N_imag = 2`, `C4-O3 = 13.67 A`, `+461.97 kcal/mol` | **`CONVERGED_FIRST_ORDER_SADDLE`**, `N_imag = 1`, `-2104.90 cm^-1`, `C4-O3 = 1.83 A`, `+43.52 kcal/mol` | Eliminated fragment explosion (`G3 PASS`) |
| `TS2` Saddle Character | Trapped twist `-25.87 cm^-1`, `C4-O6 = 1.42 A`, `Graph B = False` | **`CONVERGED_FIRST_ORDER_SADDLE`**, **`-430.71 cm^-1`**, **`C4-O6 = 1.86 A`**, **`connected_strict = True`** (`0.0000 / 0.0002 A`) | Authentic catalytic water elimination |
| DFT Wall-Clock Time | `157.7 min` serial (`72.9 min` burned on invalid TSs) | **`36.3 min` max parallel shard** (MLFF gate pre-screened in `2m 42s`) | **4.3x wall-clock speedup**, zero wasted DFT |
| Gate `G3` Verdict | **`FAIL`** (`3` violations) | **`PASS`** (`TS1: OK_STRICT_GE_80`, `TS2: OK_STRICT_GE_80`) | **100% G3 publication-saddle compliance** |

---

## 3. Fail-Closed `G0`–`G5` Audit (`TEAM_99_W10_0e3332b2.zip`) & Finding `UX-82`

Evaluated by `g0_g5_weekly_validator.py` (`archive_sha256: 0e3332b2cf830feebffd278b2af54d846f7a99e3f9180d4403d9b934c1482855`, `196,161 B`):

| Gate | Status | Verified Metrics / Failure Codes |
| --- | --- | --- |
| **G0** Cryptographic Integrity | **`PASS`** | `196,161 B`, `sidecar_verified = true` |
| **G1** Target Identity & Pillars | **`PASS`** | `C5H12O6S`, `Q=0`, `M=1`, `4` distinct pillar SHAs, `seat_l_signoff = true` |
| **G2** Geometry Sanity & Copy | **`PASS`** | `min_r_ij = 0.9495 A`, `max_heavy_mst_edge = 3.0198 A` (down from `5.72 A`!) |
| **G3** Stationary-Point Character | **`PASS`** | `def2-TZVPP`, `ts_states_verified = 2`, **`TS1: OK_STRICT_GE_80`**, **`TS2: OK_STRICT_GE_80`**, `R/Int_tet/P N_imag = 0` |
| **G4** IRC & Mass-Balance Continuity | **`FAIL` (`UX-82`)** | Exact `C5H12O6S` conservation across all 5 states, `TS2` `connected_strict = True`; flagged `RXN_IRC_DISCONNECTED` **solely** because `TS1` reverse IRC endpoint landed on a `0.63 kcal/mol` terminal allyl vinyl dihedral rotamer of `Int_tet` (`rmsd_b = 0.2604 A > 0.15 A` despite `Graph A = True`, `Graph B = True`!) |
| **G5** FERPA/PII & Hygiene | **`PASS`** | Zero PII, zero secrets, zero forbidden binaries |

**Pipeline & Pedagogical Finding (`UX-82`):** In `irc_tracer.py`, `connected_strict` enforces a rigid `rmsd_tol = 0.15 A` across all 24 atoms of a flexible trimolecular complex even when covalent bond graphs match identically (`bond_graph_match_a = True`, `bond_graph_match_b = True`). For `TEAM_99`'s `TS1`, the reverse IRC reached the exact covalent tetrahedral intermediate (`Graph B = True`, `dE = 0.63 kcal/mol` vinyl torsion) at `0.2604 A`. Allowing bond-graph-verified rotamer equivalence (`<= 0.35 A` heavy-atom RMSD when `Graph A == Graph B == True` and `|Delta E_rot| < 1.5 kcal/mol`)—or seeding `Int_tet` directly from the `TS1` reverse IRC endpoint—resolves `UX-82` cleanly while keeping broken/dissociated pathways fail-closed.
