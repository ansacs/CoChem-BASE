# CHEM490 Kraitchman Single-Substitution Coordinates — `H2O_HDO`

- **Course Institution:** Cumberland University (`CHEM490`)
- **Spectroscopy Collaborator:** Tennessee Tech University
- **Equation Mode:** `nonplanar` (requested: `nonplanar`)
- **Timestamp (UTC):** 2026-11-29T15:39:17Z
- **Mass Parameters:** $M = 18.010565$ amu, $\Delta m = 1.006277$ amu, $\mu = 0.953030$ amu

## Input Rotational Constants (MHz)

| Species | $A$ (MHz) | $B$ (MHz) | $C$ (MHz) | Inertial Defect $\Delta_0$ ($\text{u}\cdot\text{\AA}^2$) |
| --- | ---: | ---: | ---: | ---: |
| Parent | 835840.3000 | 435351.7000 | 278139.8000 | 0.051508 |
| Isotopologue | 701931.5000 | 272912.6000 | 192055.2000 | 0.059644 |

## Kraitchman $|r_s|$ Principal-Axis Coordinates

| Axis | $r_s^2$ ($\text{\AA}^2$) | $|r_s|$ ($\text{\AA}$) | Costain $\delta r_s$ ($\text{\AA}$) | Status |
| --- | ---: | ---: | ---: | --- |
| `a` | +0.574621 | 0.758038 | 0.001979 | REAL |
| `b` | +0.283617 | 0.532557 | 0.002817 | REAL |
| `c` | -0.007938 | `IMAGINARY (null)` | — | **IMAGINARY ($r_s^2 < 0$)** |

- **Distance from Center of Mass $|\mathbf{r}_s|$:** PENDING / UNDEFINED (contains imaginary axis)

> **Costain Imaginary-Coordinate Notice:** One or more axes returned $r_s^2 < 0$. In real ground-state ($B_0$) microwave data, atoms lying close to a principal axis or symmetry plane can exhibit slightly negative $r_s^2$ due to zero-point vibrational effects. This tool reports `abs_rs_angstrom: null` honestly rather than fabricating `0.0`.
