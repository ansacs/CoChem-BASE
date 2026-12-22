# M3 1:1 `AllylFormate...H2O` Dimer BSSE & Titration Report (`TEAM_99` / `CHEM312test_S2`)

> **PROVENANCE:** Real GitHub Actions M3 Dimer BSSE Run `50956489069` (`ansacs/CoChem-BASE`, `04_crest_nci_dimer_bsse.yml`, commit `265022f8d03fcf75d9f3b9031db9121a847ebe6a`) | **Status:** `PASSED` (`93.6 min` wall time, `HANDOFF_EXIT=0`, `n_imaginary_modes=0`) | **OWN-118 Notice:** All computational metrics come directly from the staged M3 artifact and `scripts/vdw_titration_diff.py` output; physical ATR-FTIR titration shifts and TTU CP-FTMW rotational spectra remain strictly **`PENDING_WET_LAB_BENCH`** / **`PENDING_TTU_CPFTMW`**.

---

## 1. Run Provenance & Timeout Recovery Contrast

- **Input Structure:** `examples/student_inputs/CHEM312test_allyl_formate_h2o_dimer.xyz` (`15` atoms: `12` allyl formate + `3` H2O, `C4H8O3`, `Q=0`, `M=1`)
- **Staged Artifact Directory:** `CHEM312test/seat2_geom_dimer/m3_bsse_artifact/staged/7e30821b0d8e1fb42d87bd725372e8a7621e2fe9b032a195f5fce3f2a252fd8d/`
- **Recovery Run (`Run 50956489069`, `PASSED`):**
  - `crest --nci` generated **`63` conformers** (`0 min 57.11 s` wall time).
  - `max_refine_conformers = 1`; geometry optimization & harmonic Hessian at **`B3LYP-D3BJ/def2-TZVP`** (`gas`, `N_imag = 0`, `G_298 = -382.99337896 Ha`, `E_dimer_opt = -383.07886753 Ha`).
  - 5-leg Boys-Bernardi counterpoise BSSE at **`wB97M-V/def2-TZVP`** (`gas`, `grid_level = 4`, `nlcgrid_level = 2`, `mass_convention = monoisotopic_principal_isotope`).
  - Total wall time: **`93.6 min`** (`52%` of the 180-min workflow cap); `HANDOFF_EXIT = 0`.
- **Contrast vs. Default Run (`Run 50927341154`, `CANCELLED`):**
  - Workflow defaults (`opt_method = r2SCAN-D4`, `basis = def2-TZVPD`, `max_refine_conformers = 3`) ran `44.2 min` on `dimer_conf_01` optimization plus `134+ min` on silent `grids.level = 5` Hessian/refinement before hitting the `180-min` timeout (`3h 0m 20s`), producing zero saved diagnostic artifacts.

---

## 2. Cyclic Bifurcated Hydrogen-Bond Geometry (`refined.xyz`, `B3LYP-D3BJ/def2-TZVP`)

The global `crest --nci` + `B3LYP-D3BJ/def2-TZVP` minimum adopts a **cyclic bifurcated hydrogen-bonded ring** in which water donates a primary H-bond to the ester carbonyl oxygen `O=C(5)` while simultaneously accepting two weak cooperative `C-H...O_w` interactions from the vinyl and methylene hydrogens (0-indexed atom numbering matching `refined.xyz`):

| Interaction | Atom Indices (`0-idx` / `1-idx`) | Distance (`A`) | Angle (`deg`) | Role |
| --- | --- | ---: | ---: | --- |
| **`O_w-H(14)...O=C(5)`** | `O(12)-H(14)...O(5)` / `13-15...6` | **`1.9015`** | `166.35` | Primary H-bond donor to carbonyl `O=C` |
| **`R(O_w...O=C)`** | `O(12)...O(5)` / `13...6` | **`2.8547`** | — | Heavy-atom donor-acceptor distance |
| `C(0)-H(6)...O_w(12)` | `C(0)-H(6)...O(12)` / `1-7...13` | **`2.3729`** | `144.40` | Cooperative secondary vinyl `C-H...O_w` contact |
| `C(2)-H(9)...O_w(12)` | `C(2)-H(9)...O(12)` / `3-10...13` | **`2.4833`** | `145.38` | Cooperative secondary methylene `C-H...O_w` contact |

---

## 3. 5-Leg Boys-Bernardi Counterpoise BSSE Energetics (`wB97M-V/def2-TZVP`, Gas Phase)

### 3A. Raw Electronic Energies (`bsse_counterpoise.json`)

| Leg | Symbol | Description | Energy (`Ha`) |
| --- | --- | --- | ---: |
| Dimer (DCBS) | `E_AB(AB)` | `e_dimer_hartree` (`AllylFormate...H2O` at dimer geom) | `-382.90820907` |
| Monomer A (MCBS) | `E_A*(A)` | `e_monomer_a_hartree` (allyl formate at dimer geom) | `-306.46515431` |
| Monomer B (MCBS) | `E_B*(B)` | `e_monomer_b_hartree` (`H2O` at dimer geom) | `-76.42950270` |
| Monomer A (DCBS ghost) | `E_A*(AB)` | `e_monomer_a_dcbs_hartree` (allyl formate + ghost `H2O`) | `-306.46536963` |
| Monomer B (DCBS ghost) | `E_B*(AB)` | `e_monomer_b_dcbs_hartree` (`H2O` + ghost allyl formate) | `-76.43044376` |
| Relaxed Monomer A | `E_A^0(A)` | `e_monomer_a_relaxed_hartree` (isolated `B3LYP-D3BJ/def2-TZVP` opt geom) | `-306.46586660` |
| Relaxed Monomer B | `E_B^0(B)` | `e_monomer_b_relaxed_hartree` (isolated `B3LYP-D3BJ/def2-TZVP` opt geom) | `-76.42962150` |

### 3B. Counterpoise Decomposition Summary

| Quantity | Formula | Value (`Ha`) | Value (`kcal/mol`) | Value (`kJ/mol`) |
| --- | --- | ---: | ---: | ---: |
| Raw Vertical Interaction (`E_int_raw`) | `E_AB(AB) - [E_A*(A) + E_B*(B)]` | `-0.01355206` | **`-8.5040`** | `-35.5809` |
| Counterpoise Vertical Interaction (`E_int_CP`) | `E_AB(AB) - [E_A*(AB) + E_B*(AB)]` | `-0.01239567` | **`-7.7784`** | `-32.5448` |
| **BSSE Correction** (`BSSE`) | `E_int_CP - E_int_raw` | `+0.00115639` | **`+0.7256`** | `+3.0361` |
| Monomer A Deformation (`dE_def(A)`) | `E_A*(A) - E_A^0(A)` | `+0.00071229` | **`+0.4470`** | `+1.8701` |
| Monomer B Deformation (`dE_def(B)`) | `E_B*(B) - E_B^0(B)` | `+0.00011880` | **`+0.0745`** | `+0.3119` |
| Total Deformation (`dE_def_tot`) | `dE_def(A) + dE_def(B)` | `+0.00083109` | **`+0.5215`** | `+2.1821` |
| **Total CP Binding Energy (`dE_bind_CP`)** | **`E_int_CP + dE_def_tot`** | **`-0.01156458`** | **`-7.2569`** | **`-30.3628`** |

---

## 4. Equilibrium Rotational Constants & Principal Dipole (TTU CP-FTMW Blind Search)

Computed on `refined.xyz` (`B3LYP-D3BJ/def2-TZVP`, `monoisotopic_principal_isotope` masses, `I = [214.2677, 231.4235, 380.6309] amu*A^2`):

- **Rotational Constants (MHz):** `A_e = 2358.63`, `B_e = 2183.78`, `C_e = 1327.74` (`B_e + C_e = 3511.52 MHz`, near-oblate asymmetric top `kappa = +0.661`)
- **Principal Dipole Moment (Debye):** `mu_a = 1.3045 D`, `mu_b = 0.2765 D`, `mu_c = 0.0922 D`, **`mu_total = 1.3366 D`** (predominantly $a$-type transitions in `8-18 GHz` supersonic-jet CP-FTMW; experimental assignment `PENDING_TTU_CPFTMW`)

---

## 5. `scripts/vdw_titration_diff.py` Output & CLI UX Friction

Executed `C:\Python314\python.exe scripts/vdw_titration_diff.py` (`exit 0`) combining M1 `pyscf.json` and M3 `bsse_counterpoise.json`:

- **Outputs (normalized from Windows CRLF to pure LF):**
  - `CHEM312test/seat2_geom_dimer/vdw_diff.csv` (`765 B`, `CR=0`, raw CRLF `CR=16`)
  - `CHEM312test/seat2_geom_dimer/vdw_diff.md` (`1,498 B`, `CR=0`, raw CRLF `CR=29`)
  - `CHEM312test/seat2_geom_dimer/vdw_diff.json` (`2,739 B`, `CR=0`, raw CRLF `CR=70`)
- **Titration & Shift Status:**
  - `counterpoise_bsse`: `COMPUTED` (`dE_raw = -8.504`, `dE_int_CP = -7.778`, `BSSE = 0.726`, `dE_def_tot = 0.522`, `dE_bind_CP = -7.257 kcal/mol`).
  - `computed_ir_shift`: `PENDING` (`04_crest_nci_dimer_bsse.yml` does not export a dimer harmonic IR JSON).
  - `experimental_atr_shift`: `PENDING` (`PENDING_WET_LAB_BENCH` per `OWN-118`).
- **Observed CLI / Schema Friction (`vdw_titration_diff.py`):**
  1. **Silent `--monomer-json` ignore & intensity mismatch:** Because `04_crest_nci_dimer_bsse.yml` emits no `--dimer-json`, `analyze_vdw_complexation()` (line 690) skips `--monomer-json` completely (not even hashing `M1 pyscf.json` into `inputs_sha256`!). Furthermore, `select_co_band()` (line 589) requires IR intensities (`MissingIRIntensityError`), whereas `student_conformers.yml`'s `pyscf.json` only stores `frequencies_cm1` with zero `ir_intensities_km_mol`.
  2. **Windows CRLF emission (`UX-42`):** `write_summary_csv` (`csv.writer` default `lineterminator='\r\n'`) and `main()` (`Path.write_text` without `newline='\n'`) wrote `16` / `29` / `70` CR bytes across CSV/MD/JSON on Windows before manual normalization.
