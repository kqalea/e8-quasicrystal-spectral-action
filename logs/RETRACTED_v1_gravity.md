# RETRACTED: v1.0.0 / v1.0.1 gravity logs

**Status: formally retracted. Do not quote, cite, or compare against these numbers.**

## What was wrong

In the `v1.0.0` / `v1.0.1` `stage0b` engine, three lines of `spin_w` /
`rotation_frame` used a transposed frame/coordinate index together with a
compensating global minus sign (`w[c] -= ...`). The pair cancelled on flat
Abelian rotations (so the original `G2b-2i` passed) but inverted the entire
curved spin connection (`omega -> -omega`) on symmetric curved dreibeins.
This violated the covariant-constant identity `grad_i gamma^j = 0` at
`O(eps)` and injected a spurious `O(omega^2)` torsion-like shift of about
`+9e-3`.

## Retracted values

The following `v1.0.x` gravity numbers (logged in
`logs/paper5_stage0b_smoke.log` and `logs/paper5_stage0b_v1_2_diag.log`)
are withdrawn:

- `Z_grav(0.55) = +1.884e-2` (`W_2`, reported as `+4.9%` of continuum)
- `Z_grav(0.55) = +1.861e-2` (`W_4`, reported as `+3.6%` of continuum)
- `W_2` CV ratio `Z3/E8 = 50.8x`
- `Z_grav / (Lambda^2 Z_YM) = 0.3323`
- `v1.0.x` `eta_diff` values in the range `20-807`

## What replaces them (v2.0.0)

The corrected engine introduces the first-principles gate `G2b-5`
(`grad_i gamma^j = 0` to `7.32e-16`), `K = 4` fourth-order Magnus edge
integration and four-point Richardson derivatives. `G2b-2ii` drops by
`1.7e5` to `+7.95e-9` and `G4b` to `6.14e-7`. Use the archived `v2.0.0` logs
instead:

| Quantity | Corrected value | Source log |
|---|---|---|
| `Z_grav` (`W_2`) | `+9.073e-3` at `k0=0.55` (0.505x); `+9.167e-3` extrapolated `k0^2 -> 0` (0.510x) | `logs/paper5_v2_stage0b_smoke.log` |
| `Z_grav(k0=0.55)` (`W_4`, single dir) | `+9.497e-3` (0.529x cont.) | `logs/paper5_v2_stage0b_lam_scan.log` |
| `W_4` Lambda plateau (`Lambda=1.5/2.0`) | `0.803x / 0.778x` cont. | `logs/paper5_v2_stage0b_lam_scan.log` |
| `Z_grav / (Lambda^2 Z_B)` | `0.1601` | `logs/paper5_v2_stage0b_smoke.log` |
| `R_int = 5.2` density-aligned | `+9.585e-3` (0.534x cont.) | `logs/paper5_v2_1_rint52_and_m0.log` |

The manuscript's Appendix A carries the same inventory; the traceability
script (`tools/verify_paper5_numbers.py`) refuses to read the two retracted
logs.

## Zenodo record status (closure)

- `v1.0.1` record `10.5281/zenodo.24776157` carries the public correction banner
  (`[CORRECTION / SUPERSEDED BY v2.0.0]`) at the top of its description, listing the
  retracted values above (verified 2026-12-04).
- `v2.0.0` archive: `10.5281/zenodo.24791216` (record 24791216).
- `v2.0.1` archive (current): `10.5281/zenodo.24791749` (record 24791749), under the
  Concept DOI `10.5281/zenodo.24775982`.
