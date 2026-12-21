# CHEM 312L M2 Synthetic Bench Dry-Run: Kramers-Kronig ATR-FTIR & Fermi Deperturbation (`CHEM312test_S3`)

> **OWN-118 Provenance Tag:** `SYNTHETIC_QM_DERIVED_TOOL_TEST_NOT_EXPERIMENTAL`
> This dry-run exercises `scripts/kk_atr_correct.py` and `scripts/fermi_deperturb.py` end-to-end on a causal Fresnel synthetic diamond ATR-FTIR spectrum of allyl formate (`C4H6O2`, `0.5 cm^-1` grid). **Official `FactLedger.json` wet-lab Nicolet iS50 ATR-FTIR entries remain `PENDING_WET_LAB_BENCH`.**

---

## 1. Synthetic Forward-Optics Input (`SYNTHETIC_allyl_formate_diamond_atr.csv`)

Generated via `generate_synthetic_atr.py` using `kk_atr_correct.damped_lorentzian_refractive_index` and `kk_atr_correct.fresnel_atr_forward` (`n_crystal = 2.417`, `angle_deg = 45.0`, `n_inf = 1.395`, `400.0..4000.0 cm^-1` at `0.5 cm^-1` spacing, `7201` points):
- `C=O` fundamental oscillator: `1732.0 cm^-1` (`gamma = 14.0`, `strength = 18000.0`)
- Weak Fermi satellite: `1708.0 cm^-1` (`gamma = 12.0`, `strength = 4500.0`)
- Additional allyl formate oscillators: `1648.0 cm^-1` (`C=C`), `1185.0 cm^-1` (`C-O-C`), `2950.0 cm^-1` (`C-H`)
- **Input SHA-256:** `9ce03d20a87b9d0138e073c4d76b3b5c15fd56840d0b7b590fd4f468b113f702`

---

## 2. `scripts/kk_atr_correct.py` Execution & Results

Executed with `C:\Python314\python.exe` using Guide flags (`--input ... --n-inf 1.395 --angle-deg 45.0 --n-crystal 2.417 --output-csv ... --output-json ...`) and verified shorthand aliases (`--csv ... --angle 45.0 --crystal diamond`):

- **Exit code:** `0` (both long-flag and shorthand runs)
- **Schema / Mode / Method:** `cochem.kk-atr-correction/1` | `input_mode: absorbance` | `kk_method: fft` | `iterations: 1`
- **Max reflectance residual:** `1.221245e-15`
- **Global C=O dispersion shift:** `nu_max_atr = 1730.0 cm^-1` -> `nu_max_kappa = 1732.5 cm^-1` (`delta_nu = +2.5 cm^-1`)
- **Output CSV (`SYNTHETIC_allyl_formate_kk.csv`) SHA-256 (normalized pure LF):** `53085a07bf72a4f437e84b3455979b537d0e01a4f5692c808ae33925b47ee8ed` (raw Windows-CRLF pre-normalization: `f204b576beebcbb90885586605e5ef497fccec4ae670e12f0848743f017c82b2`)
- **Output JSON (`SYNTHETIC_allyl_formate_kk.json`) SHA-256 (pure LF):** `5a19118bd7682f51bac8d203bb1f5c49571851a0e24ca47491b017074505ff68`

| Peak | `nu_atr` (`cm^-1`) | `nu_kappa` (`cm^-1`) | `delta_nu` (`cm^-1`) | `kappa_peak` | `n_at_kappa_peak` |
| --- | ---: | ---: | ---: | ---: | ---: |
| `C=O` fundamental | 1730.0 | 1732.5 | +2.5 | 0.275669 | 1.373445 |
| `C-O-C` stretch | 1182.5 | 1186.0 | +3.5 | 0.219895 | 1.394934 |
| `C=O` Fermi satellite | 1707.5 | 1708.5 | +1.0 | 0.097531 | 1.450911 |
| `C=C` stretch | 1647.5 | 1648.0 | +0.5 | 0.064198 | 1.419620 |
| `C-H` stretch | 2949.5 | 2950.0 | +0.5 | 0.017506 | 1.390625 |

---

## 3. `scripts/fermi_deperturb.py` Execution & Results

Executed with `C:\Python314\python.exe` on the KK-corrected `C=O` dyad (`nu_+ = 1732.5 cm^-1`, `nu_- = 1708.5 cm^-1`, `R = 0.097531 / 0.275669 = 0.353798`):

- **Exit code:** `0`
- **Schema / Label:** `cochem.fermi-deperturbation/1` | `CHEM312test_allyl_formate_CO_dyad_SYNTHETIC`
- **Unperturbed bright fundamental (`nu_1^0`):** `1726.2279 cm^-1`
- **Unperturbed dark overtone (`2*nu_2^0`):** `1714.7721 cm^-1`
- **Fermi coupling (`|W|`):** `10.5447 cm^-1`
- **Mixing angle (`theta`):** `30.745 deg` (`cos^2 = 0.738663`, `sin^2 = 0.261337`)
- **Roundtrip residuals:** `max_eigenvalue_residual = 2.2737e-13 cm^-1`, `intensity_ratio_residual = 2.1094e-15`
- **Isotopologue collapse check:** `PENDING` (`DCOOCH2CH=CH2` ATR spectrum `PENDING_WET_LAB_BENCH`)
- **Output SHA-256 (normalized pure LF):** `SYNTHETIC_fermi_dyad.json` = `c5cbd59ed78b37c0b043b299edcef24fc728040b9e32831560f045859d47cfe1`, `SYNTHETIC_fermi_dyad.md` = `a90f90c46ec14201f1948182f26341bde7ded96e12a9427006fa50153942c2d7`

---

## 4. Guide vs. CLI Friction Notes (for Seat-L `UX_FRICTION_LOG.md`)

1. **Both Guide command syntaxes pass verbatim:** Long flags (`--input`, `--n-inf`, `--angle-deg`, `--n-crystal`, `--output-csv`, `--output-json`) and shorthand aliases (`--csv`, `--angle`, `--crystal diamond`, `--out`) in `CHEM312L_STEP_BY_STEP_GUIDE.md` lines 129–138, plus `fermi_deperturb.py` lines 145–152, execute cleanly with exit code `0`.
2. **Hardcoded `--n-inf 1.3714` & missing sample CSV (Guide lines 130–131):** Guide references `data/nicolet_is50_hcooh_atr.csv` (absent from `data/`, which only has `series_b_h2co/` and `.gitkeep`) and hardcodes formic acid's `--n-inf 1.3714` without telling students to substitute their target ester's refractive index (vs script default `1.40`) or explaining `input_mode=auto`.
3. **Undocumented `fermi_deperturb.py` flags (Guide lines 145–152):** Guide omits `--i-minus-plus` (lets students pass raw peak intensities `I_-` and `I_+` directly instead of computing `R`) and `--isotopologue-nu` (needed for Week 6/M3 `DCOOCH2CH=CH2` Fermi-collapse check).
4. **Windows CRLF emitted by CLI scripts:** On Windows (`os.linesep == '\r\n'`), `scripts/kk_atr_correct.py` (`csv.writer` default `lineterminator` and `Path.write_text`) and `scripts/fermi_deperturb.py` (`Path.write_text`) emit `\r\n` outputs (`SYNTHETIC_allyl_formate_kk.csv`, `.json`, `SYNTHETIC_fermi_dyad.json`, `.md`).
