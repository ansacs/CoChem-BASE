"""Generate synthetic single-bounce diamond ATR-FTIR spectrum for CHEM312test M2 CLI dry-run.

TAG: SYNTHETIC_QM_DERIVED_TOOL_TEST_NOT_EXPERIMENTAL
Uses Maxwell/Fresnel causal damped-Lorentzian forward optics (0.5 cm^-1 Nicolet iS50 grid)
for allyl formate (C=CCOC=O) with a C=O fundamental + weak Fermi satellite.
"""

from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import kk_atr_correct as kk  # noqa: E402


OUT_DIR = Path(__file__).resolve().parent
CSV_PATH = OUT_DIR / "SYNTHETIC_allyl_formate_diamond_atr.csv"
META_PATH = OUT_DIR / "SYNTHETIC_spectrum_metadata.json"


def main() -> int:
    nu = np.arange(400.0, 4000.5, 0.5, dtype=np.float64)
    # Causal oscillators (nu0_cm1, gamma_cm1, strength_cm2)
    # C=O fundamental (~1732 cm^-1) + weak Fermi satellite (~1708 cm^-1) + C=C + C-O-C + C-H
    oscillators = [
        (1185.0, 22.0, 16000.0),
        (1648.0, 14.0, 4000.0),
        (1708.0, 12.0, 4500.0),
        (1732.0, 14.0, 18000.0),
        (2950.0, 35.0, 5000.0),
    ]
    n_inf_true = 1.395
    n_hat = kk.damped_lorentzian_refractive_index(nu, oscillators=oscillators, n_inf=n_inf_true)
    fwd = kk.fresnel_atr_forward(n_hat, n_crystal=2.417, angle_deg=45.0)
    atr_abs = fwd["atr_absorbance"]

    lines = [
        "# SYNTHETIC_QM_DERIVED_TOOL_TEST_NOT_EXPERIMENTAL",
        "# Simulated Nicolet iS50 single-bounce diamond ATR-FTIR (0.5 cm^-1, 45.0 deg, n1=2.417)",
        "wavenumber_cm1,atr_absorbance",
    ]
    for x, y in zip(nu, atr_abs):
        lines.append(f"{x:.1f},{y:.8f}")
    CSV_PATH.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))

    meta = {
        "provenance_tag": "SYNTHETIC_QM_DERIVED_TOOL_TEST_NOT_EXPERIMENTAL",
        "molecule": "allyl formate (C=CCOC=O, C4H6O2)",
        "grid_cm1": {"start": 400.0, "stop": 4000.0, "step": 0.5, "n_points": int(nu.size)},
        "n_inf_true": n_inf_true,
        "n_crystal": 2.417,
        "angle_deg": 45.0,
        "oscillators_nu0_gamma_strength": oscillators,
    }
    META_PATH.write_bytes((json.dumps(meta, indent=2) + "\n").encode("utf-8"))
    print(f"Wrote {CSV_PATH} ({nu.size} points)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
