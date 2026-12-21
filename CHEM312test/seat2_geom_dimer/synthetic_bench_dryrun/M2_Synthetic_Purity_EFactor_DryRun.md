# M2 Synthetic Purity & Green E-Factor CLI Dry-Run (`TEAM_99` / `CHEM312test_S2`)

> **PROVENANCE TAG:** `SYNTHETIC_QM_DERIVED_TOOL_TEST_NOT_EXPERIMENTAL`
> **OWN-118 HONESTY NOTICE:** All numerical mass, GC-MS purity, and Karl-Fischer/sieve water values in this dry-run are **synthetic tool-test placeholders** used solely to verify `scripts/purity_efactor_card.py` execution and schema output. Official `FactLedger.json` wet-lab entries remain **`PENDING_WET_LAB_BENCH`** until real Cumberland University / TTU laboratory measurements are recorded.

---

## 1. Dry-Run Parameters & TargetCard Anchors

- **Target:** `prop-2-en-1-yl formate` (`allyl formate`, `C=CCOC=O`, `C4H6O2`, `TEAM_99`)
- **AME2020 Monoisotopic Masses (`CHEM312test/TEAM_99_TargetCard.json`):**
  - Parent `HCOOCH2CH=CH2`: `86.036779 u` (`parent-mz = 86.037`)
  - Week-6 formyl-d1 `DCOOCH2CH=CH2`: `87.043056 u` (`isotopologue-mz = 87.043`, `+1.006 Da`, `expected-delta-da = 1`)
- **Microscale Reagent Mass Basis (5.0 mmol scale):**
  - `5.0 mmol` allyl alcohol (`0.2904 g`) + `7.5 mmol` `HCOOH` (`0.3452 g`) or `DCOOH` (`0.3527 g`) + `60 mg` Amberlyst-15 (`0.0600 g`) + `300 mg` 3A molecular sieves (`0.3000 g`)
  - Parent total input mass = `0.9956 g`; synthetic dry-run product mass = `0.3230 g`
  - Formyl-d1 total input mass = `1.0031 g`; synthetic dry-run product mass = `0.3270 g`
- **Python Interpreter:** `C:\Python314\python.exe` (exit code `0` for both cards)

---

## 2. Executed Commands & Verified JSON Outputs

### Card 1 (`purity_card_1` — Parent Allyl Formate)
- **Output file:** `CHEM312test/seat2_geom_dimer/synthetic_bench_dryrun/PurityCard1_SYNTHETIC_DRYRUN.json` (`907 B`, `CR=0`, zero PII)
- **Results:**
  - `e_factor`: `2.0824` (`waste_mass_g = 0.6726`, `product_mass_g = 0.323`, `total_input_mass_g = 0.9956`)
  - `gcms_area_purity_pct`: `98.5` (`gcms_site = CU_or_TTU_Split_GCMS`)
  - `sieve_polished_water_ppm`: `35.0` (`passes_ftmw_50ppm_dry_gate = true`)
  - `parent_ion_mz`: `86.037` (`isotopologue_ion_mz = null`, `observed_delta_mz = null`, `isotopologue_shift_verified = null`)
  - `card_sha256`: `a2cb81a4163fa0f1fc7435a008daf55c0848f269294244580ce909b831af5afd`

### Card 2 (`purity_card_2` — Week-6 Formyl-d1 `DCOOCH2CH=CH2`)
- **Output file:** `CHEM312test/seat2_geom_dimer/synthetic_bench_dryrun/PurityCard2_SYNTHETIC_DRYRUN.json` (`910 B`, `CR=0`, zero PII)
- **Results:**
  - `e_factor`: `2.0676` (`waste_mass_g = 0.6761`, `product_mass_g = 0.327`, `total_input_mass_g = 1.0031`)
  - `gcms_area_purity_pct`: `98.2` (`gcms_site = CU_or_TTU_Split_GCMS`)
  - `sieve_polished_water_ppm`: `34.0` (`passes_ftmw_50ppm_dry_gate = true`)
  - `parent_ion_mz`: `86.037`, `isotopologue_ion_mz`: `87.043`
  - `observed_delta_mz`: `1.006`, `isotopologue_shift_verified`: `true`
  - `card_sha256`: `77659e705500663b58d14bd17bd78caf23b7f7e23fe46ee451e7c0dd609f3828`

---

## 3. Guide vs. Live CLI Flag & UX Friction Audit

1. **Guide `purity_card_1` flags work verbatim:** All 10 flags shown in `student/CHEM312L_STEP_BY_STEP_GUIDE.md` lines 267-277 (`--team-id`, `--card-kind`, `--product-mass-g`, `--total-input-mass-g`, `--gcms-purity-pct`, `--gcms-site`, `--solvent-lock`, `--water-ppm`, `--parent-mz`, `--output-json`) are accepted verbatim by `scripts/purity_efactor_card.py` and exit `0`.
2. **Missing `purity_card_2` isotopologue flags in Guide (silent-null trap):** Guide line 266 titles the snippet `Build Purity Card 1/2 & Green E-Factor JSON`, yet omits `--isotopologue-mz` and `--expected-delta-da`. Verified via `purity_efactor_card.build_purity_card(card_kind='purity_card_2', ...)` that omitting those two flags silently exits `0` with `isotopologue_shift_verified = None` and `observed_delta_mz = None` instead of raising an error.
3. **Hardcoded `TEAM_02`-only solvent lock & missing TargetCard/range checks:** `scripts/purity_efactor_card.py` line 38 only enforces the `HPLC_MeOH` / anti-EtOAc solvent lock when `team_id == "TEAM_02"`, performs no bounds check on `gcms_purity_pct` or `water_ppm`, and has no `--target-card` or `--dry-run-provenance` flag.
4. **Windows CRLF emission in `scripts/purity_efactor_card.py`:** Line 115 calls `args.output_json.write_text(..., encoding="utf-8")` without `newline="\n"`, producing `27` `\r\n` bytes (`CR_count=27`) on Windows until manually normalized to pure LF.
