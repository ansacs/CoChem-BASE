# CHEM 312L AI Usage & Provenance Log (`AI_Usage_Log.md`)

- **Course:** CHEM 312 / 312L — Organic Chemistry II Laboratory (Cumberland University)
- **External Spectroscopy Collaborator:** Tennessee Tech University (CP-FTMW Microwave Spectroscopy)
- **Team / Student Handles:** `CHEM312test` (`team_id=TEAM_99`); `CHEM312test_S1` (Seat 1), `CHEM312test_S2` (Seat 2), `CHEM312test_S3` (Seat 3), `CHEM312test_SeatL` (Seat L)
- **Assigned Molecule / Reaction Track:** Allyl formate (`prop-2-en-1-yl formate`, `C4H6O2`, 12 atoms, `C=CCOC=O`); 1:1 complex `allyl_formate...H2O` (`C4H8O3`, 15 atoms); Week 10 Q=0, M=1 acid-shuttle NAS esterification (`allyl alcohol + formic acid + CH3SO3H`, `C5H12O6S`, 24 atoms)
- **Public Fork URL:** `PENDING` (local simulated E2E workspace `ansacs_CoChem-BASE`)

---

## Course Policy Summary

1. **Disclose every AI tool** used for writing help, debugging CLI commands, literature study, or geometry preparation.
2. **Never fabricate or alter measured or computed data.** Every reported energy, vibrational frequency, barrier height, rotational constant, and SHA-256 hash in Milestone PDFs (`M1`–`M4`) must originate verbatim from verified GitHub Actions runs, Codespace script outputs, or wet-lab Nicolet iS50 ATR-FTIR (`0.5 cm^-1`) spectra. Unexecuted stages are marked `PENDING`.
3. **Commit this file** (`AI_Usage_Log.md`, exact casing, pure LF, zero PII) in the team bundle and include it with every Milestone submission (`M1`–`M4`).

---

## Week 1–15 Milestone AI Disclosure Table (Simulated CHEM312test E2E)

| Milestone / Weeks | Date (YYYY-MM-DD) | Student Handle(s) | AI Tool & Model (or `None`) | Purpose / Prompt Summary | Verification Performed by Student |
| --- | --- | --- | --- | --- | --- |
| **M1** (W01–W04: Lit, Stoichiometry, Safety, Monomer Conformers) | 2026-12-21 | `CHEM312test_S1`, `CHEM312test_S2` | Antigravity swarm seats (`seat1-h`, `seat2-h`) | Literature search & verification for allyl formate rotational/IR precedent; microscale stoichiometry & safety plan; RDKit ETKDGv3 + MMFF94 12-atom monomer and 15-atom H2O dimer starting `.xyz` generation | Literature DOIs verified directly (`PENDING` for unreached refs); monomer/dimer geometries checked via `geometry_preflight_check.json`; `student_conformers.yml` GitHub Actions run `PENDING` |
| **M2** (W05–W07: Isotopologue, ATR-FTIR & KK Correction) | 2026-12-21 | `CHEM312test_S1`, `CHEM312test_S3` | Antigravity swarm (`seat1-h`, `seat3-h`, simulation setup) | Planned Week 6 formyl-d1 (`DCOOCH2CH=CH2`) stoichiometry & Kraitchman/C-D shift audit; Wave 2 `SYNTHETIC_QM_DERIVED_TOOL_TEST_NOT_EXPERIMENTAL` CLI dry-run of `scripts/kk_atr_correct.py` and `scripts/fermi_deperturb.py` on causal synthetic allyl formate diamond ATR spectrum | `kk_atr_correct.py` (`exit 0`, `delta_nu=+2.5 cm^-1`, pure-LF `output_csv_sha256=53085a07bf72a4f437e84b3455979b537d0e01a4f5692c808ae33925b47ee8ed`) & `fermi_deperturb.py` (`exit 0`, `|W|=10.5447 cm^-1`) verified on synthetic data; wet-lab Nicolet iS50 ATR-FTIR remains `PENDING_WET_LAB_BENCH` |
| **M3** (W07–W11: GVPT2, Fermi, NCI BSSE, Week 10 NAS Prep) | 2026-12-21 | `CHEM312test_S2`, `CHEM312test_S3` | Antigravity swarm seat (`seat3-h`) + RDKit `2025.09.6` | Constructed strictly 1-to-1 atom-mapped, MMFF94-relaxed 24-atom Q=0, M=1 `R.xyz` (`reactant.xyz`), `Int_tet.xyz`, and `P.xyz` (`product.xyz`) starting geometries (`C5H12O6S`) for `06_aimnet2_neb_pyscf_rxn_profile.yml` | Verified via `CHEM312test/seat3_spec_nas/nas_preflight_check.json` (element sequence `[sym_0..sym_23]`, finite coords, `r_ij >= 0.90 A`, heavy MST `<= 5.0 A`, `C_formyl-O_allyl` & `C_formyl-O_water` bond transitions); Actions `04`/`05`/`06` runs `PENDING` |
| **M4** (W12–W15: NAS Synthesis, SPCAT 8–18 GHz, FactLedger & SI) | 2026-12-21 | `CHEM312test_S3`, `CHEM312test_SeatL` | Antigravity swarm (`seat3-h`, `seat-l-he`) | Simulated Week 12–15 provenance staging (`AI_Usage_Log.md` initialization, preflight aggregation, UX friction logging) | `07_spcat_8_18ghz_prediction.yml`, `scripts/fact_ledger.py --verify`, and `scripts/lead_preflight_signoff.py` final bundle SHA-256 `PENDING` |

---

## Student Attestation

We certify that this log accurately discloses all AI assistance used during the simulated `CHEM312test` (`TEAM_99`) Week 1–15 run, and that no energies, vibrational frequencies, rotational constants, Actions Run URLs, or SHA-256 hashes have been fabricated. All unexecuted wet-lab and GitHub Actions steps remain explicitly marked `PENDING`.

- **Signed (Handles & Date):** _`CHEM312test_S1, CHEM312test_S2, CHEM312test_S3, CHEM312test_SeatL, 2026-12-21`_

## Simulated E2E Validation Entry (`TEAM_99`, W01–W15)
- Zero real student PII (zero emails, zero A-numbers, zero phone numbers, zero at-sign symbols).
- Simulated Pillar-8 provenance record for `CHEM312test` (`allyl formate`, `C4H6O2` / `C5H12O6S` Week 10 NAS).
