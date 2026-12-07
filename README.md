# e8-quasicrystal-spectral-action

[![CI](https://github.com/kqalea/e8-quasicrystal-spectral-action/actions/workflows/ci.yml/badge.svg)](https://github.com/kqalea/e8-quasicrystal-spectral-action/actions/workflows/ci.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24791749.svg)](https://doi.org/10.5281/zenodo.24791749)

Two dependency-free Rust engines that evaluate the exact one-loop spectral action of a single
metric- and gauge-covariant Voronoi–DEC Wilson–Dirac operator on a three-dimensional
cut-and-project icosahedral quasicrystal, together with the magnetic and electric stiffnesses and
the spin-2 counterterm classification of the same operator.

Reproducibility artifact for *Symmetry Constraints and Non-Periodic Limits of One-Loop Gauge and
Spin-2 Counterterms on a Cut-and-Project Icosahedral Lattice* (manuscript in [`paper/`](paper/)).

> **v2.0.0 Correction Notice.** The curved-metric gravity numbers published in
> `v1.0.0` / `v1.0.1` (`Z_grav = +1.884e-2 / +1.861e-2`, `+4.9% / +3.6%`, `50.8x`,
> `0.3323`, `v1.0 eta_diff`) are **formally retracted**: a three-line transposed-index
> and flipped-sign defect in `stage0b` inverted the curved spin connection
> (`omega -> -omega`) and violated `grad_i gamma^j = 0`. The defect is fixed in
> `v2.0.0`, verified by the first-principles gate `G2b-5` (`grad_i gamma^j = 0` to
> `7.32e-16`), and a full manifest is archived in
> [`logs/RETRACTED_v1_gravity.md`](logs/RETRACTED_v1_gravity.md). Use `v2.0.1` via the Version DOI `10.5281/zenodo.24791749`.

## What this is

Both engines run on the canonical `D_6 ⊂ E_8 → H_3` cut-and-project point set at perpendicular
acceptance width `w_perp = 0.80`, normalised to unit number density, and on an equal-density
`Z^3` control. The canonical cavity has `V_int = 303` sites (`4V = 1212`); the density-aligned
cavity has `V_int = 645` (`4V = 2580`). Every engine is a single `.rs` file using only `std`;
both build at **0 error / 0 warning**.

| engine | sector | what it does | logs |
| --- | --- | --- | --- |
| `e8_stage0a_spectral_action_smoke` | gauge (`a_4`) | exact `U(1)` covariance and photon masslessness, the Collins one-loop anisotropy test over 64 Fibonacci directions with OLS de-aliasing, the exact `Z_E / Z_B` electric–magnetic split from the static 3D↔4D trace identity, off-origin high-`k_0` and self-averaging audits, and the geometry audit of the single-cell moment identity | `paper5_v2_geom_audit.log`, `paper5_v2_electric_audit.log`, `paper5_v2_offorigin_audit.log` (high-`k_0` part), `paper5_v2_1_rint52_and_m0.log` (gauge part), `paper5_v2_stage0a_n64.log`, `paper5_stage0a_ergodicity.log` |
| `e8_stage0b_induced_gravity_smoke` | gravity (`a_2`) | covariant DEC Wilson–Dirac under a 3D metric with the verified spin connection, induced TT stiffness, the `I_h` Schur counterterm classification, the fixed-lattice diffeomorphism audit, and the `R_win` shear/envelope separation | `paper5_v2_stage0b_smoke.log`, `paper5_v2_gravity_diag.log`, `paper5_v2_stage0b_lam_scan.log`, `paper5_v2_offorigin_audit.log` (gravity part), `paper5_v2_1_rint52_and_m0.log` (gravity part) |

## Headline numbers

| quantity | value | meaning |
| --- | --- | --- |
| Precision gates | **22 grouped checks** (13 `stage0a` + 9 `stage0b`) | every gate printed with measured value and threshold |
| Spin-connection gate | `G2b-5`: `grad_i gamma^j = 0` to `7.32e-16` (TT) / `2.02e-12` (non-Abelian) | first-principles lock on the covariant connection |
| Path-ordered transport | `G2b-2ii`: `S''(+omega) = +7.95e-9`, ratio `3.56e-8` | `1.7e5` improvement over the retracted engine |
| Leading harmonic ratio | `A_6(D_6) / A_4(Z^3) = 3.37e-4` (`2,970x` + `(k a)^2`) | `I_h` forbids `l = 2, 4`; the first invariant is `l = 6` |
| Electric anisotropy | `Z_E` directional CV `460x–2,492x` cleaner on `D_6` at `Lambda = 1.20` | spatial `I_h` protection in the electric sector |
| Speed ratio | `c_EM^2 = Z_B / Z_E ≈ 1.52–1.82` (both lattices agree to `0.02%–0.09%` for `Λ ≤ 1.2`) | spatial-only Wilson regulator breaks 4D `SO(4)`; not a physical prediction |
| Spin-2 counterterms | `Sym^2: 3 -> 2` (`A_{1g} ⊕ E_g ⊕ T_{2g}` -> `A_g ⊕ H_g`) | Fierz–Pauli trace and the four `O(k^2)` kinetic contractions are not protected |
| TT anisotropy | `Z^3/E8` directional CV ratio `17.9x`; `I_h`-orbit invariance `6.14e-7` | `H_g(5)` irreducible under `I_h` |
| Off-origin `V_4` average | directional CV `1.235%` vs `Z^3` frozen `23.87%` (`19.3x`) | single-centre CV is `8.1%–10.0%`: statistical, not exact |
| Density alignment | `R_int = 4.5 -> 5.2` shifts all `D_6` sectors by `< 1%` (`+0.24%, -0.26%, +0.50%, +0.93%`) | bounds Dirichlet boundary effects to `~3.66` pp (`<~3.7` pp, `<~8%` of the deficit) |
| Regulator attribution | bulk-Wilson artifact `>= 92%` of the deficit; `R_int -> ∞` saturates near `0.565x`; `36%` deficit survives `m_0 -> 0` | stiffness magnitudes have **no physical predictive status** |
| Ergodicity collapse | `0.1439% -> 0.0129%` (`11.2x`, `proportional to m^-1.16`) vs `Z^3` frozen `0.1418%` | overlapping-window spatial averaging on an aperiodic mesh |

## The five explicit scope boundaries

1. **Vector-like 3D Wilson–Dirac only.** Chiral `SU(2)_L`, overlap/Ginsparg–Wilson fermions and
   fermionic self-energy anisotropy are outside scope; the implicit length scale of the Wilson
   Laplacian is non-unique across variable cell sizes.
2. **Fixed-vertex spatial mesh only.** Continuous diffeomorphism invariance is broken at the UV
   cutoff; the measured `eta_diff ~ 6–6,755` is reported as a quantitative No-Go, not fixed by
   the gap structure.
3. **Finite Dirichlet cavities.** `R_int = 4.5–5.2` with `V_int = 303–645`, IR gap
   `Delta_IR ≈ 0.80` and UV band top `lambda_max = 5.11`; boundary effects are bounded by the
   density-aligned comparison, but no thermodynamic limit is taken.
4. **Static, kinematic 3+1D identity.** The `3+1D` lift is an exact kinematic trace identity, not a
   claim of 4D Lorentz symmetry; `c_EM^2 != 1` is an artifact of the spatial-only Wilson
   normalization.
5. **No physical prediction for the stiffness magnitudes.** The durable results are the exact
   same-volume, same-operator symmetry classification and the failure-boundary map contrasting
   `I_h` with `O_h`.

## Reproducing

```sh
rustc -O src/e8_stage0a_spectral_action_smoke.rs -o e8_stage0a_smoke
rustc -O src/e8_stage0b_induced_gravity_smoke.rs -o e8_stage0b_smoke

./e8_stage0a_smoke --geom-audit          # 0.1 s  -> logs/paper5_v2_geom_audit.log
./e8_stage0a_smoke --electric-audit      # ~17 min -> logs/paper5_v2_electric_audit.log
./e8_stage0a_smoke --off-origin-highk    # ~10 min -> logs/paper5_v2_offorigin_audit.log
./e8_stage0a_smoke --r2                  # ~9 min  -> logs/paper5_v2_1_rint52_and_m0.log
P5_NMAIN=64 P5_NSIDE=24 ./e8_stage0a_smoke   # ~18 min -> logs/paper5_v2_stage0a_n64.log

./e8_stage0b_smoke                       # ~2.5 min -> logs/paper5_v2_stage0b_smoke.log
./e8_stage0b_smoke --v2-diag             # ~46 s  -> logs/paper5_v2_gravity_diag.log
./e8_stage0b_smoke --v11                 # ~95 s  -> logs/paper5_v2_stage0b_lam_scan.log
./e8_stage0b_smoke --off-origin-grav     # ~4 min -> logs/paper5_v2_offorigin_audit.log
./e8_stage0b_smoke --r2                  # ~7 min -> logs/paper5_v2_1_rint52_and_m0.log
./e8_stage0b_smoke --rw-check            # ~45 s -> logs/paper5_v2_stage0b_lam_scan.log (part 2)
./e8_stage0a_smoke --ergodicity          # ~21 min -> logs/paper5_stage0a_ergodicity.log
```

`python3 tools/verify_paper5_numbers.py` checks **114 quantities** against the nine shipped
`v2.0.0` logs, and refuses to read the two retracted `v1.0.x` gravity logs.
`python3 tools/scan_cjk.py` guards the two Rust sources against untranslated CJK output.

## CI

GitHub Actions runs on every push: both engines must compile at 0 error / 0 warning, the four
figure sources and their PDFs must be present, `scan_cjk` must report zero untranslated lines, and
the traceability gate must pass.

## Citing

See [`CITATION.cff`](CITATION.cff). The current release is `v2.0.1`, version DOI `10.5281/zenodo.24791749`
(`https://zenodo.org/records/24791749`); the `v2.0.0` archival record is
`10.5281/zenodo.24791216`, and the Zenodo Concept DOI `10.5281/zenodo.24775982` resolves to
the latest `v2.0.x` snapshot. If you use the v1.0.x gravity numbers, do not: they are retracted
([manifest](logs/RETRACTED_v1_gravity.md)).

## License

Code is MIT; the manuscript, figures and logs are CC BY 4.0. See [`LICENSING.md`](LICENSING.md).
