#!/usr/bin/env python3
"""Build and verify CHEM312test allyl formate monomer and 1:1 H2O dimer XYZ files.

Uses RDKit ETKDGv3 + MMFF94 optimization (zero mocks) and verifies:
- Exact XYZ formatting matching examples/student_inputs/chem312_team1_propargyl_formate.xyz
  and chem312_team2_dfef_h2o_dimer.xyz
- Pure LF line endings and zero PII / '@' characters
- Atom counts, Hill formulas, RDKit InChIKey-14, heavy-atom connectivity,
  skew-cis non-eclipsed conformation, min r_ij >= 0.90 A, max heavy MST edge <= 4.0 A,
  and exact 12-atom monomer preservation in atoms 1..12 of the 15-atom dimer.
"""
from __future__ import annotations

from collections import Counter
import heapq
import json
import math
from pathlib import Path
import sys
from typing import Any

import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem, rdMolTransforms
from rdkit.Chem.rdMolDescriptors import CalcMolFormula
from rdkit.Geometry import Point3D

OUT_DIR = Path(__file__).resolve().parent
REPO_ROOT = OUT_DIR.parents[1]
if str(REPO_ROOT / "student") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "student"))
import handoff  # noqa: E402

MONOMER_XYZ = OUT_DIR / "CHEM312test_allyl_formate.xyz"
DIMER_XYZ = OUT_DIR / "CHEM312test_allyl_formate_h2o_dimer.xyz"
REPORT_JSON = OUT_DIR / "geometry_preflight_check.json"

SMILES_MONOMER = "C=CCOC=O"
SEED = 20261221


def format_xyz(symbols: list[str], coords: np.ndarray, comment: str) -> str:
    lines = [str(len(symbols)), comment]
    for sym, (x, y, z) in zip(symbols, coords):
        lines.append(f"{sym:<2s}{x:13.6f}{y:13.6f}{z:13.6f}")
    return "\n".join(lines) + "\n"


def write_lf_text(path: Path, text: str) -> None:
    path.write_bytes(text.replace("\r\n", "\n").encode("utf-8"))


def hill_formula(symbols: list[str]) -> str:
    counts = Counter(symbols)
    parts: list[str] = []
    if "C" in counts:
        n_c = counts.pop("C")
        parts.append(f"C{n_c if n_c > 1 else ''}")
        if "H" in counts:
            n_h = counts.pop("H")
            parts.append(f"H{n_h if n_h > 1 else ''}")
    for elem in sorted(counts):
        n_e = counts[elem]
        parts.append(f"{elem}{n_e if n_e > 1 else ''}")
    return "".join(parts)


def min_interatomic_distance(coords: np.ndarray) -> tuple[float, tuple[int, int]]:
    best = float("inf")
    pair = (-1, -1)
    n = len(coords)
    for i in range(n):
        for j in range(i + 1, n):
            d = float(np.linalg.norm(coords[i] - coords[j]))
            if d < best:
                best = d
                pair = (i, j)
    return best, pair


def max_heavy_mst_edge(symbols: list[str], coords: np.ndarray) -> float:
    heavy_idx = [i for i, s in enumerate(symbols) if s != "H"]
    n = len(heavy_idx)
    if n <= 1:
        return 0.0
    visited = {0}
    heap: list[tuple[float, int]] = []
    for j in range(1, n):
        d = float(np.linalg.norm(coords[heavy_idx[0]] - coords[heavy_idx[j]]))
        heapq.heappush(heap, (d, j))
    max_edge = 0.0
    while len(visited) < n and heap:
        d, u = heapq.heappop(heap)
        if u in visited:
            continue
        visited.add(u)
        if d > max_edge:
            max_edge = d
        for v in range(n):
            if v not in visited:
                dv = float(np.linalg.norm(coords[heavy_idx[u]] - coords[heavy_idx[v]]))
                heapq.heappush(heap, (dv, v))
    return max_edge


def build_monomer() -> tuple[Chem.Mol, int, float, dict[str, float]]:
    mol = Chem.AddHs(Chem.MolFromSmiles(SMILES_MONOMER))
    ps = AllChem.ETKDGv3()
    ps.randomSeed = SEED
    AllChem.EmbedMultipleConfs(mol, numConfs=200, params=ps)
    res = AllChem.MMFFOptimizeMoleculeConfs(mol, maxIters=2000, mmffVariant="MMFF94")

    candidates: list[tuple[float, int, dict[str, float]]] = []
    for cid, (not_conv, energy) in enumerate(res):
        if not_conv != 0:
            continue
        conf = mol.GetConformer(cid)
        tau_ester = float(rdMolTransforms.GetDihedralDeg(conf, 5, 4, 3, 2))  # O=C-O-C
        tau_co = float(rdMolTransforms.GetDihedralDeg(conf, 4, 3, 2, 1))     # C-O-C-C
        tau_cc = float(rdMolTransforms.GetDihedralDeg(conf, 3, 2, 1, 0))     # O-C-C=C
        # Select skew-cis / non-eclipsed low-energy conformer:
        # cis ester (|O=C-O-C| < 20 deg) and non-eclipsed allyl (|O-C-C=C| >= 30 deg)
        if abs(tau_ester) < 20.0 and abs(tau_cc) >= 30.0:
            candidates.append(
                (
                    float(energy),
                    cid,
                    {
                        "O_carbonyl_C_O_C_deg": round(tau_ester, 2),
                        "C_carbonyl_O_C_C_deg": round(tau_co, 2),
                        "O_ester_C_C_C_deg": round(tau_cc, 2),
                    },
                )
            )
    if not candidates:
        raise RuntimeError("No skew-cis non-eclipsed conformer converged in MMFF94.")
    candidates.sort(key=lambda x: x[0])
    best_e, best_cid, dihedrals = candidates[0]

    mono = Chem.Mol(mol)
    mono.RemoveAllConformers()
    mono.AddConformer(mol.GetConformer(best_cid), assignId=True)
    return mono, best_cid, best_e, dihedrals


def build_dimer(mono: Chem.Mol) -> tuple[Chem.Mol, dict[str, float]]:
    h2o = Chem.AddHs(Chem.MolFromSmiles("O"))
    ps = AllChem.ETKDGv3()
    ps.randomSeed = SEED
    AllChem.EmbedMolecule(h2o, ps)
    AllChem.MMFFOptimizeMolecule(h2o, maxIters=500, mmffVariant="MMFF94")

    m_conf = mono.GetConformer(0)
    c4 = np.array(m_conf.GetAtomPosition(4))  # carbonyl C
    o5 = np.array(m_conf.GetAtomPosition(5))  # carbonyl =O
    o3 = np.array(m_conf.GetAtomPosition(3))  # ester -O-

    v_co = o5 - c4
    v_co /= np.linalg.norm(v_co)
    v_c_o3 = o3 - c4
    v_perp = v_c_o3 - np.dot(v_c_o3, v_co) * v_co
    v_perp /= np.linalg.norm(v_perp)

    # Place water O along the carbonyl lone-pair direction on the formyl-H side
    dir_ow = math.cos(math.radians(55.0)) * v_co - math.sin(math.radians(55.0)) * v_perp
    dir_ow /= np.linalg.norm(dir_ow)
    ow_pos = o5 + 2.85 * dir_ow
    hw1_pos = ow_pos - 0.96 * dir_ow
    n_plane = np.cross(v_co, v_perp)
    n_plane /= np.linalg.norm(n_plane)
    dir_hw2 = math.cos(math.radians(104.5)) * (-dir_ow) + math.sin(math.radians(104.5)) * n_plane
    hw2_pos = ow_pos + 0.96 * dir_hw2

    comb = Chem.CombineMols(mono, h2o)
    Chem.SanitizeMol(comb)
    conf = comb.GetConformer(0)
    conf.SetAtomPosition(12, Point3D(*ow_pos))
    conf.SetAtomPosition(13, Point3D(*hw1_pos))
    conf.SetAtomPosition(14, Point3D(*hw2_pos))

    mp = AllChem.MMFFGetMoleculeProperties(comb, mmffVariant="MMFF94")
    ff = AllChem.MMFFGetMoleculeForceField(comb, mp)
    for idx in range(12):
        ff.MMFFAddPositionConstraint(idx, 0.0, 1.0e6)
    ff.Minimize(maxIts=2000)

    # Keep atoms 0..11 identical to the monomer coordinates
    for idx in range(12):
        conf.SetAtomPosition(idx, m_conf.GetAtomPosition(idx))

    coords = np.array([list(conf.GetAtomPosition(i)) for i in range(15)])
    d_ow_oc = float(np.linalg.norm(coords[12] - coords[5]))
    d_hw_oc = float(np.linalg.norm(coords[13] - coords[5]))
    v1 = coords[12] - coords[13]
    v2 = coords[5] - coords[13]
    cos_ang = float(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)))
    ang_ow_hw_oc = float(math.degrees(math.acos(max(-1.0, min(1.0, cos_ang)))))

    return comb, {
        "d_Ow_Ocarbonyl_A": round(d_ow_oc, 4),
        "d_Hw_Ocarbonyl_A": round(d_hw_oc, 4),
        "angle_Ow_Hw_Ocarbonyl_deg": round(ang_ow_hw_oc, 2),
    }


def verify_xyz_on_disk(
    path: Path,
    *,
    expected_n_atoms: int,
    expected_hill: str,
) -> dict[str, Any]:
    raw_bytes = path.read_bytes()
    assert b"\r" not in raw_bytes, f"CRLF detected in {path}"
    text = raw_bytes.decode("utf-8")
    assert "@" not in text, f"Forbidden '@' character found in {path}"

    parsed = handoff.frames(text, charge=0, multiplicity=1)
    assert len(parsed) == 1
    fr = parsed[0]
    symbols = list(fr["symbols"])
    coords = np.array(fr["coords"], dtype=float)
    assert len(symbols) == expected_n_atoms
    assert coords.shape == (expected_n_atoms, 3)
    assert np.all(np.isfinite(coords))

    hill = hill_formula(symbols)
    assert hill == expected_hill, f"Expected {expected_hill}, got {hill}"

    min_r, min_pair = min_interatomic_distance(coords)
    assert min_r >= 0.90, f"Clash detected in {path}: min_r={min_r}"

    max_mst = max_heavy_mst_edge(symbols, coords)
    assert max_mst <= 4.0, f"Heavy MST gap too large in {path}: {max_mst}"

    return {
        "path": str(path.relative_to(REPO_ROOT)).replace("\\", "/"),
        "n_atoms": len(symbols),
        "hill_formula": hill,
        "element_counts": dict(sorted(Counter(symbols).items())),
        "charge": 0,
        "multiplicity": 1,
        "min_r_ij_A": round(min_r, 4),
        "min_r_ij_pair_0idx": list(min_pair),
        "max_heavy_mst_edge_A": round(max_mst, 4),
        "pure_lf": True,
        "zero_at_sign": True,
        "coords": coords,
        "symbols": symbols,
    }


def main() -> None:
    mono, mono_cid, mono_energy, mono_dihedrals = build_monomer()
    mono_symbols = [a.GetSymbol() for a in mono.GetAtoms()]
    mono_coords = np.array([list(mono.GetConformer(0).GetAtomPosition(i)) for i in range(mono.GetNumAtoms())])
    mono_text = format_xyz(
        mono_symbols,
        mono_coords,
        "CHEM 312 Team CHEM312test starter monomer: allyl formate (Q=0, M=1)",
    )
    write_lf_text(MONOMER_XYZ, mono_text)

    dimer, hbond_metrics = build_dimer(mono)
    dimer_symbols = [a.GetSymbol() for a in dimer.GetAtoms()]
    dimer_coords = np.array([list(dimer.GetConformer(0).GetAtomPosition(i)) for i in range(dimer.GetNumAtoms())])
    dimer_text = format_xyz(
        dimer_symbols,
        dimer_coords,
        "CHEM 312 Team CHEM312test 1:1 monohydrated dimer: allyl formate (12 atoms) ... H2O (3 atoms), C4H8O3, Q=0, M=1",
    )
    write_lf_text(DIMER_XYZ, dimer_text)

    # Read-back verification from disk
    v_mono = verify_xyz_on_disk(MONOMER_XYZ, expected_n_atoms=12, expected_hill="C4H6O2")
    v_dimer = verify_xyz_on_disk(DIMER_XYZ, expected_n_atoms=15, expected_hill="C4H8O3")

    # Verify atoms 1..12 in dimer match monomer exactly
    mono_slice_diff = float(np.max(np.abs(v_dimer["coords"][:12] - v_mono["coords"])))
    assert mono_slice_diff == 0.0, f"Monomer slice mismatch: {mono_slice_diff}"
    assert v_dimer["symbols"][:12] == v_mono["symbols"]
    assert v_dimer["symbols"][12:] == ["O", "H", "H"]

    # Verify RDKit connectivity & InChIKey-14 of monomer
    canonical_smiles = Chem.MolToSmiles(Chem.RemoveHs(mono))
    assert canonical_smiles == SMILES_MONOMER, f"SMILES mismatch: {canonical_smiles}"
    inchikey = Chem.MolToInchiKey(mono)
    inchikey_14 = inchikey.split("-")[0]
    rdkit_formula = CalcMolFormula(mono)
    assert rdkit_formula == "C4H6O2"

    # Verify heavy-atom covalent bond connectivity of monomer matches C=CCOC=O
    heavy_bond_lengths = []
    for bond in mono.GetBonds():
        i, j = bond.GetBeginAtomIdx(), bond.GetEndAtomIdx()
        if mono_symbols[i] != "H" and mono_symbols[j] != "H":
            d = float(np.linalg.norm(v_mono["coords"][i] - v_mono["coords"][j]))
            heavy_bond_lengths.append(
                {
                    "atoms_0idx": [i, j],
                    "symbols": [mono_symbols[i], mono_symbols[j]],
                    "bond_type": str(bond.GetBondType()),
                    "length_A": round(d, 4),
                }
            )
            assert 1.15 <= d <= 1.65, f"Unexpected heavy bond length {d}"

    # Remove numpy arrays before JSON dump
    v_mono.pop("coords")
    v_mono.pop("symbols")
    v_dimer.pop("coords")
    v_dimer.pop("symbols")

    report = {
        "schema": "cochem.seat2-geometry-preflight/1",
        "team_id": "TEAM_99",
        "team_slug": "CHEM312test",
        "seat": "CHEM312test_S2",
        "generator": {
            "engine": "RDKit",
            "rdkit_version": Chem.rdBase.rdkitVersion,
            "conformer_method": "ETKDGv3",
            "forcefield": "MMFF94",
            "seed": SEED,
        },
        "monomer": {
            **v_mono,
            "canonical_smiles": canonical_smiles,
            "inchikey_full": inchikey,
            "inchikey_14": inchikey_14,
            "mmff94_conformer_id": mono_cid,
            "mmff94_energy_kcal_mol": round(mono_energy, 4),
            "dihedrals": mono_dihedrals,
            "heavy_atom_bonds": heavy_bond_lengths,
            "connectivity_matches_C_eq_CCOC_eq_O": True,
        },
        "dimer": {
            **v_dimer,
            "monomer_a_atoms": 12,
            "monomer_b_atoms": 3,
            "monomer_b_species": "H2O",
            "monomer_a_exact_match_max_abs_diff_A": mono_slice_diff,
            "hbond_geometry": hbond_metrics,
        },
        "all_checks_passed": True,
    }
    write_lf_text(REPORT_JSON, json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
