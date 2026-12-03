# Paper 5 v1.0.1 — Zenodo Concept DOI recorded

Patch release. The engines, the six execution logs, the four figure sources, the 17-page
manuscript and every scientific number are unchanged from v1.0.0. This release records the
Zenodo Concept DOI and points the manuscript's Data Availability statement at the public
repository.

**Concept DOI** (all versions; always resolves to the latest):
[`10.5281/zenodo.24775982`](https://doi.org/10.5281/zenodo.24775982)

> **Scope in one line.** This is a one-loop background-field spectral-action computation on a
> fixed cut-and-project lattice, not a dynamical quantum-gravity simulation. The fixed lattice
> breaking continuous diffeomorphisms is measured and reported as a quantitative No-Go, and the
> surviving structural result is the `I_h` Schur protection of the spin-2 sector.

## What this is

The same metric- and gauge-covariant Voronoi–DEC Wilson–Dirac operator is used for both sectors
on the canonical `D_6 ⊂ E_8 → H_3` icosahedral quasicrystal (`w_perp = 0.80`, `V_int = 303`,
`4V = 1212`) and an equal-density `Z^3` control:

- **Stage 0a — gauge sector (`a_4`).** Exact `U(1)` link covariance, one-loop photon
  masslessness, the Collins-2004 test of `ℓ = 4` birefringence over 64 hemisphere Fibonacci
  directions with unbiased 28-harmonic OLS de-aliasing, off-origin spatial self-averaging in an
  expanded cavity, and the 3D Wilson–Dirac fermionic area law from the negative-energy sea
  projector.
- **Stage 0b — gravitational sector (`a_2`).** The same operator under a 3D metric
  (`H_W[g] = H_kin[g] + H_wil[g]`), induced Einstein–Hilbert stiffness on unimodular TT waves,
  the representation-theoretic Schur protection, and an exact diff-pullback audit of
  fixed-lattice diffeomorphism breaking.

## Headline results

| quantity | value |
| --- | --- |
| pure-gauge one-loop masslessness | `\|Δ^{(2)}S\| = 1.21×10^{-13}` (rel `8.05×10^{-15}`) |
| Yang–Mills stiffness | `Z_YM^wave = +0.0413 − 0.0062 k_0^2` (E8); Z3 slope `−0.0062 k_0^2` |
| one-loop `ℓ = 4` suppression | **`2.27×10^8×`** `Z^3/E8` at `Λ = 1.20`, 64 directions |
| directional CV suppression | `101× / 3,037× / 47,911× / 1,286×` at `Λ = 0.8 / 1.2 / 1.5 / 2.0` |
| exact `I_h` orbit invariance | `8.80×10^{-14}` (Z3 control `5.59×10^{-3}`) |
| off-origin self-average | E8 single-centre `0.1354% < 0.1421%`; `m = 1→8` collapses `11.2×` to `0.0129%`, Z3 frozen at `0.1418%` (ratio `11.0×`) |
| induced Einstein stiffness | `+1.884×10^{-2}` (`W_2`) / `+1.861×10^{-2}` (`W_4`) vs continuum `+1.796×10^{-2}` (`+4.9% / +3.6%`) |
| gravity-to-gauge ratio | `Z_grav/(Λ^2 Z_YM) = 0.3323` |
| Z3 shear-pole penalty | CV ratio `50.8×`, `I_h`-orbit breaking `24.2%` |
| diffeomorphism audit | `η_diff = 20–476` (`W_4`) / `56–807` (`W_2`); slopes `3.96 → 2.59` bracket `Λ^3` |
| fermion area law | `α_{1/2}^{eff} = 0.057608`, ratio `0.9421`; `η_{1/2}^{WD} = 2.1384` (Z3 `2.1630`, `1.1%`) |
| spacing calibration | `κ_SM^{WD} = 4.874 ℓ_P`, `κ_SM^{WD+C} = 4.726 ℓ_P` |

All 17 precision gates print their measured value and threshold in the shipped logs. Both
engines compile at **0 error / 0 warning**.

## The four boundaries the paper states explicitly

1. **One-loop background-field effective action.** `U_e` and `g_ij` are classical probe fields;
   the object computed is `Tr exp(−H_W[g,U]^2/Λ^2)`, not a dynamical path integral.
2. **Fixed-lattice diffeomorphisms are broken.** A fixed-vertex mesh generates a relevant `Λ^3`
   elastic shear modulus; the measured `η_diff ≫ 1` is a result. Under `I_h`, `H_g(5)` is
   irreducible, so a single isotropic counterterm is the only invariant one; under `O_h` the
   `E_g ⊕ T_2g` split leaves two unequal shear moduli and a `1/k_0^2` pole.
3. **The `Λ^{5.2}` global slope is an artefact.** The finite cavity has an IR gap
   (`Δ_IR ≈ 0.80–0.89`) and a UV band top at `5.106`; the piecewise slopes cross the gap and
   then bracket the `Λ^3` dimension. The exponent is never claimed as physical.
4. **Wilson doublers are part of the measurement.** At `r_W = 1.0` the seven heavy doublers
   explain the `Λ ≥ 1.5` rise of `Z_grav` and the UV-dressed `η_{1/2} = 2.138 > 1`. Overlap /
   Ginsparg–Wilson fermions and chiral gauge coupling are future work.

`α_{1/2}` is not universal (it depends on `r_W`, the boundary cut and the lattice); the robust
cross-paper quantity is the cross-lattice ratio `0.9421`, against `0.9529` for scalars and
`0.9335` for Maxwell modes in Paper 3B.

## Verify it yourself

```bash
rustc -O src/e8_stage0a_spectral_action_smoke.rs -o /tmp/e8_stage0a_smoke
rustc -O src/e8_stage0b_induced_gravity_smoke.rs  -o /tmp/e8_stage0b

/tmp/e8_stage0b --v11                  # ~30 s, reproduces the v1.2 diagnostic
python3 tools/verify_paper5_numbers.py # 134 quantities, paper <-> logs
```

The full command that produced each of the six shipped logs is in
[`REPRODUCE.md`](REPRODUCE.md). The traceability gate checks every headline number three ways
and fails on any drift; it is the same gate CI runs.

## Contents

| path | what it is |
| --- | --- |
| `src/e8_stage0a_spectral_action_smoke.rs` | gauge sector, Collins test, spatial ergodicity, fermion area law |
| `src/e8_stage0b_induced_gravity_smoke.rs` | metric sector, induced gravity, diffeomorphism audit |
| `logs/` | the six archived logs the manuscript cites |
| `paper/paper_5.tex`, `paper/paper_5.pdf` | the 17-page manuscript |
| `paper/figs/` | four standalone `pgfplots` figures (`.tex` + `.pdf`) |
| `tools/verify_paper5_numbers.py` | 134-quantity traceability gate (CI) |
| `tools/scan_cjk.py` | English-only gate for the engine output (CI) |

## Licensing

- **Code** (`src/`, `tools/`): MIT — see [`LICENSE`](LICENSE)
- **Manuscript, figures, logs**: CC BY 4.0 — see [`LICENSE-CC-BY-4.0.txt`](LICENSE-CC-BY-4.0.txt)

The Planck data used by the companion papers are public and are not redistributed here; this
repository contains no external data at all.

---

**Companion artifacts**

- Paper 2 quasicrystal lattice field theory — [10.5281/zenodo.24734895](https://doi.org/10.5281/zenodo.24734895)
- Paper 3A discrete Regge gravity — [10.5281/zenodo.24750508](https://doi.org/10.5281/zenodo.24750508)
- Paper 3B multi-spin black-hole entropy — [10.5281/zenodo.24759523](https://doi.org/10.5281/zenodo.24759523)

**Concept DOI** (always resolves to the latest version): [`10.5281/zenodo.24775982`](https://doi.org/10.5281/zenodo.24775982)
