# CHEM 312L M3 Week 10 NAS Reaction Profile Report (`CHEM312test_S3`)

- **Team / Student Handle:** `CHEM312test` (`team_id=TEAM_99`) | `CHEM312test_S3` (Seat 3)
- **Reaction System:** `R -> TS1 -> Int_tet -> TS2 -> P` (Q = 0, M = 1, `C5H12O6S`, 24 atoms; acid-shuttle esterification of allyl alcohol + formic acid + `CH3SO3H` catalyst surrogate)
- **Workflow Run Provenance:** `06_aimnet2_neb_pyscf_rxn_profile.yml` Run `50927586533` (`pathway_mode=stepwise_5pt`, `input_mode=5pt_explicit`, `cochem-kinetic` rev `5aee52b4580d7a796645e51cc6c55fe3130eb205`, total workflow wall time `2h 46m 31s`, `HANDOFF_EXIT=0`)
- **DFT Level:** `DF-wB97M-V/def2-TZVPP` (`nlc=vv10`, `disp=none`, `grid_level=4`, `nlc_grid_level=2`) + `PCM(acetonitrile, eps=35.688)`, `551` AOs, `106` electrons (`PySCF 2.14.0`, `pyscf-dispersion 1.7.0`)
- **Standard State & Phase Caveat:** `298.15 K`, `1.0 atm`, `1M_solution` (`+1.8943 kcal/mol` 1 atm -> 1 M shift); gas-phase AIMNet2 MLFF geometries + C-PCM single-point teaching approximation.
- **Weekly Gate Verdict (`TEAM_99_W10_4cdc1e7c.zip`):** **`ACTION-REQUIRED`** (`G3 FAIL` -> `TIER_65_PI_ASSISTED_REMEDIATION`, `pes_trigger_manifest: null`).

---

## 1. Stationary-Point Thermochemical & Geometric Table (`Run 50927586533`)

While the minimum-to-minimum reaction thermodynamics (`R = 0.0000` -> `Int_tet = +3.7790` -> `P = -4.0880 kcal/mol`) are chemically sound for an overall exergonic Fischer esterification passing through a low-lying tetrahedral orthoformate intermediate, **both transition states (`TS1`, `TS2`) and product (`P`) failed stationary-point quality checks** in the MLFF stage (`mlff_stage.json`):

| State | MLFF Status (`fmax`, eV/A) | `N_imag` | Imag Freq (`cm^-1`) | `d(C4-O3)` (A) | `d(C4-O6)` (A) | `E_DFT` (Ha) | `dE` (kcal/mol) | `dH` (kcal/mol) | `dG_RRHO` (kcal/mol) | `dG_1M` / `dG_qRRHO` (kcal/mol) | DFT Time (s) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **R** | `CONVERGED` (`0.00295`) | 0 | — | 3.0341 | 1.3232 | -1047.3537667708 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 1767.198 |
| **TS1** | `FAILED_SADDLE_CONVERGENCE` (`0.12053`, `eckart_prfo`) | **2** | **-1717.05**, `-98.54` (`-7.12` soft) | **13.6671** | 1.2260 | -1046.5858178769 | +481.8952 | +474.7720 | +456.3036 | **+461.9735** | 2759.903 |
| **Int_tet** | `CONVERGED` (`0.00449`) | 0 | — | 1.3721 | 1.4414 | -1047.3487940002 | +3.1205 | +4.1298 | +3.7111 | **+3.7790** | 1584.483 |
| **TS2** | `CONVERGED_FIRST_ORDER_SADDLE` (`0.00185`, `sella_internal`) | 1 | **-25.87** | 1.3774 | 1.4245 | -1047.3441551537 | +6.0314 | +6.7382 | +5.6572 | **+5.2402** | 1614.772 |
| **P** | `CONVERGED` (`0.00491`) | **1** | **-22.14** | 1.3176 | 3.6854 | -1047.3599971778 | -3.9096 | -5.0799 | -4.0878 | **-4.0880** | 1737.356 |

### Detailed Diagnostic Breakdown

1. **`R` & `Int_tet` (Valid Minima):** Both converged cleanly (`fmax < 0.0045 eV/A`, `N_imag = 0`, `min_r_ij >= 0.962 A`). `C4-O3` contracts from `3.0341 A` (`R`) to `1.3721 A` (`Int_tet`), and `C4-O6` elongates from `1.3232 A` to `1.4414 A` (`dG_1M(Int_tet) = +3.7790 kcal/mol`).
2. **`TS1` (Catastrophic MLFF Saddle Divergence):**
   - `sella_internal` failed (`fmax = 0.4776 eV/A`, `N_imag = 6`), triggering fallback `eckart_prfo` (`60` steps, `90.611 s`), which terminated unconverged (`fmax = 0.1205 eV/A`, `gradient_converged = false`, `N_imag = 2`: `-1717.05` and `-98.54 cm^-1`, active mode `H13-H17 = 2.367 A`).
   - During NEB/saddle search the allyl alcohol fragment dissociated (`d(C4-O3) = 13.6671 A`, `min_r_ij = 0.8491 A` on `O6-H19`), raising `E_DFT` by `+481.90 kcal/mol` (`dG_1M = +461.9735 kcal/mol`).
   - Bidirectional IRC (`403` images, `48.829 s`) failed connectivity (`connected_strict = False`, `connected_rmsd = False`, `rmsd_a = 2.2640 A`, `rmsd_b = 4.9014 A`, `bond_graph_match_a = False`, `bond_graph_match_b = False`).
3. **`TS2` (Trapped Conformational Twist on `Int_tet`):**
   - `sella_internal` converged tightly (`fmax = 0.00185 eV/A`, `30` steps, `5.21 s`) onto a flat `-25.87 cm^-1` torsional mode (`C2-O10 = 3.960 A`) directly on the `Int_tet` geometry (`d(C4-O3) = 1.3774 A`, `d(C4-O6) = 1.4245 A`) rather than `C4-O6` water departure (`+5.2402 kcal/mol`).
   - Bidirectional IRC (`91` images, `6.841 s`) confirmed broken product connectivity (`bond_graph_match_a = True` to `Int_tet`, `bond_graph_match_b = False`, `connected_strict = False`, `rmsd_a = 0.9572 A`, `rmsd_b = 0.9169 A`).
4. **`P` (Residual Soft Torsion):** Product complex converged in geometry (`d(C4-O3) = 1.3176 A`, `d(C4-O6) = 3.6854 A`, `dG_1M = -4.0880 kcal/mol`) but retained one soft `-22.14 cm^-1` mode (`S8-H16 = 3.908 A`), violating `n_imag == 0` for a true minimum.
5. **CPU Budget Impact:** Total DFT wall time across all 5 states was `9,463.7 s` (`157.7 min` out of the `180 min` Actions cap), of which **`4,374.7 s` (`72.9 min`, `46.2%` of DFT runtime)** was burned evaluating `DF-wB97M-V/def2-TZVPP`+PCM single points on the invalid `TS1` and `TS2` structures.

---

## 2. Fail-Closed `G0`–`G5` Weekly Validator Audit (`TEAM_99_W10_4cdc1e7c.zip`)

`scripts/g0_g5_weekly_validator.py` (`TEAM_99_W10_VALIDATION_REPORT.json`, `archive_sha256 = 4cdc1e7c8f1cb17a1bb5d0c087d3c61b08381a15ebb675957ff9d5740ab066db`) cleanly intercepted the broken reaction profile before downstream compute:

| Gate | Status | Key Metrics / Failure Codes |
| --- | --- | --- |
| **G0** Cryptographic & Bundle Integrity | `PASS` | `175,468 B`, `sidecar_verified = true` |
| **G1** Target Identity & Pillar Rotation | `PASS` | `C5H12O6S`, `Q=0`, `M=1`, `4` distinct pillar SHAs, `seat_l_signoff = true` |
| **G2** Geometry Sanity & Copy Screen | `PASS` | `min_r_ij = 0.8491 A`, `max_heavy_mst_edge = 5.7169 A` (note: bridging MsOH masked the `13.67 A` `C4-O3` dissociation in `TS1`) |
| **G3** Stationary-Point Character | **`FAIL`** | `MINIMUM_HAS_IMAGINARY_MODES` (`P` `n_imag=1`), `TS_INVALID_IMAGINARY_MODE_COUNT` (`TS1` `n_imag=2`), `TS_IMAGINARY_FREQ_TOO_SMALL` (`TS2` `|-25.87| < 50.0 cm^-1`) |
| **G4** IRC & Mass-Balance Continuity | `PASS` | `stepwise_5pt`, `5` states present (note: `G4` did not check `IRC connected_strict = False`) |
| **G5** FERPA/PII & Hygiene | `PASS` | Zero PII, zero secrets, zero forbidden binaries |

**Outcome:** `overall_status = ACTION-REQUIRED`, `rubric_tier = TIER_65_PI_ASSISTED_REMEDIATION`, **`pes_trigger_manifest = null`** — protecting Colab GPU and AETHERDESK `ORCA 7.0.0` `DLPNO-CCSD(T1)` resources from running on exploded/non-saddle geometries.

---

## 3. Concrete Remediation Plan (Students & Pipeline Maintainers)

1. **Fast MLFF-First Iteration (`stage = mlff`):** Students should run `06_aimnet2_neb_pyscf_rxn_profile.yml` with `stage: mlff` first (`~3–5 min` wall time vs `166.5 min` for `stage: all`) to verify `N_imag == 0` on `R`/`Int_tet`/`P`, `N_imag == 1` (`|imag_freq| >= 50 cm^-1`) on `TS1`/`TS2`, and `connected_strict == True` before committing `2.5+ h` of DFT CPU.
2. **Pre-Seed Explicit Acid-Shuttle TS Guesses (`TS1.xyz`, `TS2.xyz`) & Tighten `P`:**
   - For `P` (`-22.14 cm^-1`), displace along the soft mode (`±0.10 A`) and re-optimize with AIMNet2 until `n_imag == 0`.
   - For `TS1` and `TS2`, provide constrained MMFF94 / xTB scan guesses (`TS1.xyz` with `C4-O3 ~ 1.9–2.1 A` and `O3-H17...O_sulf` proton shuttle; `TS2.xyz` with `C4-O6 ~ 1.9–2.1 A` and `H23` proton transfer from `O11` to `O6`) so CI-NEB/Sella stays on the concerted acid-shuttle valley.
3. **Pipeline Fail-Closed DFT Gate (Maintainer Fix):** Gate the `DF-wB97M-V` stage inside `cochem-kinetic` on `is_first_order_saddle && gradient_converged && |imag_freq| >= 50.0 && connected_strict` (unless an explicit diagnostic flag overrides), preventing `~73 min` of wasted DFT CPU and preventing `stationary_table.md` from printing `Status: CONVERGED` on `FAILED_SADDLE_CONVERGENCE` states.
