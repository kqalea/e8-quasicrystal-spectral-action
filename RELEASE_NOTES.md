# Release notes

## v2.0.1 (2026-12-03) — patch: arithmetic and metadata consistency

No new calculations; 23 pages, 0 error / 0 overfull / 0 undefined reference; 114/114 traceability.

- **W2 continuum ratio corrected.** Eq. (22) and Table 4 now quote the `k_0^2 -> 0`
  extrapolated intercept `+9.167e-3 / 1.79587e-2 = 0.510x` (the single-point
  `k_0 = 0.55` value is `0.505x`; the earlier `0.511x` came from an old `9.18e-3` W2
  value). `logs/RETRACTED_v1_gravity.md` records both numbers.
- **Reproducibility Statement** now cites the `v2.0.0` archival record
  `10.5281/zenodo.24791216` alongside the Concept DOI and notes this `v2.0.1` patch.
- **Boundary wording kept asymptotic.** The unrounded two-point estimate is
  `3.656 pp`, so the paper uses `<~3.7 pp (<~8%)` and `<~92%>` rather than a hard
  `<= 3.65` inequality; the exact `f_b c = 0.165 -> 3.66 pp` derivation is in §4.2 and
  the massless-limit `0.643x` was added to the §1 scope bullet.
- **PDF version label** now reads `Version 2.0.1 (December 3, 2026)`, aligned with the
  Zenodo UTC date.
- **Conclusion 4(a)** makes the `Lambda a -> 0` trajectory the explicit priority and
  states that `R_int -> infinity` alone at fixed `Lambda a = 1.2` saturates at `0.565x`.
- **Archived** as Zenodo version DOI `10.5281/zenodo.24791749` (record 24791749), under the
  Concept DOI `10.5281/zenodo.24775982`; the `v2.0.0` record remains `10.5281/zenodo.24791216`.

## v2.0.0 (2026-12-03) — symmetry-classification release

**This is the first release that supersedes the retracted v1.0.x curved-metric gravity numbers.**

### What changed relative to v1.0.1

- **Spin-connection correction (breaking fix).** Three lines in `stage0b` (`spin_w` /
  `rotation_frame`) used a transposed frame/coordinate index together with a compensating global
  minus sign. The pair cancelled on flat Abelian rotations (so the original `G2b-2i` passed) but
  inverted the entire curved spin connection (`omega -> -omega`) on symmetric curved dreibeins,
  violating `grad_i gamma^j = 0` at `O(eps)` and injecting a spurious `O(omega^2)` torsion-like
  shift of about `+9e-3`. The corrected connection is locked by the new first-principles gate
  `G2b-5` (`grad_i gamma^j = 0` to `7.32e-16` on TT metrics and `2.02e-12` on non-Abelian frame
  rotations); `G2b-2ii` drops from `+1.39e-3` to `+7.95e-9` and `G4b` to `6.14e-7`.
- **Electric sector added.** The static 3+1D Euclidean trace identity plus the exact
  `omega_tau`-integrated second variation gives `Z_E^wave`; the measured
  `c_EM^2 = Z_B / Z_E = 1.52-1.82` on both `D_6 -> H_3` and `Z^3` (agreeing to `0.02%-0.09%`)
  is an artifact of the spatial-only Wilson regulator, not a physical prediction.
- **Geometry audit added.** `--geom-audit` documents the `303 -> 525 -> 645` shell staircase, the
  exact face-centroid identity (`2.12e-15`), the strictly traceless per-cell edge-midpoint error
  tensor (`|tr E_u|/V_u = 1.67e-15`, mean amplitude `0.251-0.315`), the origin-core cancellation
  (`8.31e-17`) and the shifted-core residual (`4.71e-3`).
- **Density-aligned cavity and mass scan added.** `--r2` compares `R_int = 4.5 -> 5.2`
  (density mismatch `22% -> 4%`): all `D_6` sectors shift by `< 1%`
  (`+0.24%, -0.26%, +0.50%, +0.93%`), bounding Dirichlet boundary effects to
  `~3.66` percentage points (`<~3.7` pp, `<~8%` of the deficit, asymptotic two-point estimate); the `m_0 = {0.00, 0.05, 0.20}` scan shows the linear Wilson
  additive mass (the baseline `m_0 = 0.05` lowers `Z_grav` by `17.7%`) while `c_EM^2` moves by
  only `+0.91% / +2.85%`.
- **Precision upgrades.** Fourth-order Taylor branch of the Duhamel divided difference
  (`|a-b| <= 1e-4`), cancellation-free `delta_e_inv`/`delta_g` with four-point Richardson
  derivatives, `K = 4` fourth-order Magnus edge integration, four-point Richardson `H_1`/`H_2`,
  and `rcond`/`cond`/`rel_resid`/`abs_resid` OLS diagnostics.
- **Scope tightened.** The manuscript is retitled *Symmetry Constraints and Non-Periodic Limits of
  One-Loop Gauge and Spin-2 Counterterms on a Cut-and-Project Icosahedral Lattice*, the
  entanglement-entropy / `kappa_SM` section is removed, and the stiffness magnitudes are explicitly
  assigned no physical predictive status (bulk Wilson-regulator artifact `>= 92%`).

### Retracted v1.0.x gravity values (do not cite)

The `v1.0.0`/`v1.0.1` gravity logs (`logs/paper5_stage0b_smoke.log`,
`logs/paper5_stage0b_v1_2_diag.log`) are **formally retracted**. The affected numbers are:

- `Z_grav(0.55) = +1.884e-2` (`W_2`, quoted as `+4.9%` of continuum)
- `Z_grav(0.55) = +1.861e-2` (`W_4`, quoted as `+3.6%` of continuum)
- `W_2` CV ratio `Z3/E8 = 50.8x`
- `Z_grav / (Lambda^2 Z_YM) = 0.3323`
- `v1.0.x` `eta_diff` values in the range `20-807`

The full manifest is in [`logs/RETRACTED_v1_gravity.md`](logs/RETRACTED_v1_gravity.md). The
corrected `v2.0.0` values are `Z_grav = +9.073e-3 (W_2)` / `+9.497e-3 (W_4)` at `Lambda = 1.20`,
a `W_4` plateau of `0.803x / 0.778x` of continuum at `Lambda = 1.5 / 2.0`, and
`Z_grav/(Lambda^2 Z_B) = 0.1601`.

### Verification

- 22 grouped precision gates (13 `stage0a` + 9 `stage0b`), all printed with measured values and
  thresholds.
- `python3 tools/verify_paper5_numbers.py`: **114 quantities** traced to nine shipped `v2.0.0`
  logs; the two retracted logs are refused as sources.
- `python3 tools/scan_cjk.py`: zero untranslated output lines.
- Manuscript: 23 pages, `0 error / 0 overfull / 0 undefined reference`.
- Both engines compile with `rustc -O` at `0 error / 0 warning`.

### Archival

Zenodo version DOI `10.5281/zenodo.24791216` (record 24791216) is this `v2.0.0` snapshot; the Concept DOI `10.5281/zenodo.24775982` now resolves to it. The previous
`v1.0.1` record carries a correction note in its description.

## v1.0.1 (2026-12-03)

- Recorded the Zenodo Concept DOI `10.5281/zenodo.24775982` in the repository metadata.

## v1.0.0 (2026-12-03)

- Initial release: two DEC spectral engines, six execution logs, manuscript and a 134-quantity
  number-traceability gate. **Gravity numbers in this release are retracted** — see `v2.0.0`.
