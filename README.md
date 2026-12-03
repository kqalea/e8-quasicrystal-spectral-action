# e8-quasicrystal-spectral-action

[![CI](https://github.com/kqalea/e8-quasicrystal-spectral-action/actions/workflows/ci.yml/badge.svg)](https://github.com/kqalea/e8-quasicrystal-spectral-action/actions/workflows/ci.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24775982.svg)](https://doi.org/10.5281/zenodo.24775982)

Two dependency-free Rust engines that evaluate the exact one-loop spectral action of a single
metric- and gauge-covariant Voronoi–DEC Wilson–Dirac operator on a three-dimensional
cut-and-project icosahedral quasicrystal, together with the negative-energy sea projector of the
same free operator.

Reproducibility artifact for *One-Loop Spectral Action, Radiative Isotropy Protection, and
Induced Einstein Gravity on a Three-Dimensional Cut-and-Project Icosahedral Quasicrystal*
(manuscript in [`paper/`](paper/)).

## What this is

Both engines run on the canonical `D_6 ⊂ E_8 → H_3` cut-and-project point set at perpendicular
acceptance width `w_perp = 0.80`, normalised to unit number density, and on an equal-density
`Z^3` control. The interior complex has `V_int = 303` sites (`4V = 1212`) in the canonical
cavity and `V_int = 645` (`4V = 2580`) in the expanded ergodicity cavity. Every engine is a
single `.rs` file using only `std`; both build at **0 error / 0 warning**.

| engine | sector | what it does | log | wall clock |
| --- | --- | --- | --- | --- |
| `e8_stage0a_spectral_action_smoke` | gauge (`a_4`) | exact `U(1)` covariance and photon masslessness, Collins-2004 one-loop anisotropy over 64 Fibonacci directions, `A_ℓ` OLS de-aliasing, off-origin spatial self-averaging, and the 3D fermion area law from the negative-sea projector | `paper5_stage0a_smoke.log`, `..._n64.log`, `..._offorigin.log`, `..._ergodicity.log` | 118 s / 434 s / 423 s / ~21 min |
| `e8_stage0b_induced_gravity_smoke` | gravity (`a_2`) | covariant DEC Wilson–Dirac under a 3D metric, induced Einstein–Hilbert stiffness on TT waves, the `I_h` Schur protection theorem, and the fixed-lattice diffeomorphism audit | `paper5_stage0b_smoke.log`, `paper5_stage0b_v1_2_diag.log` | 99 s / 30 s |

## Headline numbers

| quantity | value | source |
| --- | --- | --- |
| pure-gauge one-loop masslessness | `\|Δ^{(2)}S\| = 1.21×10^{-13}` (rel `8.05×10^{-15}`) | `paper5_stage0a_smoke.log` (G5) |
| window-subtracted Yang–Mills stiffness | `Z_YM^wave = +0.0413 − 0.0062 k_0^2` (E8), `−0.0062 k_0^2` (Z3) | same |
| one-loop `ℓ=4` birefringence, 64-dir OLS | **`2.27×10^8×`** suppression `Z^3/E_8` at `Λ = 1.20` | `paper5_stage0a_smoke_n64.log` |
| directional CV suppression | `101× → 3,037× → 47,911× → 1,286×` at `Λ = 0.8/1.2/1.5/2.0` | `..._n64.log`, `..._offorigin.log` |
| exact `I_h` orbit invariance | `8.80×10^{-14}` (Z3: `5.59×10^{-3}`) | `paper5_stage0a_smoke.log` (G9) |
| off-origin spatial self-average | E8 single-centre `0.1354% <` Z3 `0.1421%`; `m = 1→8` collapse `0.1439% → 0.0129%` (`11.2×`, `∝ m^{-1.16}`) vs Z3 frozen `0.1399% → 0.1418%` | `paper5_stage0a_ergodicity.log` |
| induced Einstein stiffness | `+1.929 / +1.884 / +1.832 ×10^{-2}` (`W_2`, CV `0.47–0.73%`); `+1.861×10^{-2}` (`W_4`) vs continuum `+1.796×10^{-2}` (`+4.9% / +3.6%`) | `paper5_stage0b_smoke.log`, `paper5_stage0b_v1_2_diag.log` |
| gravity-to-gauge ratio | `Z_grav/(Λ^2 Z_YM) = 0.3323` | `paper5_stage0b_smoke.log` |
| Z3 shear-pole penalty | CV ratio `50.8×`, `I_h`-orbit breaking `24.2%` | same |
| fixed-lattice diffeomorphism audit | `η_diff = 20–476` (`W_4`) / `56–807` (`W_2`); piecewise slopes `3.96 → 2.59` bracket `Λ^3` | `paper5_stage0b_v1_2_diag.log` |
| 3D Wilson–Dirac area coefficient | `α_{1/2}^{eff} = 0.057608`, `α_{1/2}^{eff}(E8)/α_{1/2}(Z^3) = 0.9421` | `paper5_stage0a_smoke.log` |
| UV-doubler-dressed weight | `η_{1/2}^{WD} = 2.1384` (Z3 control `2.1630`, `1.1%` agreement) | same |
| updated spacing calibration | `κ_SM^{WD} = 4.874 ℓ_P`; `κ_SM^{WD+C} = 4.726 ℓ_P` | same |

All 17 precision gates (G1–G9 in stage 0a, G1b–G4b in stage 0b) are printed with their measured
values and thresholds in the shipped logs.

## The honest part

The paper is explicit about four boundaries, and so is this repository:

- **One-loop background-field effective action.** Both the `U(1)` link and the metric are
  classical probe fields. The engines compute the exact fermionic spectral action
  `Tr exp(−H_W[g,U]^2/Λ^2)`, not a non-perturbative dynamical quantum-gravity path integral.
- **Fixed-vertex diffeomorphism breaking is a result, not a nuisance.** A fixed mesh necessarily
  generates a relevant `Λ^3` elastic shear modulus, and the measured `η_diff ≫ 1` is reported as
  a quantitative No-Go. What the paper claims is a *structural* theorem: under `I_h` the
  five-dimensional spin-2 space `H_g(5)` is irreducible, so a single isotropic counterterm is the
  only `I_h`-invariant one; under `O_h` it splits into `E_g ⊕ T_2g` and two unequal shear moduli
  remain.
- **The naive `Λ^{5.2}` global slope is a gapped heat-kernel artefact.** The finite Dirichlet
  cavity has an infrared gap `Δ_IR ≈ 0.80–0.89` and a UV band top at `λ = 5.106`; piecewise
  slopes cross the gap (`6.08 → 5.15`) and then bracket `3` (`3.96` on `[1.2,1.5]`, `2.59` on
  `[1.5,2.0]`). The `Λ^{5.2}` label is never used as a physical exponent.
- **Wilson doublers are part of the measurement.** At `r_W = 1.0` the 3D spectrum carries seven
  heavy doublers; they explain both the rise of `Z_grav(Λ)` for `Λ ≥ 1.5` and the UV-dressed
  weight `η_{1/2} = 2.138 > 1`. A doubler-free overlap/Ginsparg–Wilson measurement and chiral
  gauge coupling are stated as future work, not claimed here.

The area-law coefficient is **not universal**: it depends on `r_W`, on the boundary cut, and on
the lattice. The robust quantity quoted across papers is the cross-lattice geometric ratio
(`0.9421` here, against `0.9529` for scalars and `0.9335` for Maxwell modes in Paper 3B).

## Repository structure

```text
e8-quasicrystal-spectral-action/
├── src/
│   ├── e8_stage0a_spectral_action_smoke.rs    # gauge sector, Collins test, fermion area law
│   └── e8_stage0b_induced_gravity_smoke.rs    # metric sector, induced gravity, diffeo audit
├── logs/                                      # the six archived execution logs cited by the paper
├── paper/
│   ├── paper_5.tex, paper_5.pdf               # the 17-page manuscript
│   └── figs/                                  # four pure-pgfplots figures (.tex + .pdf)
├── tools/
│   ├── verify_paper5_numbers.py               # 134 quantities: paper <-> logs
│   └── scan_cjk.py                            # engines must emit English only
├── docs/
│   ├── GITHUB_ABOUT.txt
│   └── RELEASE_DESCRIPTION_v1.0.0.md
├── .github/workflows/ci.yml                   # build, English check, number traceability
├── CITATION.cff
├── LICENSE, LICENSE-CC-BY-4.0.txt, LICENSING.md
├── README.md, REPRODUCE.md, RELEASE_NOTES.md
└── .zenodo.json
```

## Quick start

```bash
rustc -O src/e8_stage0a_spectral_action_smoke.rs -o /tmp/s0a
rustc -O src/e8_stage0b_induced_gravity_smoke.rs  -o /tmp/s0b

/tmp/s0a                  # ~2 min, 16-direction default schedule
/tmp/s0b                  # ~1.7 min, Checkpoints 1 + 2
```

The full 64-direction schedule and the two extended stage-0a modes are documented in
[`REPRODUCE.md`](REPRODUCE.md), together with the exact command that produced each shipped log.

## Number provenance

Every headline number in the manuscript is traced to one of the six shipped logs by

```bash
python3 tools/verify_paper5_numbers.py
```

which checks **134** quantities three ways: the log still contains the value, the manuscript
still contains the formatted literal, and the manuscript's number agrees with the log within
tolerance. It fails on any drift and is the same gate CI runs on every push. The logs are the
source of truth; if a number is not in a log, it is derived from logged values inside the script
(and the derivation is visible in the source).

## Citation

Machine-readable metadata is in [`CITATION.cff`](CITATION.cff). Zenodo Concept DOI (all
versions; always resolves to the latest):
[`10.5281/zenodo.24775982`](https://doi.org/10.5281/zenodo.24775982).

## License

Code (`src/`, `tools/`) is MIT. The manuscript, figures and logs are CC BY 4.0. See
[`LICENSING.md`](LICENSING.md), [`LICENSE`](LICENSE) and
[`LICENSE-CC-BY-4.0.txt`](LICENSE-CC-BY-4.0.txt).
