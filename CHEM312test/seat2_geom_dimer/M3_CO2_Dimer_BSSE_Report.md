# M3 1:1 `AllylFormate...CO2` Dimer BSSE & Rotational Spectroscopy Report (`TEAM_99` / `CHEM312test_S2`)

> **PROVENANCE:** Real GitHub Actions M3 Dimer BSSE Run `51217279575` (`ansacs/CoChem-BASE`, `04_crest_nci_dimer_bsse.yml` v1.2.1 Matrix-Sharded Upgrade, commit `37936de151a544ca85c138aa890fb523c28e0b84`, `partner_id = CO2`) | **Status:** `plan_crest_nci` ✓ (`6m 21s`, `111` CREST `--nci` conformers) -> `refine_and_bsse (1)` ✓ (`169.8 min`, `N_imag = 0`, `publication_eligible = true`) -> `aggregate_and_seal` ✓ (`CoChem-chem312-CHEM312test_allyl_formate_co2_dimer-51217279575-1.zip`, `195,327 B`) | **OWN-118 Notice:** Every computational metric below comes directly from Run `51217279575` (`shard_1.json` / `bsse_counterpoise.json` / `handoff.json`); experimental TTU CP-FTMW rotational constants and ATR-FTIR complex shifts remain **`PENDING_TTU_CPFTMW`** / **`PENDING_WET_LAB_BENCH`**.

---

## 1. Run Provenance, Zero-Downgrade Architecture & Resilience (`UX-84`)

- **Input Complex:** `examples/student_inputs/CHEM312test_allyl_formate_co2_dimer.xyz` (`15` atoms: `12` allyl formate + `3` `CO2`, `C5H6O4`, `Q = 0`, `M = 1`, `monomer_a_atoms = 12`, `partner_id = CO2`)
- **Staged Artifact:** `CHEM312test/seat2_geom_dimer/m3_co2_bsse_artifact/CoChem-nci-dimer-bsse-handoff-v2-51217279575-1/CoChem-chem312-CHEM312test_allyl_formate_co2_dimer-51217279575-1.zip`
- **Publication-Tier Method Stack (ZERO Accuracy Downgrade, `basis_downgrade = false`):**
  - **Stage 1 (`plan_crest_nci`):** `crest --nci` generated **`111` candidate conformers** in `6m 21s` and dispatched `K = 3` parallel GitHub Actions matrix shards (`refine_and_bsse (1..3)`).
  - **Stage 2 (`refine_and_bsse (1)`):** Geometry optimization and analytic harmonic Hessian at **`r2SCAN-D4/def2-TZVP`** (`gas`, `E_dimer_opt = -495.00162821 Ha`, `ZPE = 0.107435 Ha`, `E_0 = -494.89419329 Ha`, `G_298 = -494.93019865 Ha`, **`N_imag = 0`**, lowest mode `+38.58 cm^-1`), followed by full 5-leg Boys-Bernardi counterpoise BSSE at **`wB97M-V/def2-TZVPD`** (`gas`, `grid_level = 4`, `nlcgrid_level = 2`, `monoisotopic_principal_isotope`, `wall_seconds = 10,189.57 s` / `169.8 min`).
  - **Stage 3 (`aggregate_and_seal` + `UX-84` Resilience Proof):** Shards `2` and `3` (floppier higher-energy `CO2` orientations) hit the `180 min` runner cap, while Shard `1` (the `crest --nci` global minimum) completed cleanly inside `169.8 min`. Because the upgraded matrix workflow enforces `if: always()` shard survival, `aggregate_and_seal` succeeded (`exit 0`), preserved Shard `1` (`publication_eligible = true`), and sealed the verified `cochem.student-handoff/2` archive without losing `~8.5 runner-hours` of compute.

---

## 2. Lewis Acid-Base Carbon/Tetrel-Bond Geometry (`shard_1_refined.xyz`, `r2SCAN-D4/def2-TZVP`)

Unlike the cyclic hydrogen-bonded `AllylFormate...H2O` complex (`-7.26 kcal/mol`), linear `CO2` docks electrostatically above the ester carbonyl oxygen (`O5`, 0-indexed) via a classic **n -> pi* Lewis acid-base carbonyl-to-carbon (tetrel) interaction**, complemented by a secondary `C(2)-H(9)...O(13)` contact from the allyl methylene group and a hallmark **`1.94 deg` out-of-linearity bend** of `CO2`:

| Structural Parameter | Atom Indices (`0-idx` / `1-idx`) | Value | Physical Interpretation |
| --- | --- | ---: | --- |
| **`d(O5(C=O)...C12(CO2))`** | `O(5)...C(12)` / `6...13` | **`2.8527 A`** | Primary n -> pi* carbonyl-to-`CO2` tetrel/carbon bond |
| **`d(H9(CH2)...O13(CO2))`** | `H(9)...O(13)` / `10...14` | **`2.8449 A`** | Secondary cooperative methylene `C-H...O(CO2)` contact |
| `d(O5(C=O)...O14(CO2))` | `O(5)...O(14)` / `6...15` | `3.0743 A` | Secondary electrostatic alignment |
| `d(O5(C=O)...O13(CO2))` | `O(5)...O(13)` / `6...14` | `3.1219 A` | Secondary electrostatic alignment |
| `d(C1(vinyl)...O13(CO2))` | `C(1)...O(13)` / `2...14` | `3.2433 A` | Dispersion contact with allyl `C=C` pi cloud |
| **`angle(O13-C12-O14)`** | `13-12-14` / `14-13-15` | **`178.06 deg`** | **`1.94 deg` `CO2` bend** diagnostic of carbonyl n -> pi* donation |
| `d(C12-O13)` / `d(C12-O14)` | `12-13` / `12-14` | `1.1628` / `1.1609 A` | Slight asymmetric polarization (`0.0019 A`) induced by ester |
| Harmonic Vibrational Anchors | `r2SCAN-D4/def2-TZVP` | `1707.15`, `1786.08`, **`2415.57 cm^-1`** | `nu(C=C)`, `nu(C=O)`, and `CO2` antisymmetric stretch `nu_3` (`N_imag = 0`) |

---

## 3. 5-Leg Boys-Bernardi Counterpoise BSSE Energetics (`wB97M-V/def2-TZVPD`, Gas Phase)

### 3A. Raw Electronic Energies (`bsse_counterpoise.json`)

| Leg | Symbol | Description | Energy (`Ha`) |
| --- | --- | --- | ---: |
| Dimer (DCBS) | `E_AB(AB)` | `e_dimer_hartree` (`AllylFormate...CO2` at dimer geom) | `-495.09877051` |
| Monomer A (MCBS) | `E_A*(A)` | `e_monomer_a_hartree` (allyl formate at dimer geom) | `-306.46740854` |
| Monomer B (MCBS) | `E_B*(B)` | `e_monomer_b_hartree` (`CO2` at dimer geom) | `-188.62417880` |
| Monomer A (DCBS ghost) | `E_A*(AB)` | `e_monomer_a_dcbs_hartree` (allyl formate + ghost `CO2`) | `-306.46752112` |
| Monomer B (DCBS ghost) | `E_B*(AB)` | `e_monomer_b_dcbs_hartree` (`CO2` + ghost allyl formate) | `-188.62425683` |
| Relaxed Monomer A | `E_A^0(A)` | `e_monomer_a_relaxed_hartree` (isolated `r2SCAN-D4/def2-TZVP` opt) | `-306.46746871` |
| Relaxed Monomer B | `E_B^0(B)` | `e_monomer_b_relaxed_hartree` (isolated `r2SCAN-D4/def2-TZVP` opt) | `-188.62428772` |

### 3B. Counterpoise Decomposition & `H2O` vs. `CO2` Comparison

| Quantity | `AllylFormate...CO2` (`wB97M-V/def2-TZVPD`) | `AllylFormate...H2O` (`wB97M-V/def2-TZVP`) | Chemical Contrast |
| --- | ---: | ---: | --- |
| Raw Vertical Interaction (`E_int_raw`) | `-4.5075 kcal/mol` (`-18.8594 kJ/mol`) | `-8.5040 kcal/mol` | `CO2` dispersion/tetrel binding is ~53% of `H2O` H-bond |
| **CP Vertical Interaction (`dE_int^CP`)** | **`-4.3879 kcal/mol`** (`-18.3590 kJ/mol`) | **`-7.7784 kcal/mol`** | Clean separation of electrostatic vs H-bond regimes |
| **BSSE Correction (`BSSE`)** | **`+0.1196 kcal/mol`** (`+0.5004 kJ/mol`) | `+0.7256 kcal/mol` | **6.1x smaller BSSE** thanks to diffuse `def2-TZVPD`! |
| Monomer A Deformation (`dE_def(A)`) | `+0.0378 kcal/mol` | `+0.4470 kcal/mol` | Minimal ester skeletal distortion upon `CO2` docking |
| Monomer B Deformation (`dE_def(B)`) | `+0.0683 kcal/mol` | `+0.0745 kcal/mol` | Dominated by `1.94 deg` `O=C=O` bending penalty |
| Total Deformation (`dE_def_tot`) | `+0.1061 kcal/mol` | `+0.5215 kcal/mol` | Rigid complexation (`2.4%` of `|dE_int^CP|`) |
| **Total CP Binding Energy (`dE_bind^CP`)** | **`-4.2818 kcal/mol`** (**`-17.9150 kJ/mol`**) | **`-7.2569 kcal/mol`** | Publication-tier benchmark ready for `ORCA 7.0.0` F12 |

---

## 4. Equilibrium Rotational Constants & Principal Dipole (TTU CP-FTMW Blind Search)

Computed on `shard_1_refined.xyz` (`r2SCAN-D4/def2-TZVP`, `monoisotopic_principal_isotope`, `I = [242.7492, 422.8865, 506.0155] amu*A^2`):

- **Rotational Constants (MHz):** **`A_e = 2081.898`**, **`B_e = 1195.070`**, **`C_e = 998.742 MHz`** (`B_e + C_e = 2193.812 MHz`; Ray's asymmetry `kappa = -0.6375`, moderately prolate asymmetric top).
- **Principal Dipole Moment (Debye):** **`mu_a = 1.7281 D`**, **`mu_b = 1.1460 D`**, `mu_c = 0.1976 D`, **`mu_total = 2.0829 D`** — **56% larger total dipole than `AllylFormate...H2O` (`1.3366 D`)**, making `AllylFormate...CO2` an unusually bright $a$- and $b$-type target in `8–18 GHz` supersonic-jet CP-FTMW (`J = 4..8` progressions; experimental assignment `PENDING_TTU_CPFTMW`).

---

## 5. Weekly `G0`–`G5` Validator Audit (`TEAM_99_W11_72a3ea34.zip`) & Finding `UX-83`

Sealed weekly bundle `TEAM_99_W11_72a3ea34.zip` (`199,493 B`, `sha256: 72a3ea3468bb6c4558938aab789d6cbad15f2e46c6413f999e0983b225f983cc`) was evaluated by `g0_g5_weekly_validator.py` against `TEAM_99_TargetCard.json`:

| Gate | Status | Key Verified Metrics / Findings |
| --- | --- | --- |
| **G0** Cryptographic Integrity | **`PASS`** | `199,493 B`, `sidecar_verified = true`, `AI_Usage_Log.md` present |
| **G1** Target Identity & Pillars | **`PASS`** | **`partner_id = CO2` resolved cleanly (`UX-66`/`UX-74` fixed!)**, `C5H6O4`, `Q=0`, `M=1`, `4` distinct pillar SHAs, `seat_l_signoff = true` |
| **G2** Geometry Sanity & Copy | **`FAIL` (`UX-83`)** | `refined.xyz` is tightly bound (`O5...C12 = 2.8527 A`, `min_r_ij = 1.075 A`), **but** `G2` screened all `111` raw unrefined `crest_conformers.xyz` tail frames and flagged `EXPLODED_FRAGMENT` on 5 high-energy CREST tail frames (`#95` `8.128 A`, `#99` `8.276 A`, `#105` `8.029 A`, `#106` `8.081 A`, `#107` `8.663 A > 8.0 A`) |
| **G3** Basis & Stationary Point | **`PASS`** | `def2-TZVPD` (`has_diffuse_basis = true`), `hessian_calculated = true`, **`n_imaginary_modes = 0`** |
| **G4** Mass-Balance Continuity | **`PASS`** | Exact `C5H6O4` conservation across `input.xyz`, `refined.xyz`, and all `111` ensemble frames |
| **G5** FERPA/PII & Hygiene | **`PASS`** | Zero PII, zero secrets, zero forbidden binaries |

**Courseware & Validator Finding (`UX-83`):** Unlike `H2O` (strong H-bond keeping all `63` CREST frames `< 8.0 A`), weakly bound `CO2` dimers naturally explore outer-wall van der Waals cavities (`8.03–8.66 A`) in the upper `5%` of unrefined `crest --nci` frames (`#95–#107`). Scoping `G2`'s `8.0 A` fragment gate to `primary_xyz` (`refined.xyz`) and refined survivors (while logging raw CREST tail frames as non-blocking warnings) resolves `UX-83` without relaxing geometry safety on DFT deliverables.
