# CoChem CURE Weekly Coaching Card — TEAM_99 (W10)

- **Status:** `ACTION-REQUIRED`
- **Rubric Tier:** `TIER_65_PI_ASSISTED_REMEDIATION`
- **Archive Digest:** `sha256:4cdc1e7c8f1cb17a...`
- **Compute-Trigger Week:** `YES`
- **Validated (UTC):** `2026-12-22T02:32:19Z`

## Six-Gate Preflight Summary (G0-G5)

| Gate | Scope | Status | Codes |
| :--- | :--- | :--- | :--- |
| **G0** | Cryptographic & Bundle Integrity | `PASS` | NONE |
| **G1** | Target Identity & Pillar Rotation Provenance | `PASS` | NONE |
| **G2** | Geometry Sanity & Kabsch-Hungarian Cross-Team Copy Screen | `PASS` | NONE |
| **G3** | Diffuse-Anion Basis & Stationary-Point Character | `FAIL` | `MINIMUM_HAS_IMAGINARY_MODES`, `TS_INVALID_IMAGINARY_MODE_COUNT`, `TS_IMAGINARY_FREQ_TOO_SMALL` |
| **G4** | IRC & Mass-Balance Continuity | `PASS` | NONE |
| **G5** | FERPA/PII, Originality & License Hygiene | `PASS` | NONE |

## Action Required — Coaching Diagnostics (Zero Answer Keys)

- **[G3 / `MINIMUM_HAS_IMAGINARY_MODES`]** A local minimum with a completed Hessian must have 0 imaginary frequencies (`n_imag == 0`). Displace along the imaginary mode and re-optimize.
- **[G3 / `TS_INVALID_IMAGINARY_MODE_COUNT`]** A transition state with a completed Hessian must have exactly 1 imaginary frequency (`n_imag == 1`). Re-polish with Sella/Berny TS optimization.
- **[G3 / `TS_IMAGINARY_FREQ_TOO_SMALL`]** Transition-state imaginary frequency magnitude must be >= 50 cm^-1 to distinguish a true saddle point from numerical noise.

---
_Automated zero-PII CoChem CURE Matrix v1.2.0 preflight coaching card (no conformer, rotational, or barrier answer keys disclosed)._
