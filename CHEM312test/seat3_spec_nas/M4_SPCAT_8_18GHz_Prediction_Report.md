# CHEM 312L M4 SPCAT 8–18 GHz Rotational Prediction & TTU Beamtime Report (`CHEM312test_S3`)

- **Team / Student Handle:** `CHEM312test` (`team_id=TEAM_99`) | `CHEM312test_S3` (Seat 3)
- **Target Molecule:** Allyl formate (`prop-2-en-1-yl formate`, `C4H6O2`, 12 atoms, `C=CCOC=O`, `Q=0`, `M=1`, global-min skew-gauche-cis `conf-005`)
- **Workflow Run Provenance:** `07_spcat_8_18ghz_prediction.yml` Run `50983635298` (`45 s` wall time, commit `64434f92d8c2a834948df9245f61ae38fc266f2f`, engine `calpgm_spcat`, `HANDOFF_EXIT=0`)
- **Collaborator & Band:** Tennessee Tech University CP-FTMW Microwave Spectroscopy (`8.0–18.0 GHz`, `T_rot = 2.00 K`)
- **Experimental TTU Spectrum Status (`OWN-118`):** All physical experimental CP-FTMW line frequencies and fitted constants remain strictly **`PENDING_TTU_CPFTMW`**.

---

## 1. Watson A-Reduction (`B0`) Rotational Hamiltonian & Dipole Parameters

Constants are sourced directly from M3 6-shard GVPT2 (`Run 50947522708`, `B3LYP-D3BJ/def2-TZVP`, `step_size = 0.04`) and M1 principal-axis dipole (`Run 50926833908`, `conf-005`), verified in `spcat_8_18ghz_summary.json`, `spcat_8_18ghz.var`, and `spcat_8_18ghz.int`:

| Parameter | Value | Unit / Note | Source File |
| --- | ---: | --- | --- |
| `A_0` | `9424.933379` | MHz (`B0`, Watson A-reduction) | `spcat_8_18ghz.var` (`10000`) |
| `B_0` | `2042.613308` | MHz | `spcat_8_18ghz.var` (`20000`) |
| `C_0` | `1847.968655` | MHz | `spcat_8_18ghz.var` (`30000`) |
| `B_0 + C_0` | `3890.581963` | MHz (`1_01 <- 0_00` at `3890.5746 MHz`) | `spcat_8_18ghz.cat` |
| Ray's asymmetry `kappa` | `-0.948622` | Near-prolate asymmetric top (`(2B-A-C)/(A-C)`) | `spcat_8_18ghz_summary.json` |
| `Delta_J` | `1.835810` | kHz (SPCAT `-Delta_J = -0.001835810 MHz`) | `spcat_8_18ghz.var` (`200`) |
| `Delta_JK` | `-23.608497` | kHz (SPCAT `-Delta_JK = +0.023608497 MHz`) | `spcat_8_18ghz.var` (`1100`) |
| `Delta_K` | `132.613295` | kHz (SPCAT `-Delta_K = -0.132613295 MHz`) | `spcat_8_18ghz.var` (`2000`) |
| `delta_J` | `0.406877` | kHz (SPCAT `-delta_J = -0.000406877 MHz`) | `spcat_8_18ghz.var` (`40100`) |
| `delta_K` | `5.192377` | kHz (SPCAT `-delta_K = -0.005192377 MHz`) | `spcat_8_18ghz.var` (`41000`) |
| `mu_a` / `mu_b` / `mu_c` | `1.4012` / `1.3151` / `0.1590` | Debye (`mu_total = 1.9283 D`) | `spcat_8_18ghz.int` |
| `T_rot` / `Q_rot(2.00 K)` | `2.00 K` / `81.1188` | Exact asymmetric-top partition function (`81.118823`) | `spcat_8_18ghz_summary.json` |
| Predicted transitions | `130` (`8–18 GHz`) | `32` *a*-type, `56` *b*-type, `42` *c*-type (`238` total in `.cat`) | `spcat_8_18ghz.cat` |

---

## 2. Top-15 Strongest Predicted Lines in `8.0–18.0 GHz` (TTU CP-FTMW Target List)

Ranked by Pickett catalog intensity `log10(I)` (`nm^2 MHz` at `T_rot = 2.00 K`) parsed from `spcat_8_18ghz.cat`:

| Rank | Predicted Freq (MHz) | Est. Unc. (MHz) | `log10(I)` | `E"` (`cm^-1`) | `g_up` | Type | Assignment (`J' Ka' Kc' <- J" Ka" Kc"`) | TTU Obs. Freq (`OWN-118`) |
| ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| 1 | **15523.9916** | 0.0006 | **-1.9543** | 0.7780 | 9 | *a*-type | `4 0 4 <- 3 0 3` | `PENDING_TTU_CPFTMW` |
| 2 | **15943.4630** | 0.0006 | **-2.0452** | 1.0475 | 9 | *a*-type | `4 1 3 <- 3 1 2` | `PENDING_TTU_CPFTMW` |
| 3 | **15165.4533** | 0.0006 | **-2.0727** | 1.0086 | 9 | *a*-type | `4 1 4 <- 3 1 3` | `PENDING_TTU_CPFTMW` |
| 4 | **11656.3728** | 0.0004 | **-2.1875** | 0.3892 | 7 | *a*-type | `3 0 3 <- 2 0 2` | `PENDING_TTU_CPFTMW` |
| 5 | **14968.8354** | 0.0003 | **-2.2615** | 0.1298 | 5 | *b*-type | `2 1 2 <- 1 0 1` | `PENDING_TTU_CPFTMW` |
| 6 | **11961.1862** | 0.0005 | **-2.2986** | 0.6486 | 7 | *a*-type | `3 1 2 <- 2 1 1` | `PENDING_TTU_CPFTMW` |
| 7 | **11377.4487** | 0.0005 | **-2.3331** | 0.6291 | 7 | *a*-type | `3 1 3 <- 2 1 2` | `PENDING_TTU_CPFTMW` |
| 8 | **15597.5309** | 0.0006 | **-2.3874** | 1.7772 | 9 | *a*-type | `4 2 2 <- 3 2 1` | `PENDING_TTU_CPFTMW` |
| 9 | **15559.6651** | 0.0006 | **-2.3891** | 1.7766 | 9 | *a*-type | `4 2 3 <- 3 2 2` | `PENDING_TTU_CPFTMW` |
| 10 | **17083.4335** | 0.0012 | **-2.4934** | 2.1466 | 13 | *b*-type | `6 0 6 <- 5 1 5` | `PENDING_TTU_CPFTMW` |
| 11 | **8080.1827** | 0.0005 | **-2.6118** | 0.7780 | 7 | *b*-type | `3 1 2 <- 3 0 3` | `PENDING_TTU_CPFTMW` |
| 12 | **11272.8213** | 0.0001 | **-2.6251** | 0.0000 | 3 | *b*-type | `1 1 1 <- 0 0 0` | `PENDING_TTU_CPFTMW` |
| 13 | **8499.6541** | 0.0008 | **-2.6344** | 1.2958 | 9 | *b*-type | `4 1 3 <- 4 0 4` | `PENDING_TTU_CPFTMW` |
| 14 | **12822.4752** | 0.0009 | **-2.6376** | 1.5145 | 11 | *b*-type | `5 0 5 <- 4 1 4` | `PENDING_TTU_CPFTMW` |
| 15 | **9044.6154** | 0.0012 | **-2.7132** | 1.9422 | 11 | *b*-type | `5 1 4 <- 5 0 5` | `PENDING_TTU_CPFTMW` |

### Spectroscopic Search Strategy for TTU CP-FTMW

- **Primary Confirmation Quartet (`11.2–16.0 GHz`):** Because `mu_a = 1.4012 D` and `mu_b = 1.3151 D` are nearly equal, both *a*-type `R`-branch triplets (`J = 3 <- 2` around `11.38–11.96 GHz` and `J = 4 <- 3` around `15.17–15.94 GHz`) and the ground-state *b*-type `1 1 1 <- 0 0 0` (`11272.8213 MHz`, `E" = 0.0000 cm^-1`) / `2 1 2 <- 1 0 1` (`14968.8354 MHz`) transitions provide immediate cross-checks for `A_0`, `B_0`, and `C_0`.
- **Conformer Caveat (`conf-005` vs `crest-011`):** In addition to `conf-005` (`B_0+C_0 = 3890.58 MHz`), supersonic-jet expansion may also populate the extended *cis* conformer (`crest-011`, `B_e+C_e = 3210.37 MHz`, matching True & Bohn 1977 LRMW `3298(3) MHz`), whose `J = 3 <- 2` / `4 <- 3` / `5 <- 4` *a*-type bands fall cleanly inside `8–18 GHz` if searched alongside `conf-005`.

---

## 3. `W13` Weekly Gate Receipt (`G0`–`G5` `100% PASS`)

Validated by `g0_g5_weekly_validator.py` (`TEAM_99_W13_VALIDATION_REPORT.json`, `2026-12-22T05:45:30Z`):
- **Sealed Bundle:** `TEAM_99_W13_bfd2568f.zip` (`26,423 B`, `sha256=bfd2568f8fe1d6d5aa9da4f760bb94fcf5d0df3d098591f8a19136ace37ee403`)
- **Gates (`G0`–`G5`):** `G0=PASS`, `G1=PASS` (`C4H6O2`, `Q=0`, `M=1`, `4` distinct pillar SHAs, `seat_l_signoff=true`), `G2=PASS` (`min_r_ij=1.0822 A`, `max_heavy_mst=1.4926 A`), `G3=PASS` (`rotational_pickett`), `G4=PASS` (`non_rxn_mass_balance_verified`), `G5=PASS` (zero PII/secrets)
- **Overall Status / Rubric Tier:** **`PASS`** / **`TIER_100_AUTONOMOUS_PASS`**
- **Staged PES Trigger (`cochem.pes-trigger-manifest/1`):** `Track_A_FTMW`, `pathway_route = PW-10 -> PW-04 / PW-06 / PW-05`, `recommended_gpu_tier = colab_gpu_t2`, `auto_launch_colab = false`, `requires_council_and_owner_approval = true`, `downstream_method_policy = Canonical CCSD(T)-F12/RI + GPU4PySCF 1.9.0 VPT2/TRIC (Track-A EXIT 408 DLPNO firewall enforced)`.
