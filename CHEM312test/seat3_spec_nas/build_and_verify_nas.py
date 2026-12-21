"""Build and verify 1-to-1 atom-mapped 24-atom NAS starting geometries for CHEM312test.

Target reaction (Q=0, M=1, C5H12O6S):
  R (reactant.xyz / R.xyz):
    allyl alcohol (C=CCO) + formic acid (O=CO) + CH3SO3H
  Int_tet (Int_tet.xyz):
    tetrahedral orthoformate intermediate (C=CC-O-CH(OH)2) + CH3SO3H
  P (product.xyz / P.xyz):
    allyl formate (C=CCOC=O) + H2O + CH3SO3H

Canonical 0-based atom index order (0..23):
  0:  C_vinyl_term (=CH2)
  1:  C_vinyl_mid  (=CH-)
  2:  C_allylic    (-CH2-)
  3:  O_allyl      (alcohol O -> ether O -> ester alkoxide O)
  4:  C_formyl     (formic C -> orthoformate C -> ester carbonyl C)
  5:  O_carbonyl   (formic =O -> orthoformate -OH -> ester =O)
  6:  O_water      (formic -OH -> orthoformate -OH -> leaving H2O O)
  7:  C_mesyl      (CH3 of CH3SO3H)
  8:  S_mesyl      (S of CH3SO3H)
  9:  O_sulf1      (S=O)
  10: O_sulf2      (S=O)
  11: O_sulfOH     (S-OH)
  12: H_vinyl_t1   (on C0)
  13: H_vinyl_t2   (on C0)
  14: H_vinyl_m    (on C1)
  15: H_allyl_1    (on C2)
  16: H_allyl_2    (on C2)
  17: H_shuttle_1  (on O3 in R -> on O5 in Int_tet -> on O6 in P)
  18: H_formyl     (on C4)
  19: H_water_2    (on O6)
  20: H_mesyl_1    (on C7)
  21: H_mesyl_2    (on C7)
  22: H_mesyl_3    (on C7)
  23: H_sulfOH     (on O11)
"""

from __future__ import annotations

from collections import Counter
import json
import math
from pathlib import Path
import sys
from typing import Sequence

import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem


REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_BASE = Path(__file__).resolve().parent
RXN_DIR = OUT_BASE / "CHEM312test_allyl_formate_nas_rxn"
CHECK_JSON = OUT_BASE / "nas_preflight_check.json"

EXPECTED_SYMBOLS = [
    "C", "C", "C", "O", "C", "O", "O", "C", "S", "O", "O", "O",
    "H", "H", "H", "H", "H", "H", "H", "H", "H", "H", "H", "H",
]
EXPECTED_COUNTS = {"C": 5, "H": 12, "O": 6, "S": 1}


def _embed_and_opt(smiles: str, seed: int = 42) -> Chem.Mol:
    mol = Chem.AddHs(Chem.MolFromSmiles(smiles))
    params = AllChem.ETKDGv3()
    params.randomSeed = seed
    cid = AllChem.EmbedMolecule(mol, params)
    if cid < 0:
        raise RuntimeError(f"ETKDGv3 failed for {smiles}")
    if AllChem.MMFFHasAllMoleculeParams(mol):
        AllChem.MMFFOptimizeMolecule(mol, maxIters=500)
    else:
        AllChem.UFFOptimizeMolecule(mol, maxIters=500)
    return mol


def _coords(mol: Chem.Mol) -> np.ndarray:
    conf = mol.GetConformer()
    return np.array([list(conf.GetAtomPosition(i)) for i in range(mol.GetNumAtoms())], dtype=float)


def _kabsch_align_frame(pts: np.ndarray, anchor_idx: Sequence[int], target_pts: np.ndarray) -> np.ndarray:
    """Rigid-body translate/rotate pts so pts[anchor_idx] aligns to target_pts."""
    src = pts[list(anchor_idx)]
    dst = target_pts
    src_c = src.mean(axis=0)
    dst_c = dst.mean(axis=0)
    h = np.matmul((src - src_c).T, dst - dst_c)
    u, _, vt = np.linalg.svd(h)
    r = np.matmul(vt.T, u.T)
    if np.linalg.det(r) < 0:
        vt[-1, :] *= -1
        r = np.matmul(vt.T, u.T)
    return np.matmul(pts - src_c, r.T) + dst_c


def _order_allyl_alcohol(mol: Chem.Mol) -> list[int]:
    # C=CCO -> match SMARTS [CH2]=[CH]-[CH2]-[OH]
    pat = Chem.MolFromSmarts("[CH2]=[CH]-[CH2]-[OX2H]")
    match = mol.GetSubstructMatch(pat)
    assert len(match) == 4, f"Allyl alcohol match failed: {match}"
    c0, c1, c2, o3 = match
    hs = lambda idx: [n.GetIdx() for n in mol.GetAtomWithIdx(idx).GetNeighbors() if n.GetSymbol() == "H"]
    h0 = hs(c0)
    h1 = hs(c1)
    h2 = hs(c2)
    h3 = hs(o3)
    assert len(h0) == 2 and len(h1) == 1 and len(h2) == 2 and len(h3) == 1
    # [c0, c1, c2, o3, h0_0, h0_1, h1_0, h2_0, h2_1, h3_0]
    return [c0, c1, c2, o3, h0[0], h0[1], h1[0], h2[0], h2[1], h3[0]]


def _order_formic_acid(mol: Chem.Mol) -> list[int]:
    pat = Chem.MolFromSmarts("[CX3H1](=[OX1])-[OX2H1]")
    match = mol.GetSubstructMatch(pat)
    assert len(match) == 3, f"Formic acid match failed: {match}"
    c4, o5, o6 = match
    hs = lambda idx: [n.GetIdx() for n in mol.GetAtomWithIdx(idx).GetNeighbors() if n.GetSymbol() == "H"]
    h4 = hs(c4)
    h6 = hs(o6)
    assert len(h4) == 1 and len(h6) == 1
    # [c4, o5, o6, h4_0, h6_0]
    return [c4, o5, o6, h4[0], h6[0]]


def _order_mesyl_acid(mol: Chem.Mol) -> list[int]:
    pat = Chem.MolFromSmarts("[CH3]-[SX4](=[OX1])(=[OX1])-[OX2H1]")
    match = mol.GetSubstructMatch(pat)
    assert len(match) == 5, f"CH3SO3H match failed: {match}"
    c7, s8, o9, o10, o11 = match
    hs = lambda idx: [n.GetIdx() for n in mol.GetAtomWithIdx(idx).GetNeighbors() if n.GetSymbol() == "H"]
    h7 = hs(c7)
    h11 = hs(o11)
    assert len(h7) == 3 and len(h11) == 1
    # [c7, s8, o9, o10, o11, h7_0, h7_1, h7_2, h11_0]
    return [c7, s8, o9, o10, o11, h7[0], h7[1], h7[2], h11[0]]


def _order_int_tet(mol: Chem.Mol) -> list[int]:
    # C=CC-O-CH(OH)2
    pat = Chem.MolFromSmarts("[CH2]=[CH]-[CH2]-[OX2]-[CX4H1]([OX2H1])([OX2H1])")
    match = mol.GetSubstructMatch(pat)
    assert len(match) == 7, f"Int_tet match failed: {match}"
    c0, c1, c2, o3, c4, o5, o6 = match
    hs = lambda idx: [n.GetIdx() for n in mol.GetAtomWithIdx(idx).GetNeighbors() if n.GetSymbol() == "H"]
    h0 = hs(c0)
    h1 = hs(c1)
    h2 = hs(c2)
    h5 = hs(o5)  # H17 (shuttle)
    h4 = hs(c4)  # H18
    h6 = hs(o6)  # H19
    assert len(h0) == 2 and len(h1) == 1 and len(h2) == 2 and len(h5) == 1 and len(h4) == 1 and len(h6) == 1
    return [c0, c1, c2, o3, c4, o5, o6, h0[0], h0[1], h1[0], h2[0], h2[1], h5[0], h4[0], h6[0]]


def _order_allyl_formate(mol: Chem.Mol) -> list[int]:
    pat = Chem.MolFromSmarts("[CH2]=[CH]-[CH2]-[OX2]-[CX3H1](=[OX1])")
    match = mol.GetSubstructMatch(pat)
    assert len(match) == 6, f"Allyl formate match failed: {match}"
    c0, c1, c2, o3, c4, o5 = match
    hs = lambda idx: [n.GetIdx() for n in mol.GetAtomWithIdx(idx).GetNeighbors() if n.GetSymbol() == "H"]
    h0 = hs(c0)
    h1 = hs(c1)
    h2 = hs(c2)
    h4 = hs(c4)
    assert len(h0) == 2 and len(h1) == 1 and len(h2) == 2 and len(h4) == 1
    return [c0, c1, c2, o3, c4, o5, h0[0], h0[1], h1[0], h2[0], h2[1], h4[0]]


def _order_water(mol: Chem.Mol) -> list[int]:
    o = [a.GetIdx() for a in mol.GetAtoms() if a.GetSymbol() == "O"][0]
    hs = [n.GetIdx() for n in mol.GetAtomWithIdx(o).GetNeighbors() if n.GetSymbol() == "H"]
    assert len(hs) == 2
    return [o, hs[0], hs[1]]


def _reordered_mol(mol: Chem.Mol, order: Sequence[int]) -> Chem.Mol:
    return Chem.RenumberAtoms(mol, list(order))


def _combine_mols_in_order(
    parts: Sequence[tuple[Chem.Mol, np.ndarray]],
    global_map: Sequence[tuple[int, int]],
) -> Chem.Mol:
    """Combine disconnected fragment Mols into one Mol using global_map[(part_idx, local_atom_idx)]."""
    # First build combined mol with sequential offsets
    rw = Chem.RWMol()
    offsets: list[int] = []
    all_pts: list[np.ndarray] = []
    for mol, pts in parts:
        offset = rw.GetNumAtoms()
        offsets.append(offset)
        for atom in mol.GetAtoms():
            na = Chem.Atom(atom.GetSymbol())
            na.SetFormalCharge(atom.GetFormalCharge())
            na.SetNumExplicitHs(atom.GetNumExplicitHs())
            rw.AddAtom(na)
        for bond in mol.GetBonds():
            rw.AddBond(offset + bond.GetBeginAtomIdx(), offset + bond.GetEndAtomIdx(), bond.GetBondType())
        all_pts.append(pts)

    cat_pts = np.vstack(all_pts)
    conf = Chem.Conformer(rw.GetNumAtoms())
    for i, xyz in enumerate(cat_pts):
        conf.SetAtomPosition(i, xyz.tolist())
    combined = rw.GetMol()
    combined.AddConformer(conf, assignId=True)
    Chem.SanitizeMol(combined)

    # Renumber to global order
    perm = [offsets[p_idx] + local_idx for p_idx, local_idx in global_map]
    assert len(perm) == 24 and sorted(perm) == list(range(24))
    return Chem.RenumberAtoms(combined, perm)


def _relax_complex(
    mol: Chem.Mol,
    distance_restraints: Sequence[tuple[int, int, float, float, float]] = (),
) -> tuple[Chem.Mol, str]:
    """Run staged RDKit MMFF94 optimization with inter-fragment nonbonded terms enabled."""
    m = Chem.Mol(mol)
    props = AllChem.MMFFGetMoleculeProperties(m, mmffVariant="MMFF94")
    if props is None:
        raise RuntimeError("MMFF94 properties unavailable for complex")

    # Stage 1: Gentle harmonic distance restraints + full inter-fragment vdW/electrostatics
    if distance_restraints:
        ff_guided = AllChem.MMFFGetMoleculeForceField(
            m, props, nonBondedThresh=100.0, ignoreInterfragInteractions=False
        )
        for i, j, r_min, r_max, k_force in distance_restraints:
            ff_guided.MMFFAddDistanceConstraint(int(i), int(j), False, float(r_min), float(r_max), float(k_force))
        ff_guided.Initialize()
        ff_guided.Minimize(maxIts=500)

    # Stage 2: Unconstrained MMFF94 relaxation (intra + inter-fragment)
    ff_free = AllChem.MMFFGetMoleculeForceField(
        m, props, nonBondedThresh=100.0, ignoreInterfragInteractions=False
    )
    ff_free.Initialize()
    ff_free.Minimize(maxIts=1000)
    return m, "MMFF94(interfrag=True)"


def _set_positions(mol: Chem.Mol, pts: np.ndarray) -> Chem.Mol:
    m = Chem.Mol(mol)
    conf = m.GetConformer()
    for i, xyz in enumerate(pts):
        conf.SetAtomPosition(i, [float(xyz[0]), float(xyz[1]), float(xyz[2])])
    return m


def _place_fragment(pts: np.ndarray, anchor_idx: int, align_vec: np.ndarray, target_anchor: np.ndarray, target_dir: np.ndarray) -> np.ndarray:
    """Translate anchor_idx to target_anchor and rotate align_vec onto target_dir."""
    p = pts - pts[anchor_idx]
    v1 = align_vec / np.linalg.norm(align_vec)
    v2 = target_dir / np.linalg.norm(target_dir)
    cross = np.cross(v1, v2)
    dot = float(np.clip(np.dot(v1, v2), -1.0, 1.0))
    if np.linalg.norm(cross) < 1e-8:
        if dot < 0:
            # 180 deg flip around orthogonal axis
            ortho = np.array([1.0, 0.0, 0.0]) if abs(v1[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
            axis = np.cross(v1, ortho)
            axis /= np.linalg.norm(axis)
            k = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
            rot = np.eye(3) + 2.0 * np.matmul(k, k)
        else:
            rot = np.eye(3)
    else:
        axis = cross / np.linalg.norm(cross)
        angle = math.acos(dot)
        k = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
        rot = np.eye(3) + math.sin(angle) * k + (1.0 - math.cos(angle)) * np.matmul(k, k)
    return np.matmul(p, rot.T) + target_anchor


def _build_all() -> tuple[Chem.Mol, Chem.Mol, Chem.Mol, str]:
    # Build canonical fragments
    m_alc = _embed_and_opt("C=CCO", seed=101)
    allyl_alc = _reordered_mol(m_alc, _order_allyl_alcohol(m_alc))
    m_fa = _embed_and_opt("O=CO", seed=102)
    formic = _reordered_mol(m_fa, _order_formic_acid(m_fa))
    m_ms = _embed_and_opt("CS(=O)(=O)O", seed=103)
    mesyl = _reordered_mol(m_ms, _order_mesyl_acid(m_ms))
    m_it = _embed_and_opt("C=CCOC(O)O", seed=104)
    int_tet_frag = _reordered_mol(m_it, _order_int_tet(m_it))
    m_af = _embed_and_opt("C=CCOC=O", seed=105)
    allyl_form = _reordered_mol(m_af, _order_allyl_formate(m_af))
    m_w = _embed_and_opt("O", seed=106)
    water = _reordered_mol(m_w, _order_water(m_w))

    # 1) Build Int_tet first as geometric anchor:
    #    int_tet_frag local indices: 0:C0, 1:C1, 2:C2, 3:O3, 4:C4, 5:O5, 6:O6, 7:H12, 8:H13, 9:H14, 10:H15, 11:H16, 12:H17, 13:H18, 14:H19
    #    mesyl local indices:        0:C7, 1:S8, 2:O9, 3:O10, 4:O11, 5:H20, 6:H21, 7:H22, 8:H23
    pts_int = _coords(int_tet_frag)
    # Center around C4 (index 4)
    pts_int = pts_int - pts_int[4]

    pts_m_int = _coords(mesyl)
    # Place mesyl H23 (local 8) near O6 (global 6) at ~1.85 A along vector from C4->O6 extended,
    # and O9 (local 2) near O5-H17
    v_c4_o6 = pts_int[6] - pts_int[4]
    v_c4_o6 /= np.linalg.norm(v_c4_o6)
    target_h23 = pts_int[6] + 1.85 * v_c4_o6 + np.array([0.0, 0.8, 0.8])
    # Vector from O11 (local 4) to H23 (local 8)
    v_oh = pts_m_int[8] - pts_m_int[4]
    pts_m_int = _place_fragment(pts_m_int, 8, v_oh, target_h23, pts_int[6] - target_h23)
    # Shift slightly away from C4/O5/O6 centroid to ensure zero initial overlap
    c_heavy = pts_int[:7].mean(axis=0)
    if np.linalg.norm(pts_m_int[1] - c_heavy) < 3.5:
        away = pts_m_int[1] - c_heavy
        away /= np.linalg.norm(away)
        pts_m_int = pts_m_int + 1.5 * away

    int_global_map = [
        (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6),
        (1, 0), (1, 1), (1, 2), (1, 3), (1, 4),
        (0, 7), (0, 8), (0, 9), (0, 10), (0, 11), (0, 12), (0, 13), (0, 14),
        (1, 5), (1, 6), (1, 7), (1, 8),
    ]
    mol_int_raw = _combine_mols_in_order([(int_tet_frag, pts_int), (mesyl, pts_m_int)], int_global_map)
    mol_int, ff_name = _relax_complex(
        mol_int_raw,
        distance_restraints=[
            (6, 23, 1.70, 2.15, 30.0),   # O_water...H_sulfOH H-bond
            (9, 17, 1.80, 2.40, 20.0),   # S=O...H_shuttle_1 H-bond
        ],
    )
    pts_int_opt = _coords(mol_int)

    # 2) Build R (reactant complex): align allyl C0,C1,C2,O3 and formic C4,O5,O6 to Int_tet, then pull O3 and C4 apart along O3-C4 axis!
    #    allyl_alc local: 0:C0, 1:C1, 2:C2, 3:O3, 4:H12, 5:H13, 6:H14, 7:H15, 8:H16, 9:H17
    #    formic local:    0:C4, 1:O5, 2:O6, 3:H18, 4:H19
    pts_alc = _kabsch_align_frame(_coords(allyl_alc), [0, 1, 2, 3], pts_int_opt[[0, 1, 2, 3]])
    pts_fa = _kabsch_align_frame(_coords(formic), [0, 1, 2], pts_int_opt[[4, 5, 6]])
    # Pull allyl alcohol away from C4 along the O3 - C4 direction so d(O3, C4) ~ 3.0 A
    attack_vec = pts_alc[3] - pts_fa[0]
    attack_vec /= np.linalg.norm(attack_vec)
    pts_alc = pts_alc + 1.65 * attack_vec

    # Align mesyl to Int_tet mesyl, nudged away from formic/allyl center so zero initial clashes
    pts_m_r = _kabsch_align_frame(_coords(mesyl), [0, 1, 2, 3, 4], pts_int_opt[[7, 8, 9, 10, 11]])
    center_r = np.vstack([pts_alc, pts_fa]).mean(axis=0)
    away_r = pts_m_r[1] - center_r
    away_r /= np.linalg.norm(away_r)
    pts_m_r = pts_m_r + 2.0 * away_r

    r_global_map = [
        (0, 0), (0, 1), (0, 2), (0, 3),
        (1, 0), (1, 1), (1, 2),
        (2, 0), (2, 1), (2, 2), (2, 3), (2, 4),
        (0, 4), (0, 5), (0, 6), (0, 7), (0, 8), (0, 9),
        (1, 3), (1, 4),
        (2, 5), (2, 6), (2, 7), (2, 8),
    ]
    mol_r_raw = _combine_mols_in_order([(allyl_alc, pts_alc), (formic, pts_fa), (mesyl, pts_m_r)], r_global_map)
    mol_r, _ = _relax_complex(
        mol_r_raw,
        distance_restraints=[
            (3, 4, 2.70, 3.25, 25.0),    # O_allyl...C_formyl pre-reactive attack distance
            (5, 23, 1.70, 2.15, 30.0),   # O_carbonyl...H_sulfOH H-bond
            (9, 17, 1.80, 2.60, 15.0),   # S=O...H_allyl_OH shuttle orientation
        ],
    )

    # 3) Build P (product complex): align allyl formate (0..5) to Int_tet (0..5), place H2O (O6, H17, H19) ~3.0 A from C4, mesyl H-bonded!
    #    allyl_form local: 0:C0, 1:C1, 2:C2, 3:O3, 4:C4, 5:O5, 6:H12, 7:H13, 8:H14, 9:H15, 10:H16, 11:H18
    #    water local:      0:O6, 1:H17, 2:H19
    pts_af = _kabsch_align_frame(_coords(allyl_form), [0, 1, 2, 3, 4, 5], pts_int_opt[[0, 1, 2, 3, 4, 5]])
    leave_vec = pts_int_opt[6] - pts_int_opt[4]
    leave_vec /= np.linalg.norm(leave_vec)
    pts_w = _coords(water)
    pts_w = pts_w - pts_w[0] + (pts_af[4] + 3.05 * leave_vec)

    pts_m_p = _kabsch_align_frame(_coords(mesyl), [0, 1, 2, 3, 4], pts_int_opt[[7, 8, 9, 10, 11]])
    center_p = np.vstack([pts_af, pts_w]).mean(axis=0)
    away_p = pts_m_p[1] - center_p
    away_p /= np.linalg.norm(away_p)
    pts_m_p = pts_m_p + 2.0 * away_p

    p_global_map = [
        (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5),
        (1, 0),
        (2, 0), (2, 1), (2, 2), (2, 3), (2, 4),
        (0, 6), (0, 7), (0, 8), (0, 9), (0, 10), (1, 1),
        (0, 11), (1, 2),
        (2, 5), (2, 6), (2, 7), (2, 8),
    ]
    mol_p_raw = _combine_mols_in_order([(allyl_form, pts_af), (water, pts_w), (mesyl, pts_m_p)], p_global_map)
    mol_p, _ = _relax_complex(
        mol_p_raw,
        distance_restraints=[
            (4, 6, 2.80, 3.35, 25.0),    # C_formyl...O_water post-reactive leaving distance
            (5, 17, 1.80, 2.30, 25.0),   # O_carbonyl...H_water H-bond
            (6, 23, 1.70, 2.20, 30.0),   # O_water...H_sulfOH H-bond
        ],
    )

    return mol_r, mol_int, mol_p, ff_name


def _write_xyz(path: Path, mol: Chem.Mol, comment: str) -> None:
    conf = mol.GetConformer()
    lines = [str(mol.GetNumAtoms()), comment]
    for i, atom in enumerate(mol.GetAtoms()):
        pos = conf.GetAtomPosition(i)
        lines.append(f"{atom.GetSymbol():<4s} {pos.x:11.6f} {pos.y:11.6f} {pos.z:11.6f}")
    text = "\n".join(lines) + "\n"
    path.write_bytes(text.encode("utf-8"))


def _parse_xyz(path: Path) -> tuple[list[str], np.ndarray]:
    raw = path.read_bytes()
    if b"\r\n" in raw:
        raise ValueError(f"CRLF detected in {path}")
    lines = raw.decode("utf-8").strip().splitlines()
    n = int(lines[0].strip())
    if len(lines) != n + 2:
        raise ValueError(f"Expected {n + 2} lines in {path}, got {len(lines)}")
    syms: list[str] = []
    coords = np.zeros((n, 3), dtype=float)
    for idx, line in enumerate(lines[2:]):
        parts = line.split()
        if len(parts) != 4:
            raise ValueError(f"Malformed XYZ line {idx + 3} in {path}: {line!r}")
        syms.append(parts[0])
        coords[idx] = [float(parts[1]), float(parts[2]), float(parts[3])]
    return syms, coords


def _heavy_mst_max_edge(syms: Sequence[str], coords: np.ndarray) -> float:
    heavy_idx = [i for i, s in enumerate(syms) if s != "H"]
    n = len(heavy_idx)
    in_tree = [False] * n
    in_tree[0] = True
    max_edge = 0.0
    for _ in range(n - 1):
        best_d = float("inf")
        best_u = -1
        for u in range(n):
            if not in_tree[u]:
                continue
            for v in range(n):
                if in_tree[v]:
                    continue
                d = float(np.linalg.norm(coords[heavy_idx[u]] - coords[heavy_idx[v]]))
                if d < best_d:
                    best_d = d
                    best_u = v
        in_tree[best_u] = True
        if best_d > max_edge:
            max_edge = best_d
    return max_edge


def _verify_file(path: Path) -> dict[str, object]:
    syms, coords = _parse_xyz(path)
    n = len(syms)
    all_finite = bool(np.all(np.isfinite(coords)))
    counts = dict(sorted(Counter(syms).items()))
    min_r = float("inf")
    min_pair = (-1, -1)
    for i in range(n):
        for j in range(i + 1, n):
            d = float(np.linalg.norm(coords[i] - coords[j]))
            if d < min_r:
                min_r = d
                min_pair = (i, j)
    max_mst = _heavy_mst_max_edge(syms, coords)
    d_c4_o3 = float(np.linalg.norm(coords[4] - coords[3]))
    d_c4_o6 = float(np.linalg.norm(coords[4] - coords[6]))
    d_o3_h17 = float(np.linalg.norm(coords[3] - coords[17]))
    d_o5_h17 = float(np.linalg.norm(coords[5] - coords[17]))
    d_o6_h17 = float(np.linalg.norm(coords[6] - coords[17]))
    d_o6_h19 = float(np.linalg.norm(coords[6] - coords[19]))
    d_o11_h23 = float(np.linalg.norm(coords[11] - coords[23]))

    return {
        "file": str(path.relative_to(REPO_ROOT)).replace("\\", "/"),
        "n_atoms": n,
        "element_sequence": syms,
        "element_counts": counts,
        "hill_formula": "C5H12O6S" if counts == EXPECTED_COUNTS else "MISMATCH",
        "all_finite": all_finite,
        "min_r_ij_angstrom": round(min_r, 6),
        "min_r_pair": list(min_pair),
        "max_heavy_mst_edge_angstrom": round(max_mst, 6),
        "key_distances_angstrom": {
            "C_formyl_O_allyl_4_3": round(d_c4_o3, 6),
            "C_formyl_O_water_4_6": round(d_c4_o6, 6),
            "O_allyl_H17_3_17": round(d_o3_h17, 6),
            "O_carbonyl_H17_5_17": round(d_o5_h17, 6),
            "O_water_H17_6_17": round(d_o6_h17, 6),
            "O_water_H19_6_19": round(d_o6_h19, 6),
            "O_sulfOH_H23_11_23": round(d_o11_h23, 6),
        },
    }


def main() -> int:
    RXN_DIR.mkdir(parents=True, exist_ok=True)
    mol_r, mol_int, mol_p, ff_name = _build_all()

    r_xyz = RXN_DIR / "R.xyz"
    reactant_xyz = RXN_DIR / "reactant.xyz"
    int_xyz = RXN_DIR / "Int_tet.xyz"
    p_xyz = RXN_DIR / "P.xyz"
    product_xyz = RXN_DIR / "product.xyz"

    _write_xyz(r_xyz, mol_r, f"CHEM312test TEAM_99 Q=0 M=1 acid-shuttle NAS reactant complex (C5H12O6S; 1-to-1 atom-mapped, {ff_name}-relaxed)")
    reactant_xyz.write_bytes(r_xyz.read_bytes())
    _write_xyz(int_xyz, mol_int, f"CHEM312test TEAM_99 Q=0 M=1 acid-shuttle NAS Int_tet complex (C5H12O6S; 1-to-1 atom-mapped, {ff_name}-relaxed)")
    _write_xyz(p_xyz, mol_p, f"CHEM312test TEAM_99 Q=0 M=1 acid-shuttle NAS product complex (C5H12O6S; 1-to-1 atom-mapped, {ff_name}-relaxed)")
    product_xyz.write_bytes(p_xyz.read_bytes())

    sys.path.insert(0, str(REPO_ROOT / "student"))
    import handoff

    checks = {}
    for name, path in [("R", r_xyz), ("reactant", reactant_xyz), ("Int_tet", int_xyz), ("P", p_xyz), ("product", product_xyz)]:
        res = _verify_file(path)
        frames = handoff.frames(path.read_text(encoding="utf-8"), charge=0, multiplicity=1)
        res["handoff_frames_parsed"] = len(frames) == 1 and frames[0]["n_atoms"] == 24
        checks[name] = res

    identical_seq = all(checks[k]["element_sequence"] == EXPECTED_SYMBOLS for k in checks)
    identical_copies = (r_xyz.read_bytes() == reactant_xyz.read_bytes()) and (p_xyz.read_bytes() == product_xyz.read_bytes())
    all_finite = all(checks[k]["all_finite"] for k in checks)
    no_clashes = all(checks[k]["min_r_ij_angstrom"] >= 0.90 for k in checks)
    no_exploded_fragments = all(checks[k]["max_heavy_mst_edge_angstrom"] <= 5.0 for k in checks)

    d_r_form = checks["R"]["key_distances_angstrom"]["C_formyl_O_allyl_4_3"]
    d_int_form = checks["Int_tet"]["key_distances_angstrom"]["C_formyl_O_allyl_4_3"]
    d_p_form = checks["P"]["key_distances_angstrom"]["C_formyl_O_allyl_4_3"]

    d_r_cleave = checks["R"]["key_distances_angstrom"]["C_formyl_O_water_4_6"]
    d_int_cleave = checks["Int_tet"]["key_distances_angstrom"]["C_formyl_O_water_4_6"]
    d_p_cleave = checks["P"]["key_distances_angstrom"]["C_formyl_O_water_4_6"]

    bond_formation_ok = (d_r_form > 2.4) and (1.25 <= d_int_form <= 1.60) and (1.25 <= d_p_form <= 1.55)
    bond_cleavage_ok = (1.20 <= d_r_cleave <= 1.55) and (1.25 <= d_int_cleave <= 1.60) and (d_p_cleave > 2.4)

    passed = all([
        identical_seq,
        identical_copies,
        all_finite,
        no_clashes,
        no_exploded_fragments,
        bond_formation_ok,
        bond_cleavage_ok,
        all(checks[k]["handoff_frames_parsed"] for k in checks),
    ])

    summary = {
        "schema": "cochem.nas-preflight-check/1",
        "team_id": "TEAM_99",
        "course_id": "CHEM312",
        "target_ester": "allyl formate (C=CCOC=O, C4H6O2)",
        "nas_system": "allyl alcohol + formic acid + CH3SO3H (C5H12O6S, Q=0, M=1, 24 atoms)",
        "force_field": ff_name,
        "atom_index_map_0_based": {
            "0": "C_vinyl_term", "1": "C_vinyl_mid", "2": "C_allylic", "3": "O_allyl",
            "4": "C_formyl", "5": "O_carbonyl", "6": "O_water",
            "7": "C_mesyl", "8": "S_mesyl", "9": "O_sulf1", "10": "O_sulf2", "11": "O_sulfOH",
            "12": "H_vinyl_t1", "13": "H_vinyl_t2", "14": "H_vinyl_m", "15": "H_allyl_1",
            "16": "H_allyl_2", "17": "H_shuttle_1", "18": "H_formyl", "19": "H_water_2",
            "20": "H_mesyl_1", "21": "H_mesyl_2", "22": "H_mesyl_3", "23": "H_sulfOH",
        },
        "checks": {
            "identical_24atom_element_sequence_C5H12O6S": identical_seq,
            "identical_reactant_and_product_copies": identical_copies,
            "all_coords_finite": all_finite,
            "min_r_ij_ge_0_90_angstrom": no_clashes,
            "max_heavy_mst_le_5_0_angstrom": no_exploded_fragments,
            "clean_C_formyl_O_allyl_formation_R_to_Int_tet": bond_formation_ok,
            "clean_C_formyl_O_water_cleavage_Int_tet_to_P": bond_cleavage_ok,
        },
        "passed": passed,
        "files": checks,
    }
    CHECK_JSON.write_bytes((json.dumps(summary, indent=2) + "\n").encode("utf-8"))
    print(json.dumps({"passed": passed, "checks": summary["checks"]}, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
