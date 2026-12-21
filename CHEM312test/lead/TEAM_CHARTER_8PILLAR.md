# TEAM_99 (`CHEM312test`) — 8-Pillar Team Kickoff Charter

- **Course / Term:** CHEM 312 / 312L (`2027SP`), Cumberland University (partnering with Tennessee Tech University CP-FTMW Collaborator)
- **Target System:** Allyl formate (`prop-2-en-1-yl formate`, `C=CCOC=O`, `C4H6O2`, 12 atoms, `Q=0`, `M=1`, InChIKey-14 `ZHHZHHSFKCANOC`) — slight triple-to-double bond variant of `TEAM_01` propargyl formate (`C#CCOC=O`)
- **Isotopologue:** Formyl-`d1` allyl formate (`[2H]C(=O)OCC=C`, `87.043056 u`, `+1.006277 Da` shift over parent `86.036779 u`)
- **1:1 VdW Complexes:** `allyl_formate...H2O` (`C4H8O3`, 15 atoms, `monomer_a_atoms=12`) and `allyl_formate...CO2` (`C5H6O4`, 15 atoms, `monomer_a_atoms=12`)
- **Week 10 Track-B NAS:** Acid-shuttle esterification (`CH3SO3H` surrogate, `Q=0`, `M=1`, `solvent=acetonitrile`, `C5H12O6S`, 24 atoms): `R` (`IQMOUPVARBCAOZ`) -> `TS1` -> `Int_tet` (`CGFRGESCEAJOIR`) -> `TS2` -> `P` (`XLHUMXYASGLHHP`)
- **TargetCard:** `CHEM312test/TEAM_99_TargetCard.json` (`cochem.student-target-card/1`)
- **Zero-PII Rule (HC-4 / G5):** Team artifacts contain zero student names, emails, at-signs, phone numbers, or A-numbers. Only zero-PII handles are used below.

## Roster & Exclusive Write Locks

| Seat | Zero-PII Handle | Role | Exclusive Repo Write Lock |
| --- | --- | --- | --- |
| Seat L | `CHEM312test_SeatL` | Group Project Lead (**fixed all semester**, Ruling `6a`) | `CHEM312test/TEAM_99_TargetCard.json`, `CHEM312test/UX_FRICTION_LOG.md`, `CHEM312test/lead/*` |
| Seat 1 | `CHEM312test_S1` | Rotating Student (Lit / Stoichiometry / Safety / GVPT2 lead) | `CHEM312test/seat1_lit_gvpt2/*` |
| Seat 2 | `CHEM312test_S2` | Rotating Student (3D Geometry / Conformers / Dimer BSSE lead) | `CHEM312test/seat2_geom_dimer/*` |
| Seat 3 | `CHEM312test_S3` | Rotating Student (Spectroscopy / AI Log / Week 10 NAS lead) | `CHEM312test/seat3_spec_nas/*` |

## 8-Pillar Assignment & Rotation Matrix (`VALID_PILLARS` Exact Keys)

Every pillar maps 1-to-1 to the exact keys validated by `scripts/lead_preflight_signoff.py` (`VALID_PILLARS`):

| Pillar Key | Primary Wave 1-2 Owner | Secondary / Rotation Reviewer | Core Deliverable & Cross-Pillar Bridge |
| --- | --- | --- | --- |
| `PILLAR-1-SYNTHESIS` | `CHEM312test_S1` | `CHEM312test_S2` | Microscale stoichiometry (`5.0 mmol` allyl alcohol + `7.5 mmol` HCOOH/DCOOH + `60 mg` Amberlyst-15 + `300 mg` 3A sieves) |
| `PILLAR-2-PURIFICATION` | `CHEM312test_S2` | `CHEM312test_S3` | Hickman distillation + `< 50 ppm` H2O drying workflow & sample-chain prep |
| `PILLAR-3-SPECTROSCOPY` | `CHEM312test_S3` | `CHEM312test_S1` | Nicolet iS50 ATR-FTIR (`0.5 cm^-1`, `n_1=2.417`, `45.0 deg`) KK correction, Fermi dyad, split GC-MS isomer lock (`methyl acrylate` / `vinyl acetate` absent) |
| `PILLAR-4-LITERATURE` | `CHEM312test_S1` | `CHEM312test_SeatL` | Verified rotational/IR precedent table (zero fabricated DOIs; unreachable refs marked `PENDING`) & supersonic-jet gap statement |
| `PILLAR-5-COMPUTATIONAL` | `CHEM312test_S2` (M1/M3 dimer) & `CHEM312test_S1` (GVPT2) & `CHEM312test_S3` (W10 NAS) | `CHEM312test_SeatL` | M1 `student_conformers.yml` (`crest_seeds:4`, `r2SCAN-D4`, `frequencies:true`), M3 `04_crest_nci_dimer_bsse.yml` (`monomer_a_atoms:12`, `def2-TZVPD`), M3 `05_gvpt2_6shard_anharmonic.yml` (`step_size:0.04`), W10 `06_aimnet2_neb_pyscf_rxn_profile.yml` (`charge:0`, 5-pt atom-mapped), M4 `07_spcat_8_18ghz_prediction.yml` |
| `PILLAR-6-WRITING` | `CHEM312test_S1` (M1) / `CHEM312test_S3` (M2/M4) | `CHEM312test_SeatL` | Milestone PDFs (`M1`-`M4`) with clickable public-fork Actions URLs, commit SHAs, `FactLedger` SHA-256, and zero-PII `CHEM312test/seat3_spec_nas/AI_Usage_Log.md` |
| `PILLAR-7-SAFETY-GREEN-QA` | `CHEM312test_S1` | `CHEM312test_SeatL` | Allyl alcohol acute toxicity/lacrymator fume-hood controls, sealed-vial transfer, zero chlorinated solvents, `scripts/purity_efactor_card.py` |
| `PILLAR-8-PROVENANCE-ARCHIVAL` | `CHEM312test_SeatL` | `CHEM312test_S3` | `FactLedger.json` verify, `student/handoff.py` verify, `scripts/stage_si_archive_candidate.py` (Zenodo/Zotero), Friday `17:00 CT` `lead_preflight_signoff.py` Drive drop |

## Operational Guardrails & Pre-Flight Checks

1. **Serialized Commits & Distinct Pillar SHAs:** The coordinator serializes `git commit --only CHEM312test/<seat_dir>/...` so `.git/index.lock` never collides and every rotated pillar records a **distinct 40-hex commit SHA** (`DUPLICATE_PILLAR_COMMIT_SHA` enforced by `lead_preflight_signoff.py`).
2. **Team AI Usage Log Flag:** Pass `--ai-usage-log CHEM312test/seat3_spec_nas/AI_Usage_Log.md` to `scripts/lead_preflight_signoff.py` (repo-root `AI_Usage_Log.md` stays untouched).
3. **12-Atom GVPT2 Cap Guard (`05_gvpt2_6shard_anharmonic.yml`):** `plan_eq_hessian` has a `90 min` timeout (only shards have `300 min`). Feed the verified M1 global-minimum skew-cis conformer XYZ (`n_imag == 0`), use validated `step_size: '0.04'` (`0.025..0.05`), and prefer `B3LYP-D3BJ` for `def2-TZVP` to avoid meta-GGA timeout.
4. **24-Atom W10 NAS Guard (`06_aimnet2_neb_pyscf_rxn_profile.yml`, `180 min` cap):** Flip default `charge` from `'-1'` to `'0'`. Stage atom-mapped, pre-relaxed `R.xyz` + `Int_tet.xyz` + `P.xyz` (`C5H12O6S`, all `r_ij >= 0.90 A`) so 5-point stepwise mode engages and satisfies G3 (`R`/`Int_tet`/`P` `n_imag == 0`; `TS1`/`TS2` `n_imag == 1`).
5. **Weekly Checkpoints:**
   - **Coaching-only weeks:** `W01, W02, W04, W05, W06, W08, W09, W12, W15`
   - **Compute-trigger weeks:** `W03` (M1 monomer), `W07` (M2 + GVPT2), `W10` (M3 dimer + W10 NAS `rxn_export_v1`), `W13` (M4 SPCAT 8-18 GHz + Zenodo SI Candidate)
6. **Zero-PII Audit Before Friday Drop:** Verify `0` CR bytes (pure LF), `0` email addresses / at-signs, `0` hardcoded secrets, and exact `TEAM_99_TargetCard.json` formula/charge/multiplicity match before calling `lead_preflight_signoff.py`.
