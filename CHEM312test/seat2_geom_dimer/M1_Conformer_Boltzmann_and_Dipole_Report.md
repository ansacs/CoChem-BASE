# M1 Conformer, Boltzmann & Dipole Report (`TEAM_99` / `CHEM312test_S2`)

> **PROVENANCE:** Real GitHub Actions M1 Run `50926833908` (`ansacs/CoChem-BASE`, `student_conformers.yml`, commit `da6c9fdb53bbae691f3dadb2c46c2d14f84280b1`) | **Status:** `PASSED` (`HANDOFF_EXIT=0`, `n_imaginary_modes=0` across all 5 refined minima) | **OWN-118 Notice:** All values below are computed quantum outputs from the staged artifact; experimental TTU CP-FTMW rotational constants remain **`PENDING_TTU_CPFTMW`**.

---

## 1. Run Provenance & Computational Settings

- **Input Structure:** `examples/student_inputs/CHEM312test_allyl_formate.xyz` (`prop-2-en-1-yl formate`, `C4H6O2`, 12 atoms, `Q=0`, `M=1`)
- **Staged Artifact Directory:** `CHEM312test/seat2_geom_dimer/m1_conformers_artifact/staged/e90b2f0e5433b9d46bc007ee10756aa0f70d7694035f20fd46efe200643d64d3/`
- **Workflow & Wall Time:** `student_conformers.yml` — **`2h 02m 38s`** wall time (`4-seed CREST 3.0.2` `--gfn2 --legacy --nocross` took `4 min 34.08 s` on Seed 0; 5 PySCF optimizations + Hessians consumed `~118 min`, ~`23.6 min`/conformer)
- **DFT Level of Theory:** `B3LYP-D3BJ/def2-TZVP`, gas phase (`solvation=gas`), PySCF `2.14.0`, `grid_level=5`, `frequencies=true`, `energy_window_kcal_mol=6.0`, `max_refine=5`, `mass_convention=monoisotopic_principal_isotope` (`C=12.0`, `O=15.994915`, `H=1.007825` amu)
- **Boltzmann Basis (`boltzmann_summary.json`):** `G_298` (QRRHO) at `298.15 K` and `E_0 = E_elec + ZPE` at `2.0 K`

---

## 2. Full Table of All 5 DFT-Refined Conformers (`B3LYP-D3BJ/def2-TZVP`)

### 2A. Energies, Relative Energies & Dihedral Angles

| Conformer | Source CREST Isomer | Family | `E_crest` (Ha) | `E_DFT` (Ha) | `ZPE` (Ha) | `E_0` (Ha) | `G_298` (Ha) | `dE_DFT` (kcal/mol) | `dE_0` (kcal/mol) | `dG_298` (kcal/mol) | `C=C-C-O` (deg) | `C-C-O-C` (deg) | `C-O-C=O` (deg) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`conf-005`** *(global min)* | `crest-005` | Family II (skew-gauche-cis) | -19.71480340 | -306.60260093 | 0.09538399 | -306.50721694 | -306.53734407 | **0.0000** | **0.0000** | **0.0000** | +116.83 | +81.96 | -0.60 |
| `conf-002` | `crest-002` | Family I (syn-gauche-cis, `-`) | -19.71482073 | -306.60191224 | 0.09522095 | -306.50669129 | -306.53679383 | +0.4322 | +0.3299 | +0.3453 | +0.33 | -96.00 | -1.24 |
| `conf-001` | `crest-001` | Family I (syn-gauche-cis, `+`) | -19.71482074 | -306.60191227 | 0.09522103 | -306.50669124 | -306.53679362 | +0.4321 | +0.3299 | +0.3454 | -0.35 | +96.00 | +1.24 |
| `conf-004` | `crest-004` | Family I (syn-gauche-cis, `+`) | -19.71482073 | -306.60191226 | 0.09522105 | -306.50669121 | -306.53679360 | +0.4322 | +0.3299 | +0.3454 | -0.34 | +96.00 | +1.24 |
| `conf-003` | `crest-003` | Family I (syn-gauche-cis, `-`) | -19.71482073 | -306.60191241 | 0.09522173 | -306.50669067 | -306.53679305 | +0.4321 | +0.3302 | +0.3458 | +0.43 | -96.06 | -1.24 |

All 5 refined structures converged with `n_imaginary_modes = 0` (`is_true_minimum = true`, `saddle_escape_attempted = false`). Notice that CREST-GFN2-xTB misordered Family I (`-19.71482074 Ha`) slightly below Family II (`-19.71480340 Ha`, by `0.011 kcal/mol`), whereas `B3LYP-D3BJ/def2-TZVP` cleanly establishes **Family II (`conf-005`) as the true global minimum** by `0.432 kcal/mol` (`E_elec`), `0.330 kcal/mol` (`E_0`), and `0.345 kcal/mol` (`G_298`).

### 2B. Rotational Constants, Principal Dipoles & Raw vs. Corrected Boltzmann Weights

| Conformer | `A_e` (MHz) | `B_e` (MHz) | `C_e` (MHz) | `B_e+C_e` (MHz) | `mu_a` (D) | `mu_b` (D) | `mu_c` (D) | `mu_total` (D) | Raw `w(298.15 K)` | Raw `w(2.0 K)` | Corrected `w(298.15 K)` *(1:1 C1)* | Corrected `w(2.0 K)` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **`conf-005`** | 9358.08 | 2078.12 | 1874.11 | 3952.23 | 1.4012 | 1.3151 | 0.1590 | 1.9283 | **30.93%** (`0.309340`) | **100.00%** (`1.000000`) | **64.17%** (`0.641704`) | **100.00%** (`1.000000`) |
| `conf-002` | 6969.37 | 2439.24 | 2286.86 | 4726.10 | 1.2961 | 1.1190 | 0.8089 | 1.8938 | 17.27% (`0.172720`) | `9.04e-37` | **35.83%** (`0.358296`, Family I sum) | `0.00%` (`~9e-37`) |
| `conf-001` | 6968.91 | 2439.45 | 2286.92 | 4726.37 | 1.2960 | 1.1193 | 0.8088 | 1.8938 | 17.27% (`0.172683`) | `8.98e-37` | *(duplicate/enantiomer of `conf-002`)* | — |
| `conf-004` | 6968.97 | 2439.41 | 2286.93 | 4726.34 | 1.2960 | 1.1192 | 0.8089 | 1.8938 | 17.27% (`0.172679`) | `8.93e-37` | *(duplicate/enantiomer of `conf-002`)* | — |
| `conf-003` | 6971.35 | 2438.83 | 2286.49 | 4725.32 | 1.2965 | 1.1182 | 0.8097 | 1.8939 | 17.26% (`0.172578`) | `8.21e-37` | *(duplicate of `conf-002`)* | — |

**Boltzmann Weight Note:** Both Family II (`conf-005`) and Family I (`conf-001..004`) belong to chiral point group $C_1$ and therefore both exist as enantiomeric pairs ($g = 2$). Using one unique representative per conformer family (equivalently $g = 2$ for both $C_1$ families) gives **`64.17%` (`conf-005`) vs. `35.83%` (Family I)** at `298.15 K`. If Family I were weighted with $g = 2$ (two enantiomers) against a single-copy $g = 1$ count for `conf-005` (without doubling `conf-005` for its missing enantiomer `crest-006/007`), `conf-005` would sit at `47.24%` (`0.472433`) vs. `52.76%` (`0.527567`). In either accounting, the raw pipeline output (`30.93%` for `conf-005`, `69.07%` for 4 copies of Family I) severely misrepresents the 298.15 K conformer distribution. At the `2.0 K` supersonic-jet rotational temperature, `conf-005` accounts for **`100.00%`** of the refined two-family pool (`k_B T = 0.00397 kcal/mol << 0.330 kcal/mol`).

**Microwave Dipole Profile (`conf-005`):** Strongly active in both $a$-type (`mu_a = 1.4012 D`) and $b$-type (`mu_b = 1.3151 D`) transitions, with weak $c$-type intensity (`mu_c = 0.1590 D`, `mu_total = 1.9283 D`).

---

## 3. All 15 CREST-GFN2-xTB Candidates (`isomers/crest-001..015.xyz`)

From `crest_multiseed_summary.json` and `ranking.json`, 4 CREST seeds (`20261202`, `20262211`, `20263220`, `20264229`) generated `17` raw conformers; Stage-B deduplication removed only `2`, leaving `15` retained entries (`Chao-Jost coverage_estimate = 0.3064`, `status = BUDGET_CAPPED`):

| CREST Isomers | Seed IDs | Conformer Family | `E_crest` (Ha) | `A` (MHz) | `B` (MHz) | `C` (MHz) | `B+C` (MHz) | `C=C-C-O` / `C-C-O-C` / `C-O-C=O` (deg) | DFT Status (`max_refine=5`) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `crest-001..004` | `[3]`, `[0]`, `[1]`, `[2]` | **Family I** (syn-gauche-cis) | -19.71482074..-73 | ~6717–6730 | ~2583–2589 | ~2364–2367 | ~4946–4955 | ~0 / +-90 / +-1.9 | Refined x4 (`conf-001..004`) |
| `crest-005..007` | `[1]`, `[0]`, `[2,3]` | **Family II** (skew-gauche-cis) | -19.71480340..-39 | ~10268–10278 | ~1980–1981 | ~1822–1823 | ~3802–3804 | +-125 / +-90 / +-1.2 | Only `crest-005` refined (`conf-005`) |
| `crest-008..010` | `[1]`, `[2,3]`, `[0]` | **Family III** (skew-anti-gauche-cis) | -19.71478878..-75 | ~6760–6762 | ~2592 | ~2081 | ~4672–4673 | +123 / -86.5 / -1.55 | **Evicted** (ranks 8–10 > 5) |
| **`crest-011`** | `[2]` | **Extended all-anti** (trans-trans-cis) | -19.71342032 | **15449.55** | **1680.28** | **1530.09** | **3210.37** | -178.8 / +178.2 / +0.0 | **Evicted** (rank 11 > 5) |
| `crest-012..013` | `[3]`, `[0]` | Gauche-gauche-cis | -19.71298966..-45 | ~7020–7040 | ~2512–2515 | ~2299–2306 | ~4811–4821 | +62 / +72 / +0.6 | Evicted (ranks 12–13 > 5) |
| `crest-014` | `[0]` | Gauche-anti-cis | -19.71174910 | 13917.74 | 1820.52 | 1687.27 | 3507.79 | +63.1 / +168.1 / +0.1 | Evicted (rank 14 > 5) |
| `crest-015` | `[2]` | Skew-syn-cis | -19.71040064 | 6232.85 | 2972.55 | 2211.60 | 5184.16 | +107.0 / +5.3 / +1.1 | Evicted (rank 15 > 5) |

---

## 4. Scientific Analysis of the Stage-B Multi-Seed Deduplication Bug

`crest_multiseed_summary.json` documents the Stage-B deduplication rule:
`energy_tol_kcal_mol = 0.05` **AND** `rot_const_rel_tol = 0.001` (`0.1%`) **AND** `rmsd_tol_angstrom = 0.125 A`.

Direct Kabsch RMSD and rotational-constant measurements on `isomers/crest-001..004.xyz` prove **three compounding failure modes** that allowed 4 copies of Family I to survive Stage-B deduplication:

1. **Over-tight rotational constant tolerance (`|dA|/A = 0.157% > 0.10%`):** `crest-001` (`seeds=[3]`) and `crest-004` (`seeds=[2]`) are the **same enantiomer** with all-atom Kabsch `direct_rmsd = 0.0019 A` (`heavy direct_rmsd = 0.0021 A`) and `|dE| = 0.000006 kcal/mol`, yet failed the `AND`ed gate solely because `A` differed by `10.55 MHz / 6729.66 MHz = 0.157%` (`> 0.10%` threshold).
2. **No mirror-image (enantiomer) alignment check (`det = -1`):** `crest-002` (`seeds=[0]`) is the exact mirror enantiomer of `crest-001` (`all-atom direct_rmsd = 1.2246 A`, but **`all-atom mirror_rmsd = 0.0024 A`**, `heavy mirror_rmsd = 0.0025 A`). Proper-rotation-only RMSD treats enantiomeric pairs of achiral-in-solution $C_1$ conformers as distinct geometries.
3. **Hydrogen-atom index permutation sensitivity:** `crest-003` (`seeds=[1]`) has identical backbone dihedrals (`+0.43 / -96.06 / -1.24 deg` at DFT) and **`heavy mirror_rmsd = 0.0021 A`** relative to `crest-001`, yet all-atom `mirror_rmsd = 1.0443 A` because RDKit/CREST seed 1 permuted methylene/vinyl H atom indices relative to seed 3.

### Downstream Scientific & Resource Impact

- **~95 min Wasted CPU:** `conf-001..004` occupied 4 of the 5 `max_refine=5` PySCF `B3LYP-D3BJ/def2-TZVP` optimization + Hessian slots (~`94.5 min` of the `122.6 min` total wall time) refining the exact same Family I minimum 4 times.
- **Distorted 298.15 K Boltzmann Populations:** Quadruple-counting Family I artificially depressed global minimum `conf-005` from **`64.17%`** (equal $g=2$ $C_1$ pairs, or `47.24%` if $g_{\text{FamI}}=2$ vs. $g_{\text{conf-005}}=1$) down to **`30.93%`**.
- **Eviction of Key Rotational Conformers Outside `max_refine=5`:** Ranks 6–7 (`crest-006/007`, enantiomers of `conf-005`) plus genuinely distinct **Conformer Family III (`crest-008..010`, `E_crest = -19.714789 Ha`, `B+C ~ 4672 MHz`)** and the **extended all-anti conformer `crest-011` (`A = 15449.55, B = 1680.28, C = 1530.09, B+C = 3210.37 MHz`)** were pushed beyond `max_refine=5` and received no DFT refinement. Crucially, `crest-011`'s `B+C = 3210.37 MHz` matches the True & Bohn (1977) low-resolution microwave (LRMW) extended-conformer assignment (`B+C = 3298(3) MHz`), demonstrating that fixing Stage-B deduplication (enantiomer + heavy-atom symmetry RMSD, and relaxed/decoupled rotational tolerance) would recover both Family III and `crest-011` within the existing `max_refine=5` budget.
