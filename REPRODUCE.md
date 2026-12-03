# Reproducing the results

Two single-file Rust engines, no external crates, no build system beyond the compiler, and no
downloaded data. The `D_6 ⊂ E_8 → H_3` point sets are generated on the fly.

## 1. Compile

```bash
rustc -O src/e8_stage0a_spectral_action_smoke.rs -o /tmp/e8_stage0a_smoke
rustc -O src/e8_stage0b_induced_gravity_smoke.rs  -o /tmp/e8_stage0b
```

Both must finish at **0 error / 0 warning**. CI compiles both and fails on any warning.

## 2. Reproduce each shipped log

The six archived logs were produced by exactly these commands on the reference machine
(8-core Apple M-series, `rustc` 1.100.0). Wall clocks are from those runs.

| shipped log | command | wall clock |
| --- | --- | --- |
| `paper5_stage0a_smoke.log` | `/tmp/e8_stage0a_smoke` | 118 s |
| `paper5_stage0a_smoke_n64.log` | `P5_NMAIN=64 P5_NSIDE=24 /tmp/e8_stage0a_smoke` | 434 s |
| `paper5_stage0a_offorigin.log` | `/tmp/e8_stage0a_smoke --off-origin` | 423 s |
| `paper5_stage0a_ergodicity.log` | `/tmp/e8_stage0a_smoke --ergodicity` | ~21 min |
| `paper5_stage0b_smoke.log` | `/tmp/e8_stage0b` | 99 s |
| `paper5_stage0b_v1_2_diag.log` | `/tmp/e8_stage0b --v11` | 30 s |

The default stage-0a schedule is the 16-direction main scan plus 4 side directions at
`k_0 = 0.35, 0.75`; `P5_NMAIN=64 P5_NSIDE=24` is the full work-order schedule used for the
28-harmonic OLS de-aliasing. The `--off-origin` run repeats the main pipeline and then evaluates
the shifted-window and `Λ = 2.0` checks. The `--ergodicity` run rebuilds both lattices in the
expanded `R_int = 5.2` cavity, which is why it is the expensive one.

Redirect stdout to a file if you want to diff against the shipped logs:

```bash
/tmp/e8_stage0a_smoke > /tmp/smoke.log
```

## 3. Where each number lives

| manuscript item | log |
| --- | --- |
| Table 1 (17 precision gates) | `paper5_stage0a_smoke.log`, `paper5_stage0b_smoke.log` |
| Table 2 (`Z_YM` harmonic decomposition, `Λ = 0.8/1.2/1.5`) | `paper5_stage0a_smoke_n64.log` |
| Table 2 (`Λ = 2.0`, 16-direction check) | `paper5_stage0a_offorigin.log` |
| Fig. 1(a) OLS `A_2, A_4, A_6` and the `2.27×10^8×` ratio | `paper5_stage0a_smoke_n64.log` |
| Fig. 1(b) `Z_YM^wave(k_0^2)` and the `a_6` slope | `paper5_stage0a_smoke.log` |
| Sec. 3.2 directional CV ratios | `paper5_stage0a_smoke_n64.log` (`Λ = 0.8/1.2/1.5`), `paper5_stage0a_offorigin.log` (`Λ = 2.0`) |
| Sec. 3.3 shifted-window comparison | `paper5_stage0a_offorigin.log` |
| Fig. 2 spatial self-averaging (`m = 1,2,4,8`) | `paper5_stage0a_ergodicity.log` |
| Table 3 / Fig. 3(a) `W_2` TT scan and `η_diff` | `paper5_stage0b_smoke.log` |
| Table 3 / Fig. 3(b) `W_4` scale scan and piecewise slopes | `paper5_stage0b_v1_2_diag.log` |
| Table 4 / Fig. 4 area law, `η_{1/2}`, `κ_SM` | `paper5_stage0a_smoke.log` |

`paper5_stage0b_v1_2_diag.log` is the `--v11` three-in-one diagnostic produced by the patched
stage-0b engine; its closing banner reads `[stage 0b v1.2]`.

## 4. Verification gate

Every headline number in `paper/paper_5.tex` is checked against the shipped logs:

```bash
python3 tools/verify_paper5_numbers.py
```

It must end with

```text
checked 134 quantities against 6 archived logs
PASS: every checked number in paper/paper_5.tex traces to an archived log
```

The script checks three things per quantity: the log still contains it, the manuscript still
contains the formatted literal, and the manuscript value agrees with the log within tolerance.
It exits non-zero on any drift, and CI runs it on every push.

The engines must also emit English only:

```bash
python3 tools/scan_cjk.py
```

## 5. Cross-platform note

The eigenvalues come from a Householder–QL complex Hermitian solver, so machine-precision
residuals (`~10^{-14}`) and the ordering of near-degenerate eigenvalues are not guaranteed to be
bit-identical across `libm` implementations. The physical numbers quoted in the paper are stable
at the printed precision; the comparison gate in this repository deliberately does **not** rerun
the engines, it audits the shipped logs against the manuscript. If you rerun the engines on a
different platform and see last-digit changes in residuals, that is expected; changes in the
physical columns (CV percentages, `A_ℓ`, `Z_grav`, `α_{1/2}`) are not.

## 6. Manuscript

```bash
cd paper
pdflatex paper_5.tex
pdflatex paper_5.tex
```

The four figures are standalone `pgfplots` documents in `paper/figs/`; compile each with
`pdflatex` before compiling the manuscript. The shipped `paper_5.pdf` is 17 pages at
0 error / 0 overfull / 0 undefined reference.
