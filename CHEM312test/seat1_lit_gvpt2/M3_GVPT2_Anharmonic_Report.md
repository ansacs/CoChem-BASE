# CHEM 312L M3 6-Shard Barone GVPT2 Anharmonic Report — Allyl Formate (`TEAM_99`)

- **Team / Student Handle:** `TEAM_99` (`CHEM312test`) | `CHEM312test_S1` (Seat 1)
- **Target Molecule:** Allyl formate (`prop-2-en-1-yl formate`, `C4H6O2`, 12 atoms, `C=CCOC=O`, `Q=0`, `M=1`, global-min `conf-005`)
- **Workflow Run Provenance:** `.github/workflows/05_gvpt2_6shard_anharmonic.yml` **Run `50947522708`** on `ansacs/CoChem-BASE` (`commit afbc825940129879823fa8eed325b15a1c5df819`), `B3LYP-D3BJ/def2-TZVP`, gas phase, `grid_level = 5`, `step_size = 0.04` (`coord_basis = normal_mode`), `mass_convention = monoisotopic_principal_isotope`
- **Sharding & Runtime:** `6` parallel shards (`0..5`, `10` displaced Hessians/shard = `60` total displacements across `30` normal modes), `completed_shards = [0,1,2,3,4,5]`, `missing_shards = []`, `max_post_tr_residual <= 0.001 Eh/bohr^2`, `status = COMPLETE`, wall time **`3h 55m 33s`**, total compute **`1,142 runner-min`**
- **Weekly Gate Receipt (`W07`):** `TEAM_99_W07_8ef35c55.zip` -> **`G0–G5 100% PASS`** (`TIER_100_AUTONOMOUS_PASS`, `PES_TRIGGER_MANIFEST` staged with `auto_launch_colab=False`)
- **Experimental Status (`OWN-118`):** Gas-phase/ATR-FTIR experimental comparison and TTU CP-FTMW $B_0$ confirmation remain **`PENDING_WET_LAB_BENCH`** / **`PENDING_TTU_CPFTMW`**.

---

## 1. Full 30-Mode Harmonic vs. DVPT2 vs. GVPT2 Anharmonic Vibrational Table (`conf-005`)

All frequencies below are extracted verbatim from `gvpt2_shard_manifest.json` (`anharmonic_scope = fermi_type_I_II_polyad_GVPT2_frequencies_harmonic_IR_intensities_no_darling_dennison`, `sha256 = 68dd1f7b8dcc016f24df4afffd7da61d073513cf0269074d7a19a4b2813d3c36`).

| Mode (`0-idx` / `1-idx`) | Assignment / Character | Harmonic `omega` (`cm^-1`) | DVPT2 (`cm^-1`) | GVPT2 (`cm^-1`) | Anharmonic Shift (`cm^-1`) |
| --- | --- | ---: | ---: | ---: | ---: |
| `0` / `1` | Skeletal torsion (`tau(C-C-O-C)`) | `67.00` | `60.19` | `60.19` | `-6.81` |
| `1` / `2` | Allyl torsion (`tau(C=C-C-O)`) | `100.17` | `93.08` | `93.08` | `-7.10` |
| `2` / `3` | Ester torsion (`tau(C-O-C=O)`) | `237.33` | `232.20` | `232.20` | `-5.12` |
| `3` / `4` | Skeletal bend (`delta(C-C-O)`) | `288.79` | `281.02` | `281.02` | `-7.77` |
| `4` / `5` | Vinyl-allylic bend (`delta(C=C-C)`) | `401.13` | `395.45` | `395.45` | `-5.68` |
| `5` / `6` | Ester skeletal bend (`delta(C-O-C)`) | `448.10` | `443.63` | `443.63` | `-4.47` |
| `6` / `7` | Formate `O-C=O` scissor | `655.02` | `642.50` | `642.50` | `-12.52` |
| `7` / `8` | Ester/formyl oop wag | `777.76` | `765.40` | `765.40` | `-12.36` |
| `8` / `9` | Allyl `C-C`/`C-O` + `=CH2` rock (`polyad_1`) | `897.12` | `875.85` | `875.69` | `-21.43` |
| `9` / `10` | Vinyl `=CH2` oop wag | `956.66` | `936.86` | `936.86` | `-19.80` |
| `10` / `11` | Allyl `CH2` rock | `973.83` | `953.45` | `953.45` | `-20.37` |
| `11` / `12` | Vinyl `C=C` twist / trans oop wag | `989.11` | `971.45` | `971.45` | `-17.66` |
| `12` / `13` | Allylic `C-C` stretch (`polyad_2`) | `1040.77` | `1016.82` | `1016.85` | `-23.92` |
| `13` / `14` | Formyl `C-H` oop bend | `1042.59` | `1021.28` | `1021.28` | `-21.32` |
| `14` / `15` | **Ester `C-O` stretch (mode A)** | **`1176.69`** | `1141.29` | **`1141.29`** | `-35.41` |
| `15` / `16` | **Ester `O-CH2` stretch (mode B)** | **`1193.04`** | `1162.86` | **`1162.86`** | `-30.18` |
| `16` / `17` | Vinyl `=CH-` in-plane rock | `1300.91` | `1267.70` | `1267.70` | `-33.21` |
| `17` / `18` | Allylic `CH2` wag | `1323.67` | `1300.94` | `1300.94` | `-22.73` |
| `18` / `19` | Formyl `C-H` in-plane bend (`polyad_3`) | `1388.27` | `1357.35` | `1356.84` | `-31.43` |
| `19` / `20` | Allylic `CH2` twist (`polyad_4`) | `1400.75` | `1368.23` | `1368.26` | `-32.49` |
| `20` / `21` | Vinyl `=CH2` scissor | `1462.61` | `1427.38` | `1427.38` | `-35.23` |
| `21` / `22` | Allylic `CH2` scissor (`polyad_5`) | `1487.18` | `1446.13` | `1445.16` | `-42.02` |
| `22` / `23` | **Alkene `C=C` stretch (`nu(C=C)`)** | **`1713.16`** | `1672.86` | **`1672.86`** | **`-40.30`** |
| `23` / `24` | **Ester carbonyl `C=O` stretch (`nu(C=O)`)** | **`1788.47`** | `1757.07` | **`1757.07`** | **`-31.40`** |
| `24` / `25` | Formyl `C-H` stretch (`nu(O=C-H)`) | `3032.87` | `2881.15` | `2881.15` | `-151.72` |
| `25` / `26` | Allylic `CH2` sym stretch (`polyad_6`) | `3068.74` | `2929.97` | **`2952.08`** | `-116.65` |
| `26` / `27` | Allylic `CH2` asym stretch | `3129.28` | `2979.79` | `2979.79` | `-149.49` |
| `27` / `28` | Vinyl `=CH2` sym stretch (`polyad_7`) | `3136.88` | `2998.87` | **`2991.53`** | `-145.35` |
| `28` / `29` | Vinyl `=CH-` stretch (`polyad_7`) | `3168.44` | `3018.74` | **`3037.30`** | `-131.14` |
| `29` / `30` | Vinyl `=CH2` asym stretch | `3222.04` | `3078.41` | `3078.41` | `-143.63` |

### Key Anharmonic Findings & ZPVE
- **Harmonic vs. Anharmonic ZPVE:** `zpve_harmonic_cm1 = 20934.1986 cm^-1` (`0.095384 Ha`) drops by `-462.8427 cm^-1` (`-2.21%`) to **`zpve_anharmonic_cm1 = 20471.3559 cm^-1`** (`phi3_max_abs_cm1 = 1963.2089 cm^-1`).
- **Carbonyl & Alkene Shifts:** Gas-phase `nu(C=O)` shifts `-31.40 cm^-1` (`1788.47 -> 1757.07 cm^-1`) and `nu(C=C)` shifts `-40.30 cm^-1` (`1713.16 -> 1672.86 cm^-1`) cleanly with zero Fermi resonance on `nu_23` (`C=O`), confirming that any observed condensed-phase ATR doublet near `~1705–1765 cm^-1` would arise from weak liquid-phase combination shifts or conformer coexistence (`conf-005` vs Family I) rather than an intrinsic gas-phase `nu(C=O)` Fermi singularity.

---

## 2. All 10 Martin Fermi Type I/II Resonances & Polyad Diagonalizations

`gvpt2_shard_manifest.json` identified **10 Fermi resonances** (`2` Type I + `8` Type II) grouped into **7 secular polyads** (`polyad_1..polyad_6` are 2x2; `polyad_7` is a 5x5 `C-H` stretch polyad with `trace_invariance_residual_cm1 = 3.64e-12 cm^-1`):

| # | Polyad | Type | Fundamental (`0-idx`) | Overtone / Combo (`0-idx`) | Detuning (`cm^-1`) | `|W|` (`cm^-1`) | Martin Test (`cm^-1`) | Polyad Eigenvalues (`cm^-1`) & Mixing |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | --- |
| 1 | `polyad_1` | `Fermi_I` | `nu_8` (`897.12`) | `2*nu_5` (`896.20`) | `+0.92` | `1.202` | `2.67` | `875.69` (`98.3% nu_8`), `884.94` (`98.3% 2*nu_5`) |
| 2 | `polyad_6` | `Fermi_I` | **`nu_25`** (`3068.74`) | **`2*nu_21`** (`2974.36`) | `+94.38` | **`37.598`** | `2.38` | **`2866.05`** (`74.3% 2*nu_21` / `25.7% nu_25`), **`2952.08`** (`74.3% nu_25`) |
| 3 | `polyad_2` | `Fermi_II` | `nu_12` (`1040.77`) | `nu_0 + nu_10` (`1040.82`) | `-0.05` | `0.346` | `97.31` | `1013.53` (`98.9% comb`), `1016.85` (`98.9% nu_12`) |
| 4 | `polyad_4` | `Fermi_II` | `nu_19` (`1400.75`) | `nu_1 + nu_16` (`1401.08`) | `-0.33` | `0.457` | `1.22` | `1361.01` (`99.6% comb`), `1368.26` (`99.6% nu_19`) |
| 5 | `polyad_5` | `Fermi_II` | `nu_21` (`1487.18`) | `nu_1 + nu_18` (`1488.44`) | `-1.26` | `2.342` | `14.91` | `1445.16` (`85.3% nu_21` / `14.7% comb`), `1451.77` |
| 6 | `polyad_7` | `Fermi_II` | `nu_28` (`3168.44`) | `nu_1 + nu_25` (`3168.91`) | `-0.47` | `0.858` | `5.33` | `3023.94` (`99.7% nu_1+nu_25` inside 5x5 `polyad_7`) |
| 7 | `polyad_3` | `Fermi_II` | `nu_18` (`1388.27`) | `nu_4 + nu_11` (`1390.25`) | `-1.98` | `2.304` | `3.65` | `1356.84` (`95.3% nu_18`), `1367.71` (`95.3% comb`) |
| 8 | `polyad_7` | `Fermi_II` | **`nu_28`** (`3168.44`) | **`nu_17 + nu_22`** (`3036.83`) | `+131.61` | **`39.919`** | `1.11` | **`2945.08`** (`75.6% nu_17+nu_22` / **`23.8% nu_28`**) |
| 9 | `polyad_7` | `Fermi_II` | **`nu_27`** (`3136.88`) | **`nu_20 + nu_22`** (`3175.76`) | `-38.88` | **`27.706`** | `10.03` | **`2991.53`** (`92.5% nu_27` / `6.5% nu_20+nu_22`) |
| 10 | `polyad_7` | `Fermi_II` | **`nu_28`** (`3168.44`) | **`nu_20 + nu_22`** (`3175.76`) | `-7.32` | **`18.901`** | `325.12` | **`3037.30`** (`70.9% nu_28` / `23.2% nu_17+nu_22`), **`3111.18`** (`89.4% nu_20+nu_22`) |

---

## 3. Mills/Barone Rotational Constants (`B_e -> B_0`) & Watson Quartic Distortion

From `gvpt2_results.rotational_spectroscopy` (`representation = I^r`, `status = COMPLETE`):

| Axis | Equilibrium `B_e` (MHz) | Vibrational Shift `Delta_B_vib` (MHz) | Ground-State `B_0` (MHz) | Experimental TTU `B_0` |
| --- | ---: | ---: | ---: | --- |
| `A` | `9357.5202` | `+67.4132` | **`9424.9334`** | `PENDING_TTU_CPFTMW` |
| `B` | `2078.1451` | `-35.5318` | **`2042.6133`** | `PENDING_TTU_CPFTMW` |
| `C` | `1874.1702` | `-26.2016` | **`1847.9687`** | `PENDING_TTU_CPFTMW` |
| `B + C` | `3952.3153` | `-61.7334` | **`3890.5820`** | `PENDING_TTU_CPFTMW` |

### Watson Quartic Centrifugal Distortion Constants (`kHz`)
- **Watson A-reduction (fed to M4 `07_spcat_8_18ghz_prediction.yml`):**
  - `Delta_J = 1.8358`, `Delta_JK = -23.6085`, `Delta_K = 132.6133`, `delta_J = 0.4069`, `delta_K = 5.1924 kHz`
- **Watson S-reduction:**
  - `D_J = 1.7838`, `D_JK = -23.2962`, `D_K = 132.3530`, `d_1 = -0.4069`, `d_2 = 0.0260 kHz`

---

## 4. Runner-Minute Cost & Quota Analysis (`UX-73`)

- **Measured Cost:** `Run 50947522708` (`12` atoms, `30` normal modes = `10` displaced Hessians/shard, `B3LYP-D3BJ/def2-TZVP`, `grid_level = 5`) required `3h 55m 33s` wall time and **`1,142` GitHub Actions runner-minutes** across `plan_eq_hessian` (`19m 47s`), `6` parallel shards, and `aggregate`.
- **Contrast vs. Step-by-Step Guide:** The Guide quotes `~309.5` runner-min from a 10-atom ethylene carbonate benchmark (`24` modes, `8` displaced Hessians/shard). Stepping from `10` to `12` atoms increased `runner-min` by **`3.69x`**, which would consume **`57.1%`** of a private repo's `2,000` monthly runner-minute allowance in a single workflow run—quantitatively proving why public `CoChem-BASE` forks (`M1 Rubric C4`) are essential for 12-atom targets.
