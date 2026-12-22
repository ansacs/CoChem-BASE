# CHEM 312L M3 GVPT2 & Equilibrium Kraitchman Preparation — Allyl Formate (`TEAM_99`)

- **Team / Target:** `TEAM_99` (`CHEM312test`) — Allyl formate (`C4H6O2`, 12 atoms, `C=CCOC=O`) & formyl-$d_1$ isotopologue `DCOOCH2CH=CH2`
- **Author Seat:** Normal Student Seat 1 (`CHEM312test_S1`, Wave 3 — Pillar 3/4/5 M2/M3 Rotational & Anharmonic Prep)
- **Provenance Tag:** `THEORETICAL_EQUILIBRIUM_RE_TEST` (for Section 1 rigid-rotor $r_e$ validation); experimental TTU supersonic-jet CP-FTMW rotational constants and experimental $r_s$ remain **`PENDING_TTU_CPFTMW`** (`OWN-118`).

---

## 1. Equilibrium Rigid-Rotor Kraitchman `$r_e$` Verification (`THEORETICAL_EQUILIBRIUM_RE_TEST`)

Using the real M1 `B3LYP-D3BJ/def2-TZVP` optimized global-minimum geometry (`examples/student_inputs/CHEM312test_allyl_formate_opt_tzvp.xyz`, `conf-005`, `N_imag = 0`) and exact monoisotopic masses matching `pyscf.json` (`C = 12.0 amu`, `O = 15.994915 amu`, `H = 1.007825 amu`, `D = 2.01410178 amu`), we evaluated exact rigid-rotor principal moments ($I_\alpha$) and rotational constants ($A_e, B_e, C_e$, with `kraitchman_rs.py` CODATA 2018 constant $K = 505379.009141\text{ MHz}\cdot\text{amu}\cdot\text{\AA}^2$) for both parent `HCOOCH2CH=CH2` ($M = 86.036780\text{ amu}$) and formyl-$d_1$ `DCOOCH2CH=CH2` (atom 12 substituted, $\Delta m = +1.00627678\text{ amu}$):

| Species (`conf-005`, `B3LYP-D3BJ/def2-TZVP`) | $A_e$ (MHz) | $B_e$ (MHz) | $C_e$ (MHz) | $B_e + C_e$ (MHz) | $I_a, I_b, I_c$ ($\text{amu}\cdot\text{\AA}^2$) |
| --- | ---: | ---: | ---: | ---: | --- |
| **Parent (`pyscf.json` reference)** | `9358.081969` | `2078.116073` | `1874.113626` | `3952.229699` | `54.004554, 243.190962, 269.662970` |
| **Parent (`XYZ` recomputed, $K_{\text{CLI}}$)** | `9358.081287` | `2078.115922` | `1874.113489` | `3952.229411` | `54.004554, 243.190962, 269.662970` |
| **Formyl-$d_1$ (`DCOOCH2CH=CH2`, atom 12)** | `9123.706619` | `2021.597313` | `1832.311653` | `3853.908966` | `55.391852, 249.989949, 275.814984` |

### 1.1 Exact Principal-Axis `$|r_e|$` vs. Real `scripts/kraitchman_rs.py` CLI Output

Executed `C:\Python314\python.exe scripts/kraitchman_rs.py` (`exit 0`, `--mode nonplanar --parent-mass-amu 86.036779 --delta-mass-amu 1.006277 --label AllylFormate_formyl_d1_re_test`):
- **Output files (normalized from raw Windows CRLF to pure LF):**
  - `CHEM312test/seat1_lit_gvpt2/m2_kraitchman_re_check.json` (`2,668 B`, `CR=0`, raw CLI emitted `93` CR bytes before normalization)
  - `CHEM312test/seat1_lit_gvpt2/m2_kraitchman_re_check.md` (`1,121 B`, `CR=0`, raw CLI emitted `24` CR bytes before normalization)

| Principal Axis | Exact Equilibrium `$r_e$` ($\text{\AA}$) | Exact `$|r_e|$` ($\text{\AA}$) | `kraitchman_rs.py` `$|r_s|$` ($\text{\AA}$) | `abs(|r_s| - |r_e|)` ($\text{\AA}$) | Costain `delta_r_s` ($\text{\AA}$) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `a` | `+2.40296740` | `2.40296740` | `2.40296714` | `2.6e-07` | `0.000624` |
| `b` | `-0.60728338` | `0.60728338` | `0.60728331` | `6.5e-08` | `0.002470` |
| `c` | `-1.03184904` | `1.03184904` | `1.03184892` | `1.1e-07` | `0.001454` |
| **Distance from COM** | — | `2.68472678` | `2.68472649` | `2.9e-07` | — |

- **Mathematical Verification:** For a rigid equilibrium rotor ($\Delta_e = I_c - I_a - I_b = -27.532546\text{ u}\cdot\text{\AA}^2$ parent, $-29.566817\text{ u}\cdot\text{\AA}^2$ formyl-$d_1$), Kraitchman's 3D nonplanar equations recover the exact principal-axis equilibrium coordinates of formyl-H (`atom 12`) to `< 3e-7 A` (tiny residual solely from 6–8 digit CLI rounding of $M, \Delta m$, and $A, B, C$).
- **M4 Experimental Readiness:** Once M3 GVPT2 provides $\Delta B_{\text{vib}}$ ($B_0$) and TTU CP-FTMW provides experimental parent and `DCOOCH2CH=CH2` rotational constants (`PENDING_TTU_CPFTMW`), re-running `kraitchman_rs.py` will measure the true ground-state $r_s$ vs theoretical $r_e$ shift. Note that real ground-state $B_0$ data include zero-point vibrational effects that can differ from the theoretical $r_e$ validation here.

---

## 2. Live M3 6-Shard Barone GVPT2 Dispatch (`Run 50947522708`)

- **Workflow:** `.github/workflows/05_gvpt2_6shard_anharmonic.yml`
- **Live Run ID & Commit:** `50947522708` on `ansacs/CoChem-BASE:main` at commit `afbc825940129879823fa8eed325b15a1c5df819` (`afbc825`, Seat 1 M1 optimized geometry commit)
- **Dispatched Parameters:**
  - `xyz`: `CHEM312test_allyl_formate_opt_tzvp.xyz` (`conf-005`, `B3LYP-D3BJ/def2-TZVP` optimized minimum, verified `n_imaginary_modes = 0`)
  - `charge`: `'0'`, `multiplicity`: `'1'`
  - `method`: `B3LYP-D3BJ`, `basis`: `def2-TZVP`, `solvation`: `gas`
  - `pre_optimize`: `true`, `step_size`: `'0.04'` (within `validate_gvpt2_step_q` bounds `[0.025, 0.05]`), `course_id`: `CHEM312`
- **Runtime & Cap Architecture:**
  - Feeding the already-converged `conf-005` `B3LYP-D3BJ/def2-TZVP` minimum (`max |grad| <= 3.4e-5 Eh/bohr`, `N_imag = 0`) avoids saddle-escape re-optimization inside `plan_eq_hessian` (protecting its `90`-minute timeout).
  - `3N - 6 = 30` normal modes yield `60` displaced Hessians partitioned evenly across `K = 6` parallel shards (`10` displaced Hessians per shard `0..5`, `300`-minute cap/shard).
  - Aggregation will yield Barone GVPT2 anharmonic frequencies (including Fermi Type-I/II deperturbation inputs for M3), Mills/Barone $\Delta B_{\text{vib}}$ corrections ($A_0, B_0, C_0$), and Watson A/S-reduction quartic centrifugal distortion constants (`Delta_J`, `Delta_JK`, `Delta_K`, `delta_J`, `delta_K`) for M4 `07_spcat_8_18ghz_prediction.yml`.

---

## 3. Literature & Rotational Constant Bridge (`conf-005` vs. `crest-011` vs. True & Bohn 1977)

Comparing M1 quantum structures against the 1977 LRMW literature benchmark (**[L1]**, True & Bohn 1977, *J. Phys. Chem.* 81(17), 1671–1677, DOI `10.1021/j100532a014`) reveals a crucial conformational assignment insight:

| Structure / Source | Ester `C-O-C=O` ($\tau_1$) | Alkoxide `C-C-O-C` ($\tau_2$) | Allyl `C=C-C-O` ($\tau_3$) | $A$ (MHz) | $B$ (MHz) | $C$ (MHz) | $B + C$ (MHz) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **M1 `conf-005` (`B3LYP-D3BJ/def2-TZVP`, DFT global min)** | `-0.60 deg` (*cis/syn*) | `+81.96 deg` (*gauche*) | `+116.83 deg` (*skew*) | `9358.08` | `2078.12` | `1874.11` | `3952.23` |
| **M1 `crest-011` (`GFN2-xTB`, evicted by Stage-B dupes)** | `+0.01 deg` (*cis/syn*) | `+178.21 deg` (*anti/extended*) | `-178.76 deg` (*anti*) | `15449.55` | `1680.28` | `1530.09` | `3210.37` |
| **True & Bohn (1977) LRMW (`EG` band series)** | *cis/syn* | *extended/anti* | *gauche/skew* | *unresolved* | *unresolved* | *unresolved* | `3298(3)` |

### Scientific Implications for M3 / M4
1. **Why `conf-005` (`B_e + C_e = 3952.23 MHz`) and `crest-011` (`B + C = 3210.37 MHz`) Differ by `~742 MHz` in `B + C`:**
   - `conf-005` adopts a compact *gauche* `C-C-O-C` torsion (`81.96 deg`), folding the vinyl group closer to the ester carbonyl and raising $B_e + C_e$ to `3952.23 MHz`.
   - `crest-011` adopts an *extended* `C-C-O-C` torsion (`178.21 deg`, `B + C = 3210.37 MHz` at GFN2-xTB, within `-2.66%` of True & Bohn's room-temperature LRMW band series `3298(3) MHz`). Because GFN2-xTB only placed `crest-011` at `+0.88 kcal/mol` above `crest-001` (`-19.71342032` vs `-19.71482074 Ha`), `crest-011` was pushed outside `max_refine = 5` by the 4 duplicate Family I copies (`crest-001..004`).
2. **Testable M4 CP-FTMW Prediction:** High-resolution supersonic-jet CP-FTMW (`8–18 GHz`, $T_{\text{rot}} = 2.0\text{ K}$) at TTU will cleanly separate compact `conf-005` (`B_0 + C_0 ~ 3.9–4.0 GHz`, $\mu_a = 1.40\text{ D}, \mu_b = 1.32\text{ D}$) from any kinetically trapped extended *anti* conformer (`B + C ~ 3.2–3.3 GHz`), directly testing whether the compact `conf-005` DFT global minimum or the extended `EG`-type conformer dominates under cold jet expansion.

---

## 4. CLI Behavior Note for Seat L (`UX_FRICTION_LOG.md`)

- **Confirmed Windows CRLF emission in `scripts/kraitchman_rs.py` (`UX-42` extension):** Running `kraitchman_rs.py` on Windows with `--output-json` and `--output-md` (lines 788 and 791 use `write_text(..., encoding="utf-8")` without `newline="\n"`) emitted `93` `\r` bytes in `m2_kraitchman_re_check.json` and `24` `\r` bytes in `m2_kraitchman_re_check.md`. Both files were normalized to pure LF (`CR = 0`).
