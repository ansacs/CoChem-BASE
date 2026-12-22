# CHEM 312L AI Usage & Provenance Log (`AI_Usage_Log.md`)

- **Course:** CHEM 312 / 312L — Organic Chemistry II Laboratory (Cumberland University)
- **External Spectroscopy Collaborator:** Tennessee Tech University (CP-FTMW Microwave Spectroscopy)
- **Team / Student Handles:** `CHEM312test` (`team_id=TEAM_99`); `CHEM312test_S1` (Seat 1), `CHEM312test_S2` (Seat 2), `CHEM312test_S3` (Seat 3), `CHEM312test_SeatL` (Seat L)
- **Assigned Molecule / Reaction Track:** Allyl formate (`prop-2-en-1-yl formate`, `C4H6O2`, 12 atoms, `C=CCOC=O`); 1:1 complex `allyl_formate...H2O` (`C4H8O3`, 15 atoms); Week 10 Q=0, M=1 acid-shuttle NAS esterification (`allyl alcohol + formic acid + CH3SO3H`, `C5H12O6S`, 24 atoms)
- **Public Fork URL:** `https://github.com/ansacs/CoChem-BASE` (simulated E2E workspace `ansacs_CoChem-BASE`)

---

## Course Policy Summary

1. **Disclose every AI tool** used for writing help, debugging CLI commands, literature study, or geometry preparation.
2. **Never fabricate or alter measured or computed data.** Every reported energy, vibrational frequency, barrier height, rotational constant, and SHA-256 hash in Milestone PDFs (`M1`–`M4`) must originate verbatim from verified GitHub Actions runs, Codespace script outputs, or wet-lab Nicolet iS50 ATR-FTIR (`0.5 cm^-1`) spectra. Unexecuted stages are marked `PENDING`.
3. **Commit this file** (`AI_Usage_Log.md`, exact casing, pure LF, zero PII) in the team bundle and include it with every Milestone submission (`M1`–`M4`).

---

## Week 1–15 Milestone AI Disclosure Table (Simulated CHEM312test E2E)

| Milestone / Weeks | Date (YYYY-MM-DD) | Student Handle(s) | AI Tool & Model (or `None`) | Purpose / Prompt Summary | Verification Performed by Student |
| --- | --- | --- | --- | --- | --- |
| **M1** (W01–W04: Lit, Stoichiometry, Safety, Monomer Conformers) | 2026-12-21 | `CHEM312test_S1`, `CHEM312test_S2` | Antigravity swarm seats (`seat1-h`, `seat2-h`) | Literature search & verification (12 DOIs); microscale stoichiometry & safety plan; RDKit ETKDGv3 + MMFF94 monomer/dimer `.xyz` prep; `student_conformers.yml` analysis (incl. Stage-B dedup finding) | `student_conformers.yml` Run `50926833908` (`B3LYP-D3BJ/def2-TZVP`, `N_imag=0`, `conf-005` `G_298=-306.53734407 Ha`, `HANDOFF_EXIT=0`); `W03` `G0`–`G5` `PASS` (`TEAM_99_W03_68f3251b.zip`, `TIER_100_AUTONOMOUS_PASS`) |
| **M2** (W05–W07: Isotopologue, ATR-FTIR & KK Correction) | 2026-12-21 | `CHEM312test_S1`, `CHEM312test_S3` | Antigravity swarm (`seat1-h`, `seat3-h`) | Week 6 formyl-d1 (`DCOOCH2CH=CH2`) stoichiometry & Kraitchman `r_e` test; 30-mode `B3LYP-D3BJ/def2-TZVP` harmonic IR analysis (`M2_Harmonic_IR_and_ATR_Comparison.md`); Wave 2 `SYNTHETIC_QM_DERIVED_TOOL_TEST_NOT_EXPERIMENTAL` CLI dry-run of `kk_atr_correct.py` & `fermi_deperturb.py` | `kk_atr_correct.py` (`exit 0`, `output_csv_sha256=53085a07bf72a4f437e84b3455979b537d0e01a4f5692c808ae33925b47ee8ed`), `fermi_deperturb.py` (`exit 0`, `|W|=10.5447 cm^-1`), `kraitchman_rs.py` (`exit 0`, `|r_s|==|r_e|` to `<3e-7 A`); wet-lab Nicolet iS50 ATR-FTIR remains `PENDING_WET_LAB_BENCH` |
| **M3** (W07–W11: GVPT2, Fermi, NCI BSSE, Week 10 NAS) | 2026-12-22 | `CHEM312test_S1`, `CHEM312test_S2`, `CHEM312test_S3` | Antigravity swarm (`seat1-h`, `seat2-h`, `seat3-h`) + RDKit `2025.09.6` | RDKit 1-to-1 atom-mapped 24-at NAS `.xyz` inputs (`C5H12O6S`); M3 6-shard GVPT2 anharmonic analysis (`Run 50947522708`); 1:1 `AllylFormate...H2O` dimer BSSE & `vdw_titration_diff.py` (`Run 50956489069`); W10 24-at NAS diagnostic report (`Run 50927586533`) | GVPT2 Run `50947522708` (`W07` `G0`–`G5` `PASS`, `TEAM_99_W07_8ef35c55.zip`, `B_0=9424.9334/2042.6133/1847.9687 MHz`); BSSE Run `50956489069` (`dE_bind_CP=-7.2569 kcal/mol`, `N_imag=0`, `W11` caught `UX-66` `UNKNOWN_DIMER_PARTNER_ID`); W10 NAS Run `50927586533` (`R/Int_tet/P` + `W10` `G3 FAIL ACTION-REQUIRED` on `TS1/TS2/P` via `TEAM_99_W10_4cdc1e7c.zip`) |
| **M4** (W12–W15: SPCAT 8–18 GHz, FactLedger & SI) | 2026-12-22 | `CHEM312test_S1`, `CHEM312test_S2`, `CHEM312test_S3`, `CHEM312test_SeatL` | Antigravity swarm (`seat1-h`, `seat2-h`, `seat3-h`, `seat-l-he`) | `07_spcat_8_18ghz_prediction.yml` Top-15 TTU target list (`M4_SPCAT_8_18GHz_Prediction_Report.md`); M4 colloquium synthesis; `fact_ledger.py` & `stage_si_archive_candidate.py` SI packaging; `UX_FRICTION_LOG.md` & `AI_Usage_Log.md` finalization | SPCAT Run `50983635298` (`130` lines, `Q_rot=81.1188`, `kappa=-0.9486`, `FactLedger` `7f9a3a1b...`, `W13` `G0`–`G5` `PASS`, `TEAM_99_W13_bfd2568f.zip`, `TIER_100_AUTONOMOUS_PASS`); combined M1–M4 `FactLedger` & SI archive staged under Seat 2; experimental TTU CP-FTMW stays `PENDING_TTU_CPFTMW` |

---

## Student Attestation

We certify that this log accurately discloses all AI assistance used during the simulated `CHEM312test` (`TEAM_99`) Week 1–15 run, and that no energies, vibrational frequencies, rotational constants, Actions Run URLs, or SHA-256 hashes have been fabricated. All unexecuted wet-lab and GitHub Actions steps remain explicitly marked `PENDING`.

- **Signed (Handles & Date):** _`CHEM312test_S1, CHEM312test_S2, CHEM312test_S3, CHEM312test_SeatL, 2026-12-22`_

## Simulated E2E Validation Entry (`TEAM_99`, W01–W15)
- Zero real student PII (zero emails, zero A-numbers, zero phone numbers, zero at-sign symbols).
- Simulated Pillar-8 provenance record for `CHEM312test` (`allyl formate`, `C4H6O2` / `C5H12O6S` Week 10 NAS).
