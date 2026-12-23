# CHEM 312L M4 Colloquium Poster & Integrated Research Synthesis — Allyl Formate (`TEAM_99`)

- **Course & Collaborators:** Cumberland University CHEM 312L Organic Chemistry II Lab, partnering with Tennessee Tech University (external supersonic-jet CP-FTMW rotational spectroscopy collaborator)
- **Team / Author Handle:** `TEAM_99` (`CHEM312test`) | Capstone Synthesis by `CHEM312test_S1` (Seat 1) with `CHEM312test_S2`, `CHEM312test_S3`, `CHEM312test_SeatL`
- **Target System:** Allyl formate (`prop-2-en-1-yl formate`, `C4H6O2`, 12 atoms, `C=CCOC=O`, `Q=0`, `M=1`) | Formyl-$d_1$ `DCOOCH2CH=CH2` | 1:1 `AllylFormate...H2O` (`C4H8O3`, 15 atoms) | 1:1 `AllylFormate...CO2` (`C5H6O4`, 15 atoms) | Week 10 `CH3SO3H`-shuttle esterification (`C5H12O6S`, 24 atoms)
- **Scientific Integrity Policy (`OWN-118`):** Every computational metric below comes directly from verified GitHub Actions artifacts (`ansacs/CoChem-BASE`). All unmeasured wet-lab synthesis, ATR-FTIR, GC-MS, and TTU microwave observables remain **`PENDING_WET_LAB_BENCH`** or **`PENDING_TTU_CPFTMW`**.

---

## Poster Header: End-to-End `CoChem-BASE` v1.2.1 Publication-Tier Campaign Ledger

| Milestone / Stage | Workflow & Run ID | Method / Basis (Zero Downgrades) | Wall Time | Weekly `G0–G5` Gate Verdict |
| --- | --- | --- | ---: | --- |
| **Stage 0 Smoke** (`ethanol.xyz`) | `student_conformers.yml` (`50924862555`) | `r2SCAN-D4/def2-SVP` | `12m 16s` | Baseline PASS (`13` confs, `N_imag=0`) |
| **M1 Conformers** (`C4H6O2`, 12 at) | `student_conformers.yml` (`50926833908`) | `B3LYP-D3BJ/def2-TZVP` | `2h 02m 38s` | **`W03 PASS`** (`TIER_100_AUTONOMOUS_PASS`, `TEAM_99_W03_9cbc72b0.zip`) |
| **M3 6-Shard GVPT2** (`conf-005`) | `05_gvpt2_6shard_anharmonic.yml` (`50947522708`) | `B3LYP-D3BJ/def2-TZVP` (`dq=0.04`) | `3h 55m 33s` (`1,142` r-min) | **`W07 PASS`** (`TIER_100_AUTONOMOUS_PASS`, `TEAM_99_W07_8ef35c55.zip`) |
| **M3 W10 NAS (Remediated v2)** (`C5H12O6S`, 24 at) | `06_aimnet2_neb_pyscf_rxn_profile.yml` (**`51237513626`**) | `DF-wB97M-V/def2-TZVPP` + `PCM(MeCN)` (`5` parallel shards) | **`36m 18s` max shard** (`2m 42s` MLFF) | **`W10 G0/G1/G2/G3/G5 PASS`** (`TS1` & `TS2` `OK_STRICT_GE_80`; `G4` `UX-82` vinyl twist, `TEAM_99_W10_0e3332b2.zip`) |
| **M3 `H2O` Dimer BSSE** (`C4H8O3`, 15 at) | `04_crest_nci_dimer_bsse.yml` (`50956489069`) | `B3LYP-D3BJ/def2-TZVP` opt + `wB97M-V/def2-TZVP` CP | `1h 33m 36s` | **`W11-H2O PASS`** (`TIER_100_AUTONOMOUS_PASS`, `TEAM_99_W11_e5ad1ecc.zip`) |
| **M3 `CO2` Dimer BSSE** (`C5H6O4`, 15 at) | `04_crest_nci_dimer_bsse.yml` (**`51217279575`**) | `r2SCAN-D4/def2-TZVP` opt + **`wB97M-V/def2-TZVPD`** CP | `2h 49m 50s` (`shard 1`, `N_imag=0`) | **`W11-CO2 G0/G1/G3/G4/G5 PASS`** (`partner_id=CO2` fixed!; `G2` `UX-83` CREST tail frames, `TEAM_99_W11_72a3ea34.zip`) |
| **M4 SPCAT 8–18 GHz** (`T_rot=2.0 K`) | `07_spcat_8_18ghz_prediction.yml` (`50983635298`) | `calpgm_spcat` (Watson A, `B_0`) | `45s` | **`W13 PASS`** (`TIER_100_AUTONOMOUS_PASS`, `TEAM_99_W13_bfd2568f.zip`) |

---

## Panel 1: Literature Gap & M1 Conformational Landscape (`Run 50926833908`)

- **Verified Literature Anchor & Gaps:** True & Bohn (1977, *J. Phys. Chem.* 81, 1671, DOI `10.1021/j100532a014`) observed a single low-resolution microwave (LRMW) band series for allyl formate (`B + C = 3298(3) MHz`, assigned to an extended *cis* `EG` rotamer). High-resolution supersonic-jet CP-FTMW constants ($A_0, B_0, C_0$, quartics) for parent allyl formate, formyl-$d_1$ `DCOOCH2CH=CH2`, `AllylFormate...H2O`, and `AllylFormate...CO2` remain unmeasured (`12` verified DOIs in `M1_Lit_Stoichiometry_Safety.md`).
- **M1 DFT Global Minimum (`conf-005`, Skew-Gauche-Cis Family II):**
  - `E_DFT = -306.60260093 Ha`, `E_0 = -306.50721694 Ha`, `G_298 = -306.53734407 Ha`, `N_imag = 0`
  - Dihedrals: `C=C-C-O = +116.83 deg`, `C-C-O-C = +81.96 deg`, `C-O-C=O = -0.60 deg`
  - Equilibrium constants: `A_e = 9358.08`, `B_e = 2078.12`, `C_e = 1874.11 MHz` (`B_e + C_e = 3952.23 MHz`); principal dipole `mu_a = 1.4012 D`, `mu_b = 1.3151 D`, `mu_c = 0.1590 D`, `mu_total = 1.9283 D`; `2.0 K` jet weight = **`100.00%`** (`64.17%` corrected at `298.15 K` vs `30.93%` raw).
- **Stage-B Multi-Seed Deduplication Fix (`UX-51`, Merged Upstream):** Four duplicate/enantiomeric copies of Family I (`crest-001..004`, `dG_298 = +0.345 kcal/mol`, `B_e+C_e ~ 4726 MHz`) originally bypassed Stage-B deduplication and evicted extended all-anti `crest-011` (`B+C = 3210.37 MHz` — matching True & Bohn 1977 `3298(3) MHz`). Reflection-safe Kabsch + Hungarian deduplication is now merged into `ProfJJK-CoChem/CoChem-BASE:main`.

---

## Panel 2: M2 Synthetic Safety, Isotopologue Plan & Theoretical Kraitchman `$r_e$`

- **Microscale Fischer Esterification & Safety Locks:** `5.0 mmol` allyl alcohol (`290.4 mg` / `340.0 uL`) + `7.5 mmol` `HCOOH` (`345.2 mg`) or Week 6 `DCOOH` (`352.7 mg`, `+1.006277 Da` shift) + `60 mg` Amberlyst-15 + `300 mg` `3A` sieves (`< 50 ppm H2O` polishing). Strict fume-hood + sealed-vial transfer for allyl alcohol (lacrymator, OSHA PEL `2 ppm` Skin, IDLH `20 ppm`), zero chlorinated solvents, and split GC-MS isomer exclusion against methyl acrylate (`CH2=CH-COOCH3`) and vinyl acetate (`CH3COOCH=CH2`).
- **Equilibrium Rigid-Rotor Kraitchman Test (`THEORETICAL_EQUILIBRIUM_RE_TEST`):** Running `scripts/kraitchman_rs.py --mode nonplanar` (`exit 0`) on `conf-005` parent (`9358.08 / 2078.12 / 1874.11 MHz`) vs formyl-$d_1$ (`9123.71 / 2021.60 / 1832.31 MHz`) recovered atom-12 principal-axis coordinates (`|a_s| = 2.402967`, `|b_s| = 0.607283`, `|c_s| = 1.031849 A`, `r_com = 2.684726 A`) to `< 3e-7 A` vs exact `|r_e|`. Experimental ATR-FTIR (`0.5 cm^-1` KK-corrected) and experimental Kraitchman `$r_s$` remain **`PENDING_WET_LAB_BENCH`** / **`PENDING_TTU_CPFTMW`**.

---

## Panel 3: M3 Anharmonic GVPT2 (`50947522708`) & Dual 1:1 VdW Dimers (`H2O` `50956489069` & `CO2` `51217279575`)

- **6-Shard Barone GVPT2 (`50947522708`, `COMPLETE`, `W07 G0–G5 PASS`):**
  - Anharmonic vibrational shifts: `nu(C=O) = 1788.47 -> 1757.07 cm^-1` (`-31.40 cm^-1`), `nu(C=C) = 1713.16 -> 1672.86 cm^-1` (`-40.30 cm^-1`), ester `C-O` `1176.69 -> 1141.29` & `1193.04 -> 1162.86 cm^-1`; ZPVE `20934.20 -> 20471.36 cm^-1` (`-2.21%`). Ten Fermi Type I/II resonances diagonalized across 7 polyads.
  - Mills/Barone rotational constants (`I^r`): `A_0 = 9424.9334`, `B_0 = 2042.6133`, `C_0 = 1847.9687 MHz`; Watson A-reduction quartics `Delta_J = 1.8358`, `Delta_JK = -23.6085`, `Delta_K = 132.6133`, `delta_J = 0.4069`, `delta_K = 5.1924 kHz`.
- **Dual Noncovalent Recognition Comparison (`AllylFormate...H2O` vs. `AllylFormate...CO2`, both `N_imag = 0`):**
  - **`AllylFormate...H2O` (`50956489069`, `W11-H2O G0–G5 PASS`):** Cyclic bifurcated H-bond (`O_w-H...O=C = 1.9015 A`, `R(O_w...O=C) = 2.8547 A`, `166.35 deg` + cooperative `C-H...O_w` `2.37`/`2.48 A`); `wB97M-V/def2-TZVP` CP: `dE_int^CP = -7.7784`, `BSSE = +0.7256`, `dE_def = +0.5215`, **`dE_bind^CP = -7.2569 kcal/mol`** (`-30.36 kJ/mol`); `A_e/B_e/C_e = 2358.63 / 2183.78 / 1327.74 MHz`, `mu_total = 1.3366 D`.
  - **`AllylFormate...CO2` (`51217279575`, `r2SCAN-D4/def2-TZVP` // `wB97M-V/def2-TZVPD`, `publication_eligible = true`):** Carbonyl n -> pi* tetrel/carbon bond (`O5(C=O)...C12(CO2) = 2.8527 A`, `H9...O13 = 2.8449 A`, **`angle(O=C=O) = 178.06 deg` [`1.94 deg` bend]**); `dE_int^CP = -4.3879`, **`BSSE = +0.1196`** (6.1x lower with diffuse `def2-TZVPD`!), `dE_def = +0.1061`, **`dE_bind^CP = -4.2818 kcal/mol`** (`-17.92 kJ/mol`); **`A_e/B_e/C_e = 2081.90 / 1195.07 / 998.74 MHz`**, **`mu_total = 2.0829 D`** (`mu_a = 1.73`, `mu_b = 1.15 D`).

---

## Panel 4: Week 10 24-Atom Acid-Shuttle NAS Synthesis (`Run 51237513626` — ALL 7 JOBS `SUCCESS`)

| Stationary Point (`C5H12O6S`, Q=0, M=1) | MLFF Status & `N_imag` | Key `C4-O3` / `C4-O6` (A) | `dG_qRRHO (1 M)` (`DF-wB97M-V/def2-TZVPP` + PCM) | Scientific & Gate `G3`/`G4` Verdict |
| --- | --- | --- | ---: | --- |
| **`R`** (pre-reactive H-bond) | `CONVERGED_MINIMUM`, `N_imag = 0` | `2.8695` / `1.3674` | **`0.0000 kcal/mol`** | Valid reactant minimum (`G3 PASS`) |
| **`TS1`** (4-center addition + PT) | `CONVERGED_FIRST_ORDER_SADDLE`, `N_imag = 1` (**`-2104.90 cm^-1`**) | **`1.8337`** / `1.3555` (`O3-H23 = 1.269 A`) | **`+43.5201 kcal/mol`** | `G3 PASS` (`OK_STRICT_GE_80`); `Graph A/B = True`, `rmsd_b = 0.2604 A` vinyl twist (`UX-82`) |
| **`Int_tet`** (orthoformate + MsOH) | `CONVERGED_MINIMUM`, `N_imag = 0` | `1.3936` / `1.4297` | **`+2.6996 kcal/mol`** | Valid tetrahedral intermediate (`G3 PASS`) |
| **`TS2`** (`CH3SO3H` proton-shuttle elim.) | `CONVERGED_FIRST_ORDER_SADDLE`, `N_imag = 1` (**`-430.71 cm^-1`**) | `1.3168` / **`1.8573`** | **`+9.1830 kcal/mol`** | **`G3 PASS` (`OK_STRICT_GE_80`) + `IRC connected_strict = True` (`0.0000 / 0.0002 A`)!** |
| **`P`** (allyl formate + `H2O` + MsOH) | `CONVERGED_MINIMUM`, `N_imag = 0` | `1.3158` / `3.0200` | **`-3.1286 kcal/mol`** | Exergonic esterification (`G3 PASS`, `N_imag = 0`) |

- **Key Synthesis Lesson:** Upgrading `06` to `stage=mlff` pre-screening (`2m 42s`) + 5 parallel `DF-wB97M-V/def2-TZVPP`+PCM runners (`36.3 min` max shard vs `157.7 min` serial) resolved all `G3` failures from Run `50927586533`, confirmed the low-barrier (`+9.18 kcal/mol`) 8-membered `CH3SO3H` proton-shuttle elimination at `TS2` (`connected_strict = True`), and quantitatively contrasted it against unassisted 4-center addition at `TS1` (`+43.52 kcal/mol`).

---

## Panel 5: M4 8–18 GHz SPCAT Blind-Search Target Table (`Run 50983635298`) for TTU CP-FTMW

- **SPCAT Parameters (`calpgm_spcat`, `W13 G0–G5 PASS`):** Watson A-reduction (`B_0`), $T_{\text{rot}} = 2.0\text{ K}$, **$Q_{\text{rot}} = 81.1188$**, Ray's asymmetry **$\kappa = -0.9486$** (near-prolate asymmetric top), $\mu_a = 1.4012\text{ D}, \mu_b = 1.3151\text{ D}, \mu_c = 0.1590\text{ D}$, **`130` predicted transitions** in `8.0–18.0 GHz`.

| Rank | Predicted Freq (MHz) | Uncertainty (MHz) | `log10(I)` | Selection Type | Quantum Assignment (`J' Ka' Kc' <- J" Ka" Kc"`) | Experimental TTU CP-FTMW |
| ---: | ---: | ---: | ---: | --- | --- | --- |
| 1 | **`15523.9916`** | `0.0006` | `-1.9543` | $a$-type | `4 0 4 <- 3 0 3` | `PENDING_TTU_CPFTMW` |
| 2 | **`15943.4630`** | `0.0006` | `-2.0452` | $a$-type | `4 1 3 <- 3 1 2` | `PENDING_TTU_CPFTMW` |
| 3 | **`15165.4533`** | `0.0006` | `-2.0727` | $a$-type | `4 1 4 <- 3 1 3` | `PENDING_TTU_CPFTMW` |
| 4 | **`11656.3728`** | `0.0004` | `-2.1875` | $a$-type | `3 0 3 <- 2 0 2` | `PENDING_TTU_CPFTMW` |
| 5 | **`14968.8354`** | `0.0003` | `-2.2615` | $b$-type | `2 1 2 <- 1 0 1` | `PENDING_TTU_CPFTMW` |

- **TTU Experimental Readiness:** All four computational targets are staged for TTU supersonic-jet CP-FTMW comparison: (1) `conf-005` monomer (`11.66–15.94 GHz` strong $a$-/$b$-type quartet, `W13 PASS`), (2) `crest-011` extended-conformer search window (`B + C ~ 3.21–3.30 GHz`, **[L1]**), (3) `AllylFormate...H2O` (`B_e + C_e = 3511.52 MHz`, `mu = 1.34 D`, `W11-H2O PASS`), and (4) `AllylFormate...CO2` (`B_e + C_e = 2193.81 MHz`, `mu = 2.08 D`, bright $a$-/$b$-type jet target), plus Week 6 `DCOOCH2CH=CH2` Kraitchman $|r_s|$ determination.
