"""Build chemically authentic 8-membered bifunctional CH3SO3H acid-shuttle NAS geometries
(R, TS1, Int_tet, TS2, P) for CHEM312test TEAM_99 (allyl alcohol + formic acid + CH3SO3H).

Fixes the proton-relay atom-mapping bug from Run 50927586533 where H17 had to teleport 3.4 A
across the ring. Here the bifunctional MsOH relay operates with < 0.9 A proton shifts:
  R -> TS1 -> Int_tet:
    - O3 attacks C4 (2.95 -> 1.92 -> 1.38 A)
    - H17 transfers O3 -> O9 (S=O9 accepts proton from attacking allyl alcohol)
    - H23 transfers O11 -> O5 (S-O11-H23 protonates carbonyl O5)
  Int_tet -> TS2 -> P:
    - C4-O6 cleaves (1.43 -> 1.95 -> 3.05 A)
    - H23 transfers O5 -> O11 (O11 accepts proton back from O5-H23)
    - H17 transfers O9 -> O6 (S-O9-H17 protonates leaving O6-H19 to form H2O)

Canonical 24-atom order (0..23) matches TEAM_99_TargetCard.json (C5H12O6S, Q=0, M=1):
  0:C0(=CH2) 1:C1(=CH-) 2:C2(-CH2-) 3:O3(allyl) 4:C4(formyl) 5:O5(carbonyl) 6:O6(water)
  7:C7(Me) 8:S8 9:O9(sulf-1) 10:O10(sulf-spec) 11:O11(sulf-2)
  12..16:H(allyl) 17:H17(relay-1: O3->O9->O6) 18:H18(formyl) 19:H19(on O6)
  20..22:H(Me) 23:H23(relay-2: O11->O5->O11)
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import sys
import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem

REPO = Path(r"D:\__CoChem\e2e_chem312test\ansacs_CoChem-BASE")
RXN_DIR = REPO / "examples" / "student_inputs" / "CHEM312test_allyl_formate_nas_rxn"
SEAT3_RXN_DIR = REPO / "CHEM312test" / "seat3_spec_nas" / "CHEM312test_allyl_formate_nas_rxn"
CONV_DIR = REPO / "CHEM312test" / "seat3_spec_nas" / "w10_nas_artifact" / "staged" / "9bc1ffaa6e254c224b03226dede6684725fc8ef1b5c5ac54bc83ae58d09bf4e7" / "geometries"

SYMBOLS = [
    "C", "C", "C", "O", "C", "O", "O", "C", "S", "O", "O", "O",
    "H", "H", "H", "H", "H", "H", "H", "H", "H", "H", "H", "H",
]


def read_xyz(path: Path) -> np.ndarray:
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    return np.array([[float(x) for x in l.split()[1:4]] for l in lines[2:26]], dtype=float)


def write_xyz(path: Path, pts: np.ndarray, comment: str) -> None:
    lines = [str(len(SYMBOLS)), comment]
    for s, (x, y, z) in zip(SYMBOLS, pts):
        lines.append(f"{s:<4s} {x:11.6f} {y:11.6f} {z:11.6f}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def build_mol_from_bonds(pts: np.ndarray, bonds: list[tuple[int, int, Chem.BondType]]) -> Chem.Mol:
    rw = Chem.RWMol()
    for s in SYMBOLS:
        rw.AddAtom(Chem.Atom(s))
    for i, j, bt in bonds:
        rw.AddBond(i, j, bt)
    mol = rw.GetMol()
    conf = Chem.Conformer(len(SYMBOLS))
    for i, xyz in enumerate(pts):
        conf.SetAtomPosition(i, [float(xyz[0]), float(xyz[1]), float(xyz[2])])
    mol.AddConformer(conf, assignId=True)
    Chem.SanitizeMol(mol)
    return mol


def mmff_relax(mol: Chem.Mol, restraints: list[tuple[int, int, float, float, float]], free_iters: int = 800) -> np.ndarray:
    m = Chem.Mol(mol)
    props = AllChem.MMFFGetMoleculeProperties(m, mmffVariant="MMFF94")
    assert props is not None
    if restraints:
        ff = AllChem.MMFFGetMoleculeForceField(m, props, nonBondedThresh=100.0, ignoreInterfragInteractions=False)
        for i, j, rmin, rmax, k in restraints:
            ff.MMFFAddDistanceConstraint(int(i), int(j), False, float(rmin), float(rmax), float(k))
        ff.Initialize()
        ff.Minimize(maxIts=1000)
    if free_iters > 0:
        ff2 = AllChem.MMFFGetMoleculeForceField(m, props, nonBondedThresh=100.0, ignoreInterfragInteractions=False)
        ff2.Initialize()
        ff2.Minimize(maxIts=free_iters)
    conf = m.GetConformer()
    return np.array([list(conf.GetAtomPosition(i)) for i in range(m.GetNumAtoms())], dtype=float)


def base_bonds_common() -> list[tuple[int, int, Chem.BondType]]:
    S = Chem.BondType.SINGLE
    D = Chem.BondType.DOUBLE
    return [
        (0, 1, D), (1, 2, S), (2, 3, S),
        (0, 12, S), (0, 13, S), (1, 14, S), (2, 15, S), (2, 16, S),
        (4, 18, S), (6, 19, S),
        (7, 8, S), (8, 10, D), (7, 20, S), (7, 21, S), (7, 22, S),
    ]


def kabsch_align(pts: np.ndarray, ref: np.ndarray, idxs: list[int]) -> np.ndarray:
    src = pts[idxs]
    dst = ref[idxs]
    sc = src.mean(axis=0)
    dc = dst.mean(axis=0)
    h = (src - sc).T @ (dst - dc)
    u, _, vt = np.linalg.svd(h)
    r = vt.T @ u.T
    if np.linalg.det(r) < 0:
        vt[-1, :] *= -1
        r = vt.T @ u.T
    return (pts - sc) @ r.T + dc


def main() -> int:
    S = Chem.BondType.SINGLE
    D = Chem.BondType.DOUBLE

    # Start from the ALREADY-CONVERGED AIMNet2 R.xyz (n_imag=0, fmax=0.00295 eV/A)
    # where O3-H17...O9 = 1.841 A and O11-H23...O5 = 1.645 A are ALREADY in the exact 8-membered ring!
    pts_r = read_xyz(CONV_DIR / "R.xyz")

    # 1) Build Int_tet DIRECTLY from R's 8-membered ring geometry by closing C4-O3, transferring H17 (O3->O9) & H23 (O11->O5)!
    #    Wait: in Int_tet, MsOH has S-O9-H17 (single), S=O11 (double), and orthoformate has C4-O3, C4-O5-H23, C4-O6-H19!
    pts_int_seed = pts_r.copy()
    # Pull O3+allyl slightly toward C4 along C4-O3 vector so C4-O3 starts near 1.5 A
    v_o3_c4 = pts_r[4] - pts_r[3]
    v_o3_c4_u = v_o3_c4 / np.linalg.norm(v_o3_c4)
    for idx in [0, 1, 2, 3, 12, 13, 14, 15, 16]:
        pts_int_seed[idx] = pts_r[idx] + 1.45 * v_o3_c4_u
    # Move H17 onto O9 (along O9 -> O3 direction, 1.0 A from O9)
    u_o9_o3 = pts_int_seed[3] - pts_int_seed[9]
    u_o9_o3 /= np.linalg.norm(u_o9_o3)
    pts_int_seed[17] = pts_int_seed[9] + 0.98 * u_o9_o3
    # Move H23 onto O5 (along O5 -> O11 direction, 0.98 A from O5)
    u_o5_o11 = pts_int_seed[11] - pts_int_seed[5]
    u_o5_o11 /= np.linalg.norm(u_o5_o11)
    pts_int_seed[23] = pts_int_seed[5] + 0.98 * u_o5_o11

    bonds_int = base_bonds_common() + [
        (4, 3, S), (4, 5, S), (4, 6, S),
        (5, 23, S),
        (8, 9, S), (9, 17, S), (8, 11, D),
    ]
    mol_int = build_mol_from_bonds(pts_int_seed, bonds_int)
    # Relax Int_tet with gentle H-bond restraints keeping the bifunctional MsOH bridge intact (O9-H17...O6 & O5-H23...O11), then free-relax!
    pts_int = mmff_relax(
        mol_int,
        restraints=[
            (6, 17, 1.75, 2.35, 25.0),   # O6...H17-O9 pre-positioned for Step 2 protonation of leaving OH!
            (11, 23, 1.70, 2.25, 25.0),  # S=O11...H23-O5 pre-positioned for Step 2 deprotonation!
        ],
        free_iters=1000,
    )
    pts_int = kabsch_align(pts_int, pts_r, [4, 5, 6, 8, 9, 10, 11])

    # 2) Build P DIRECTLY from Int_tet by cleaving C4-O6, transferring H17 (O9->O6) & H23 (O5->O11)!
    pts_p_seed = pts_int.copy()
    v_c4_o6 = pts_int[6] - pts_int[4]
    v_c4_o6_u = v_c4_o6 / np.linalg.norm(v_c4_o6)
    # Push O6 + H19 outward by 1.5 A so C4...O6 ~ 2.95 A
    for idx in [6, 19]:
        pts_p_seed[idx] = pts_int[idx] + 1.50 * v_c4_o6_u
    # Place H17 on O6 (0.97 A from O6 toward O9)
    u_o6_o9 = pts_p_seed[9] - pts_p_seed[6]
    u_o6_o9 /= np.linalg.norm(u_o6_o9)
    pts_p_seed[17] = pts_p_seed[6] + 0.97 * u_o6_o9
    # Place H23 back on O11 (0.98 A from O11 toward O5)
    u_o11_o5 = pts_p_seed[5] - pts_p_seed[11]
    u_o11_o5 /= np.linalg.norm(u_o11_o5)
    pts_p_seed[23] = pts_p_seed[11] + 0.98 * u_o11_o5

    bonds_p = base_bonds_common() + [
        (4, 3, S), (4, 5, D),
        (6, 17, S),
        (8, 9, D), (8, 11, S), (11, 23, S),
    ]
    mol_p = build_mol_from_bonds(pts_p_seed, bonds_p)
    pts_p = mmff_relax(
        mol_p,
        restraints=[
            (4, 6, 2.75, 3.30, 20.0),    # leaving H2O stays in the pocket
            (9, 17, 1.75, 2.30, 25.0),   # S=O9...H17-O6 H-bond
            (5, 23, 1.70, 2.25, 25.0),   # C=O5...H23-O11 H-bond
        ],
        free_iters=1000,
    )
    pts_p = kabsch_align(pts_p, pts_int, [0, 1, 2, 3, 4, 5, 8])

    # 3) Build explicit synchronous 8-membered acid-shuttle TS1 (between R and Int_tet) and TS2 (between Int_tet and P)!
    #    Use non-bonded template for the forming/breaking C-O bond so MMFF does not pull C4-O3 / C4-O6 back to 1.4 A,
    #    and pin allyl tail dihedral close to R/Int_tet so zero spectator tail flip!
    bonds_ts1 = base_bonds_common() + [
        (4, 5, S), (4, 6, S),
        (5, 23, S),
        (8, 9, S), (9, 17, S), (8, 11, D),
    ]
    bonds_ts2 = base_bonds_common() + [
        (4, 3, S), (4, 5, S),
        (5, 23, S),
        (8, 9, S), (9, 17, S), (8, 11, D),
    ]

    def make_ts_guess(a: np.ndarray, b: np.ndarray, bonds_tmpl: list[tuple[int, int, Chem.BondType]], core_restraints: list[tuple[int, int, float, float, float]], w: float = 0.5) -> np.ndarray:
        mid = (1.0 - w) * a + w * b
        # Build mol without formal C4-O3 (TS1) or C4-O6 (TS2) covalent bond using UFF/MMFF with exact core restraints
        rw = Chem.RWMol()
        for s in SYMBOLS:
            rw.AddAtom(Chem.Atom(s))
        for i, j, bt in bonds_tmpl:
            rw.AddBond(i, j, bt)
        m = rw.GetMol()
        conf = Chem.Conformer(len(SYMBOLS))
        for i, xyz in enumerate(mid):
            conf.SetAtomPosition(i, [float(xyz[0]), float(xyz[1]), float(xyz[2])])
        m.AddConformer(conf, assignId=True)
        Chem.SanitizeMol(m, sanitizeOps=Chem.SanitizeFlags.SANITIZE_ALL ^ Chem.SanitizeFlags.SANITIZE_PROPERTIES)
        ff = AllChem.UFFGetMoleculeForceField(m, ignoreInterfragInteractions=False)
        for i, j, rmin, rmax, k in core_restraints:
            ff.UFFAddDistanceConstraint(int(i), int(j), False, float(rmin), float(rmax), float(k))
        # Gentle spectator anchor on allyl tail (C0, C1, C2) to avoid tail flip
        for idx in (0, 1, 2):
            ff.UFFAddPositionConstraint(int(idx), 0.35, 15.0)
        ff.Initialize()
        ff.Minimize(maxIts=500)
        c2 = m.GetConformer()
        return np.array([list(c2.GetAtomPosition(i)) for i in range(m.GetNumAtoms())], dtype=float)

    # Also keep allyl tail in Int_tet & P aligned close to R so spectator shift stays small!
    pts_int = mmff_relax(
        mol_int,
        restraints=[
            (6, 17, 1.75, 2.35, 25.0),
            (11, 23, 1.70, 2.25, 25.0),
            (0, 8, float(np.linalg.norm(pts_r[0] - pts_r[8])) - 0.8, float(np.linalg.norm(pts_r[0] - pts_r[8])) + 0.8, 10.0),
        ],
        free_iters=600,
    )
    pts_int = kabsch_align(pts_int, pts_r, [0, 1, 2, 4, 5, 6, 8, 9, 11])

    # Re-align P close to Int_tet including allyl tail
    pts_p = kabsch_align(pts_p, pts_int, [0, 1, 2, 3, 4, 5, 8, 9, 11])

    # TS1: C4-O3 ~ 1.92 A, H17 midpoint O3--O9 (~1.22 A each), H23 midpoint O11--O5 (~1.22 A each)
    pts_ts1 = make_ts_guess(
        pts_r, pts_int, bonds_ts1,
        core_restraints=[
            (4, 3, 1.88, 1.96, 500.0),
            (3, 9, 2.38, 2.48, 300.0),
            (11, 5, 2.38, 2.48, 300.0),
            (4, 5, 1.28, 1.34, 250.0),
            (4, 6, 1.36, 1.42, 250.0),
        ],
        w=0.55,
    )
    pts_ts1[17] = 0.50 * (pts_ts1[3] + pts_ts1[9])
    pts_ts1[23] = 0.50 * (pts_ts1[11] + pts_ts1[5])
    pts_ts1 = kabsch_align(pts_ts1, pts_int, [0, 1, 2, 4, 5, 6, 8, 9, 11])

    # TS2: C4-O6 ~ 1.95 A, H17 midpoint O9--O6 (~1.22 A each), H23 midpoint O5--O11 (~1.22 A each)
    pts_ts2 = make_ts_guess(
        pts_int, pts_p, bonds_ts2,
        core_restraints=[
            (4, 6, 1.90, 2.00, 500.0),
            (9, 6, 2.38, 2.48, 300.0),
            (5, 11, 2.38, 2.48, 300.0),
            (4, 5, 1.26, 1.32, 250.0),
            (4, 3, 1.34, 1.40, 250.0),
        ],
        w=0.45,
    )
    pts_ts2[17] = 0.50 * (pts_ts2[9] + pts_ts2[6])
    pts_ts2[23] = 0.50 * (pts_ts2[5] + pts_ts2[11])
    pts_ts2 = kabsch_align(pts_ts2, pts_int, [0, 1, 2, 4, 5, 6, 8, 9, 11])

    states = {
        "R": (pts_r, "CHEM312test TEAM_99 Q=0 M=1 8-membered CH3SO3H-shuttle NAS R (AIMNet2 converged)"),
        "TS1": (pts_ts1, "CHEM312test TEAM_99 Q=0 M=1 8-membered CH3SO3H-shuttle NAS TS1 guess (C4-O3 forming + H17/H23 relay)"),
        "Int_tet": (pts_int, "CHEM312test TEAM_99 Q=0 M=1 8-membered CH3SO3H-shuttle NAS Int_tet (relay-consistent H17 on O9, H23 on O5)"),
        "TS2": (pts_ts2, "CHEM312test TEAM_99 Q=0 M=1 8-membered CH3SO3H-shuttle NAS TS2 guess (C4-O6 breaking + H17/H23 relay)"),
        "P": (pts_p, "CHEM312test TEAM_99 Q=0 M=1 8-membered CH3SO3H-shuttle NAS P (allyl formate + H2O + regenerated CH3SO3H)"),
    }

    for out_root in (RXN_DIR, SEAT3_RXN_DIR):
        for name, (pts, comment) in states.items():
            write_xyz(out_root / f"{name}.xyz", pts, comment)
        (out_root / "reactant.xyz").write_bytes((out_root / "R.xyz").read_bytes())
        (out_root / "product.xyz").write_bytes((out_root / "P.xyz").read_bytes())

    def dist(pts: np.ndarray, i: int, j: int) -> float:
        return round(float(np.linalg.norm(pts[i] - pts[j])), 3)

    def min_r(pts: np.ndarray) -> float:
        m = 999.0
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                d = float(np.linalg.norm(pts[i] - pts[j]))
                if d < m:
                    m = d
        return round(m, 3)

    for name, (pts, _) in states.items():
        print(
            f"{name:7s} min_r={min_r(pts):.3f} | C4-O3={dist(pts,4,3):.3f} C4-O6={dist(pts,4,6):.3f} | "
            f"O3-H17={dist(pts,3,17):.3f} O9-H17={dist(pts,9,17):.3f} O6-H17={dist(pts,6,17):.3f} | "
            f"O11-H23={dist(pts,11,23):.3f} O5-H23={dist(pts,5,23):.3f}"
        )
    # Check max single-atom displacement along R->TS1->Int_tet->TS2->P
    seq = ["R", "TS1", "Int_tet", "TS2", "P"]
    for a, b in zip(seq, seq[1:]):
        pa, pb = states[a][0], states[b][0]
        diffs = np.linalg.norm(pb - pa, axis=1)
        imax = int(np.argmax(diffs))
        print(f"Step {a}->{b}: max atom shift = {diffs[imax]:.2f} A (atom {imax} {SYMBOLS[imax]}), H17={diffs[17]:.2f} A, H23={diffs[23]:.2f} A")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
