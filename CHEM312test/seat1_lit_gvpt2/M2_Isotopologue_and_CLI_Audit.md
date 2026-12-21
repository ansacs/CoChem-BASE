# CHEM 312L M2 Isotopologue Plan & CLI Audit — Allyl Formate (`TEAM_99`)

- **Team / Target:** `TEAM_99` (`CHEM312test`) — Allyl formate (`C4H6O2`, 12 atoms, `C=CCOC=O`) & Week 6 formyl-$d_1$ isotopologue `DCOOCH2CH=CH2` (`[2H]C(=O)OCC=C`)
- **Author Seat:** Normal Student Seat 1 (`CHEM312test_S1`, Wave 2 — Pillar 1/3/5 Isotopologue & CLI Audit)
- **Status Lock (`OWN-118`):** M1/M3 rotational constants (`A_0, B_0, C_0` and `A_e, B_e, C_e`) and wet-lab ATR/GC-MS/FTMW measurements remain `PENDING` until live Actions runs (`50926833908`, `50927341154`, `50927586533`, and upcoming `05_gvpt2_6shard_anharmonic.yml`) and Week 6 bench experiments complete.

---

## 1. Week 6 Formyl-$d_1$ Isotopologue (`DCOOCH2CH=CH2`) Plan

### 1.1 Mass Shift & Spectroscopic Signatures
- **Exact Monoisotopic Masses (RDKit / AME2020 parity):**
  - Parent `HCOOCH2CH=CH2`: `86.036779 u` (`C4H6O2`, InChIKey `ZHHZHHSFKCANOC-UHFFFAOYSA-N`)
  - Formyl-$d_1$ `DCOOCH2CH=CH2`: `87.043056 u` (`C4H6O2` RDKit Hill / `C4H5DO2` explicit D, InChIKey `ZHHZHHSFKCANOC-QYKNYGDISA-N`)
  - **Isotopic Mass Shift:** $\Delta m = +1.006277\text{ Da}$ (`+1 Da` nominal `m/z` shift in GC-MS; `PurityCard2_Isotopologue_Assay.json` checks $|\Delta(m/z) - 1| \le 0.25$).
  - **Kraitchman Reduced Substitution Mass:** $\mu = \frac{M \cdot \Delta m}{M + \Delta m} = \frac{86.036779 \times 1.006277}{86.036779 + 1.006277} = 0.994644\text{ amu}$.
- **Infrared `C-D` Stretching Window (`~2100–2260 cm^-1`):**
  - In a local diatomic harmonic approximation ($\mu_{\text{C-H}} = 0.929740\text{ u}$, $\mu_{\text{C-D}} = 1.724636\text{ u}$), the isotopic frequency scaling factor is $\sqrt{\mu_{\text{C-H}} / \mu_{\text{C-D}}} = 0.7342$.
  - Scaling typical formate formyl `C-H` fundamentals (`~2850–2960 cm^-1`, often Fermi-split near `2850`/`2750 cm^-1`) shifts the formyl `C-D` stretch into the spectroscopically silent mid-IR window (`~2093–2260 cm^-1`, target diagnostic window **`~2100–2260 cm^-1`**), cleanly separated from `C-H` (`2800–3100 cm^-1`) and `C=O` (`1720–1750 cm^-1`) bands in `0.5 cm^-1` diamond ATR-FTIR (`kk_atr_correct.py`).
  - **Wet-Lab ATR / GC-MS / FTMW Values:** `PENDING_WET_LAB_BENCH`.

### 1.2 Kraitchman Single-Substitution $|r_s|$ Equations & Costain Uncertainty
Inspected `scripts/kraitchman_rs.py` (`798` lines) and verified CLI behavior via `C:\Python314\python.exe scripts/kraitchman_rs.py --help` (exit `0`).

- **Rotational Constant Conversion (CODATA 2018):**
  $$K = \frac{h}{8\pi^2 u \cdot 10^{-14}} = 505379.009141\text{ MHz}\cdot\text{amu}\cdot\text{\AA}^2, \qquad I_\alpha = \frac{K}{B_\alpha}\quad (\alpha \in \{a, b, c\})$$
- **3D Asymmetric-Top Mode (`--mode nonplanar`, mandatory for skew-cis allyl formate):**
  Because the global-minimum skew-cis conformer of allyl formate is non-planar (`O-C-C=C` dihedral $\approx -122.7^\circ$), planar mode (`c = 0` fixed) is invalid. Using second moments $P_a = \frac{1}{2}(-I_a + I_b + I_c)$ (and cyclic permutations) and isotopic shifts $\Delta P_\alpha = P_\alpha' - P_\alpha$:
  $$a_s^2 = \frac{\Delta P_a}{\mu}\left(1 + \frac{\Delta P_b}{I_a - I_b}\right)\left(1 + \frac{\Delta P_c}{I_a - I_c}\right)$$
  (with cyclic permutations for $b_s^2$ and $c_s^2$).
- **Costain Empirical Uncertainty Formula (`COSTAIN_CONSTANT_A2 = 0.0015`):**
  $$\delta r_s = \frac{0.0015}{|r_s|}\text{ \AA}\qquad (\text{for real } |r_s| > 10^{-12}\text{ \AA})$$
- **Honest Imaginary-Axis Handling:** If zero-point vibrational differences ($\Delta B_{\text{vib}}$) push any axis to $r_s^2 < 0$, `kraitchman_rs.py` flags `imaginary: true`, sets `abs_rs_angstrom: null` and `costain_uncertainty_angstrom: null`, and reports `distance_from_com_angstrom: null` rather than fabricating `0.0` or taking $\sqrt{|r_s^2|}$.
- **Ready-to-Run Execution Command (once M1/M3 + TTU rotational constants complete):**
  ```bash
  python scripts/kraitchman_rs.py \
    --parent-abc <A_parent_MHz> <B_parent_MHz> <C_parent_MHz> \
    --iso-abc <A_d1_MHz> <B_d1_MHz> <C_d1_MHz> \
    --parent-mass-amu 86.036779 \
    --delta-mass-amu 1.006277 \
    --mode nonplanar \
    --label AllylFormate_formyl_d1 \
    --course-id CHEM312 \
    --output-json results/kraitchman_rs_formyl_d1.json \
    --output-md results/kraitchman_rs_formyl_d1.md
  ```
  - **Current Status:** `A_parent, B_parent, C_parent` and `A_d1, B_d1, C_d1` are `PENDING` M1 Run `50926833908`, M3 6-shard GVPT2 (`05_gvpt2_6shard_anharmonic.yml`), and TTU/Week 6 isotopologue data.

---

## 2. Audit of `scripts/gvpt2_shard_runner.py` & `scripts/kraitchman_rs.py`

Direct inspection and `C:\Python314\python.exe` verification tests produced the following exact results:

1. **GVPT2 Step-Size Validation (`validate_gvpt2_step_q`):**
   - `MIN_GVPT2_STEP_Q = 0.025`, `MAX_GVPT2_STEP_Q = 0.05`, `DEFAULT_GVPT2_STEP_Q = 0.04`.
   - Tested values in Python:
     - `validate_gvpt2_step_q(0.01)` -> **`FAIL`** (`ValueError: Normal-mode dimensionless step_size (dq) must be within [0.025, 0.05], got 0.01.`)
     - `validate_gvpt2_step_q(0.025)` -> **`PASS`** (`0.025`)
     - `validate_gvpt2_step_q(0.04)` -> **`PASS`** (`0.04`)
     - `validate_gvpt2_step_q(0.05)` -> **`PASS`** (`0.05`)
     - `validate_gvpt2_step_q(0.06)` -> **`FAIL`** (`ValueError: Normal-mode dimensionless step_size (dq) must be within [0.025, 0.05], got 0.06.`)
2. **12-Atom Allyl Formate 6-Shard Partitioning (`partition_displacements_deterministic(30, n_shards=6)`):**
   - `N = 12` atoms -> `3N - 6 = 30` normal modes -> `2 * 30 = 60` displaced Hessians -> **`10` displaced Hessians per shard (`0..5`)**, zero overlap, 100% coverage.
   - Because `plan_eq_hessian` in `05_gvpt2_6shard_anharmonic.yml` has a `90`-minute timeout, passing the M1-optimized global-minimum skew-cis XYZ (`N_imag = 0`) and using `B3LYP-D3BJ` for `def2-TZVP` keeps equilibrium Hessian + 10-displacement shards comfortably inside caps.
3. **GVPT2 Rovibrational Output Bridge to M4:**
   - `aggregate_shards` computes Barone GVPT2 anharmonic frequencies (with Martin Fermi screening), resonance-free Mills/Barone $\Delta B_{\text{vib}}$ (`B_0 = B_e + Delta_B_vib`), and Watson A- & S-reduction quartic centrifugal distortion constants (`Delta_J`, `Delta_JK`, `Delta_K`, `delta_J`, `delta_K` in kHz) ready for `07_spcat_8_18ghz_prediction.yml`. If any shard `0..5` is missing or fails ASR (`max_post_tr_residual <= 1e-3`), `aggregate_shards` fails closed (`PENDING`).

---

## 3. CLI / Guide UX Friction Findings (for `UX_FRICTION_LOG.md`)

1. **`gvpt2_shard_runner.py plan` Silent Bypass vs Workflow Failure on `--step-size 0.01` (`Guide line 180` vs `gvpt2_shard_runner.py` lines 191-253):**
   - Running the Guide's literal command (`gvpt2_shard_runner.py plan ... --step-size 0.01` without `--normal-modes-json`) enters the `cartesian` branch (`lines 247-252`) and silently **skips** `validate_gvpt2_step_q(step_size)`, whereas passing `--normal-modes-json` or dispatching `.github/workflows/05_gvpt2_6shard_anharmonic.yml` (line 119) calls `validate_gvpt2_step_q(0.01)` and crashes with `ValueError`.
2. **`gvpt2_shard_runner.py run-shard` Method Default Drift (`Guide line 187` vs `gvpt2_shard_runner.py` line 36):**
   - Guide uses `--method B3LYP-D3BJ`, while `DEFAULT_GVPT2_METHOD` in `gvpt2_shard_runner.py` and `05_gvpt2_6shard_anharmonic.yml` is `r2SCAN-D4`.
3. **`kraitchman_rs.py` Planar Example Hazard for Non-Planar Skew-Cis Targets (`Guide lines 213-220`):**
   - Guide's second CLI example uses `--mode planar` (valid for planar `HCOOH`). If non-planar `TEAM_99` (allyl formate) copies `--mode planar`, `kraitchman_rs.py` forces `c = 0.0` (`in_plane_fixed: true`) instead of computing $|c|$ via `--mode nonplanar`. Also the Guide omits `--label` and `--course-id` and does not explain that `05_gvpt2_6shard_anharmonic.yml` only outputs parent `B_0`, not isotopologue `B_0'`.
4. **Minor Docstring vs CODATA Constant Rounding in `kraitchman_rs.py` (`line 15` vs `line 66`):**
   - Docstring states `K = 505379.04596 MHz * u * A^2`, while the runtime CODATA 2018 formula (`PLANCK_H_J_S / (8 * pi^2 * ATOMIC_MASS_U_KG * 1e-14)`) computes `505379.009141 MHz * amu * A^2` (`7.3e-8` relative difference; negligible for students, worth noting for strict provenance audits).
