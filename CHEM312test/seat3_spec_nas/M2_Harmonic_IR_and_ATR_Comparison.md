# CHEM 312L M2 Harmonic IR Analysis & ATR-FTIR Comparison (`CHEM312test_S3`)

- **Team / Student Handle:** `CHEM312test` (`team_id=TEAM_99`) | `CHEM312test_S3` (Seat 3)
- **Target Molecule:** Allyl formate (`prop-2-en-1-yl formate`, `C4H6O2`, 12 atoms, `C=CCOC=O`, `Q=0`, `M=1`)
- **M1 QM Provenance:** GitHub Actions `student_conformers.yml` Run `50926833908` (`B3LYP-D3BJ/def2-TZVP`, gas phase, `grid_level=5`, `n_imaginary_modes=0`, `n_positive_modes=30`)
- **Global Minimum (`conf-005`):** `E = -306.60260093 Ha`, `E0 = -306.50721694 Ha`, `ZPE = 0.09538399 Ha`, `G_298 = -306.53734407 Ha` (`boltzmann_weight_298K = 0.309340` raw; `pyscf.json` SHA-256 `8846419b86f415c061425b496580eabc1e69aa6e2617cf94b68b8da673720ff4`)
- **M3 GVPT2 Status:** `05_gvpt2_6shard_anharmonic.yml` Run `50947522708` (`B3LYP-D3BJ/def2-TZVP`, `step_size=0.04`) — `PENDING`
- **Wet-Lab ATR-FTIR Status (`OWN-118`):** All physical Nicolet iS50 ATR-FTIR experimental frequencies and intensities remain strictly **`PENDING_WET_LAB_BENCH`**.

---

## 1. Full 30-Mode `B3LYP-D3BJ/def2-TZVP` Harmonic Frequency Table (`conf-005`)

All 30 frequencies below are taken verbatim from `pyscf.json` (`Run 50926833908`). Because `student_conformers.yml` exports `frequencies_cm1` without normal-mode eigenvectors or harmonic IR intensities (`IR intensities` and Barone VPT2 anharmonic shifts will arrive in M3 Run `50947522708`), mode character assignments below are group-frequency assignments for skew-cis allyl formate (`CH2=CH-CH2-O-CH=O`).

| Mode | Harmonic `omega` (`cm^-1`) | Assignment / Internal Coordinate Character | Expected Scaling Factor (`B3LYP/TZVP` est.) | Expected Scaled Range (`cm^-1`) |
| --- | ---: | --- | --- | --- |
| 1 | 67.01 | Skeletal torsion (`tau(C2-C3-O4-C5)`) | — (low-freq torsion) | anharmonic / qRRHO (`<100`) |
| 2 | 100.17 | Allyl skeletal torsion (`tau(C1=C2-C3-O4)`) | — | ~90–105 |
| 3 | 237.33 | Formate ester torsion (`tau(C3-O4-C5=O6)`) | — | ~225–245 |
| 4 | 288.81 | Skeletal in-plane bend (`delta(C2-C3-O4)`) | — | ~280–295 |
| 5 | 401.12 | Vinyl-allylic skeletal bend (`delta(C1=C2-C3)`) | — | ~390–405 |
| 6 | 448.10 | Ester skeletal bend (`delta(C3-O4-C5)`) | — | ~435–450 |
| 7 | 655.05 | Formate O-C=O in-plane scissoring (`delta(O4-C5=O6)`) | 0.975–0.985 | ~639–645 |
| 8 | 777.77 | Ester/formyl out-of-plane wag (`gamma(C5-H12)` / `O-C=O` oop) | 0.975–0.985 | ~758–766 |
| 9 | 897.31 | Allyl `C-C` / `C-O` skeletal stretch + `=CH2` rock | 0.970–0.980 | ~870–879 |
| 10 | 956.73 | Vinyl `=CH2` out-of-plane wag (`omega(=CH2)`) | 0.970–0.980 | ~928–938 |
| 11 | 973.84 | Allyl `CH2` rock (`rho(CH2)`) | 0.970–0.980 | ~945–954 |
| 12 | 989.11 | Vinyl `C=C` twist / trans-`HC=CH` out-of-plane wag | 0.970–0.980 | ~959–969 |
| 13 | 1040.77 | Allylic `C2-C3` stretch (`nu(C2-C3)`) | 0.970–0.980 | ~1010–1020 |
| 14 | 1042.58 | Formyl `C5-H12` out-of-plane bend (`gamma(O=C-H)`) | 0.970–0.980 | ~1011–1022 |
| 15 | **1176.77** | **Ester `C-O` stretch (`nu(C5-O4)` / `CH2` twist, mode A)** | 0.968–0.978 | **~1139–1151** |
| 16 | **1193.08** | **Ester `O-CH2` / `C-O-C` stretch (`nu(O4-C3)` + `CH2` twist, mode B)** | 0.968–0.978 | **~1155–1167** |
| 17 | 1300.98 | Vinyl `=CH-` in-plane rock (`delta(=CH)`) | 0.968–0.978 | ~1259–1272 |
| 18 | 1323.70 | Allylic `CH2` wag (`omega(CH2)`) | 0.968–0.978 | ~1281–1295 |
| 19 | 1388.33 | Formyl `C5-H12` in-plane bend (`delta(O=C-H)`) | 0.968–0.978 | ~1344–1358 |
| 20 | 1400.75 | Allylic `CH2` twist / vinyl `=CH2` scissoring mix | 0.968–0.978 | ~1356–1370 |
| 21 | 1462.62 | Vinyl `=CH2` in-plane scissoring (`delta(=CH2)`) | 0.968–0.978 | ~1416–1430 |
| 22 | 1487.19 | Allylic `CH2` scissoring (`delta(CH2)`) | 0.968–0.978 | ~1440–1454 |
| 23 | **1713.14** | **Alkene `C=C` stretch (`nu(C1=C2)`)** | 0.962–0.972 | **~1648–1665** |
| 24 | **1788.36** | **Ester carbonyl `C=O` stretch (`nu(C5=O6)`)** | 0.965–0.975 | **~1726–1744** |
| 25 | 3033.00 | Formyl `C5-H12` stretch (`nu(O=C-H)`) | 0.958–0.966 | ~2906–2930 |
| 26 | 3068.64 | Allylic `CH2` symmetric stretch (`nu_s(CH2)`) | 0.958–0.966 | ~2940–2964 |
| 27 | 3129.22 | Allylic `CH2` antisymmetric stretch (`nu_as(CH2)`) | 0.958–0.966 | ~2998–3023 |
| 28 | 3136.85 | Vinyl `=CH2` symmetric stretch (`nu_s(=CH2)`) | 0.958–0.966 | ~3005–3030 |
| 29 | 3168.40 | Vinyl internal `=CH-` stretch (`nu(=CH-)`) | 0.958–0.966 | ~3035–3061 |
| 30 | 3222.00 | Vinyl `=CH2` antisymmetric stretch (`nu_as(=CH2)`) | 0.958–0.966 | ~3087–3112 |

---

## 2. Scaling & Anharmonic Expectation Ahead of M3 GVPT2 (`Run 50947522708`)

1. **Harmonic Overestimation & Condensed-Phase Ester `nu(C=O)` Target:** Gas-phase harmonic `B3LYP-D3BJ/def2-TZVP` places `nu(C=O)` at `1788.36 cm^-1` and `nu(C=C)` at `1713.14 cm^-1`. Diagonal and off-diagonal anharmonicity typically lowers `nu(C=O)` by `~30–45 cm^-1` in the gas phase (to `~1745–1758 cm^-1`), with neat liquid dielectric/dipole red-shifting bringing the KK-corrected condensed-phase ester `nu(C=O)` into the `1705–1765 cm^-1` window specified in `TEAM_99_TargetCard.json`.
2. **Fermi Resonance Watch Window (`~1700–1760 cm^-1`):** Notice that `2 * nu_11` / combination bands involving `nu_7 (655.05) + nu_13/14 (1040.77/1042.58) ~ 1696–1698 cm^-1` or `2 * nu_9 (2 * 897.31 = 1794.6 cm^-1 harmonic -> ~1730–1750 cm^-1 anharmonic)` sit close to `nu(C=O)` (`~1726–1744 cm^-1`) and `nu(C=C)` (`~1648–1665 cm^-1`), making the `C=O` region a prime candidate for Martin 2x2 Fermi-dyad deperturbation once M3 6-shard GVPT2 (`50947522708`) and wet-lab Nicolet iS50 ATR-FTIR finish.
3. **Isotopologue (`DCOOCH2CH=CH2`) Benchmark Check:** Replacing `H12` on formyl `C5` with deuterium shifts the `3033.00 cm^-1` `C-H` stretch down into `~2100–2260 cm^-1` (`nu_CD / nu_CH ~ 0.734`) and breaks any formyl-bending overtone Fermi resonance near `nu(C=O)`.

---

## 3. Side-by-Side Comparison: Harmonic QM vs. Wet-Lab ATR-FTIR (`PENDING`) vs. Synthetic CLI Dry-Run

Per `OWN-118`, **all experimental Nicolet iS50 ATR-FTIR columns remain `PENDING_WET_LAB_BENCH`**. The final column documents only our Wave 2 `SYNTHETIC_QM_DERIVED_TOOL_TEST_NOT_EXPERIMENTAL` CLI verification (`CHEM312test/seat3_spec_nas/synthetic_bench_dryrun/`).

| Diagnostic / Band | M1 Harmonic `conf-005` (`B3LYP-D3BJ/def2-TZVP`, `cm^-1`) | M3 GVPT2 Anharmonic (`Run 50947522708`) | Experimental Nicolet iS50 Raw ATR (`0.5 cm^-1`) | Experimental KK-Corrected `kappa(nu)` & Fermi | Synthetic CLI Pipeline Dry-Run (`SYNTHETIC_QM_DERIVED_TOOL_TEST_NOT_EXPERIMENTAL`) |
| --- | ---: | --- | --- | --- | --- |
| `nu(C=O)` ester carbonyl | `1788.36` | `PENDING` | `PENDING_WET_LAB_BENCH` | `PENDING_WET_LAB_BENCH` | Raw ATR `1730.0` -> KK `1732.5 cm^-1` (`delta_nu = +2.5 cm^-1`, `kappa = 0.275669`) |
| `C=O` Fermi satellite / dyad | `PENDING` (GVPT2 overtones) | `PENDING` | `PENDING_WET_LAB_BENCH` | `PENDING_WET_LAB_BENCH` | Raw ATR `1707.5` -> KK `1708.5 cm^-1` (`delta_nu = +1.0`); Fermi `nu_1^0 = 1726.2279`, `2*nu_2^0 = 1714.7721`, `|W| = 10.5447 cm^-1`, `theta = 30.745 deg` |
| `nu(C=C)` vinyl stretch | `1713.14` | `PENDING` | `PENDING_WET_LAB_BENCH` | `PENDING_WET_LAB_BENCH` | Raw ATR `1647.5` -> KK `1648.0 cm^-1` (`delta_nu = +0.5 cm^-1`) |
| `nu(C-O-C)` ester stretches | `1176.77` / `1193.08` | `PENDING` | `PENDING_WET_LAB_BENCH` | `PENDING_WET_LAB_BENCH` | Raw ATR `1182.5` -> KK `1186.0 cm^-1` (`delta_nu = +3.5 cm^-1`, `kappa = 0.219895`) |
| `C-H` stretch manifold | `3033.00`–`3222.00` | `PENDING` | `PENDING_WET_LAB_BENCH` | `PENDING_WET_LAB_BENCH` | Raw ATR `2949.5` -> KK `2950.0 cm^-1` (`delta_nu = +0.5 cm^-1`) |
| Tooling SHA-256 / Exit | `pyscf.json` (`8846419b...`) | `PENDING` | `PENDING_WET_LAB_BENCH` | `PENDING_WET_LAB_BENCH` | `kk_atr_correct.py` `exit 0` (`53085a07...`); `fermi_deperturb.py` `exit 0` (`c5cbd59e...`) |
