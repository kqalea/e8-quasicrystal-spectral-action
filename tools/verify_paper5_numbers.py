#!/usr/bin/env python3
"""Trace every headline number in paper/paper_5.tex back to an archived Paper 5 log.

Each check names one quantity, the log file and regex that produced it, the exact
LaTeX substring the manuscript must contain, and the numeric value the manuscript
claims.  The script fails when (a) the log no longer contains the number, (b) the
manuscript no longer contains the literal, or (c) the manuscript value differs from
the logged value beyond the stated tolerance.

Run from universe_project/:
    python3 tools/verify_paper5_numbers.py
"""

import io
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "logs")
TEX_PATH = os.path.join(ROOT, "paper", "paper_5.tex")

LOGS = {
    "s0a": "paper5_stage0a_smoke.log",
    "n64": "paper5_stage0a_smoke_n64.log",
    "off": "paper5_stage0a_offorigin.log",
    "erg": "paper5_stage0a_ergodicity.log",
    "s0b": "paper5_stage0b_smoke.log",
    "v12": "paper5_stage0b_v1_2_diag.log",
}

TEX = io.open(TEX_PATH, encoding="utf-8").read()
_failures = []
_checked = 0


def log_text(key):
    path = os.path.join(LOG, LOGS[key])
    if not os.path.exists(path):
        _failures.append(("missing log", path, None, None))
        return ""
    return io.open(path, encoding="utf-8").read()


def grep(key, pattern, group=1, count=1):
    text = log_text(key)
    hits = re.findall(pattern, text)
    if len(hits) < count:
        _failures.append(("log regex miss", f"{key}:{pattern}", len(hits), count))
        return None
    hit = hits[count - 1]
    if isinstance(hit, tuple):
        hit = hit[group - 1]
    try:
        return float(hit)
    except (TypeError, ValueError):
        _failures.append(("log value parse", pattern, hit, None))
        return None


def check(label, key, pattern, tex_literal, claimed, tol=5.0e-3, group=1, count=1):
    global _checked
    _checked += 1
    got = grep(key, pattern, group=group, count=count)
    if got is None:
        return None
    if claimed == 0.0:
        agree = abs(got) <= tol
    else:
        agree = abs(got - claimed) / abs(claimed) <= tol
    if not agree:
        _failures.append(("value mismatch", label, got, claimed))
        return None
    if tex_literal and tex_literal not in TEX:
        _failures.append(("manuscript literal", label, tex_literal, None))
        return None
    return got


def check_derived(label, value, claimed, tex_literal, tol=5.0e-3):
    global _checked
    _checked += 1
    if value is None:
        return None
    agree = abs(value - claimed) / abs(claimed) <= tol if claimed else abs(value) <= tol
    if not agree:
        _failures.append(("derived mismatch", label, value, claimed))
        return None
    if tex_literal and tex_literal not in TEX:
        _failures.append(("manuscript literal", label, tex_literal, None))
        return None
    return value


# =============================================================================
# Stage 0a -- geometry, gates, spectrum (paper5_stage0a_smoke.log)
# =============================================================================
check("V_int", "s0a", r"E8/H3: V_int = (\d+)", r"V_{\mathrm{int}} = 303", 303.0, tol=0)
check("E_int", "s0a", r"E_int = (\d+)", r"E_{\mathrm{int}} = 1{,}290", 1290.0, tol=0)
check("mean coordination", "s0a", r"mean coordination = ([\d.]+)", r"8.515", 8.515, tol=1e-6)
check("a_eff", "s0a", r"a_eff = ([\d.]+)", r"1.029790", 1.029790, tol=1e-9)
check("star0 min", "s0a", r"star0: mean [\d.]+ min ([\d.]+)", r"[0.813, 1.918]", 0.812581, tol=2e-3)
check("star1 min", "s0a", r"star1: mean [\d.]+ min ([\d.]+)", r"[0.071, 1.656]", 0.070726, tol=2e-3)
check("G1 divergence", "s0a", r"Voronoi divergence closure = ([\d.e+-]+) \(threshold", r"2.08\times 10^{-15}", 2.078e-15, tol=1e-2)
check("eigen residual", "s0a", r"residual \|\|H V .* = ([\d.e+-]+) \(threshold", r"9.21\times 10^{-15}", 9.211e-15, tol=1e-2)
check("orthonormality", "s0a", r"orthonormality .* = ([\d.e+-]+) \(threshold", r"1.69\times 10^{-14}", 1.688e-14, tol=1e-2)
check("lambda_max", "s0a", r"lambda_max = ([\d.]+)", r"5.106139", 5.106139, tol=1e-6)
check("min |lambda|", "s0a", r"min \|lambda\| = ([\d.]+)", r"0.514820", 0.514820, tol=1e-6)
check("G5 pure gauge", "s0a", r"pure-gauge field: .* S'' = ([+-][\d.e+-]+)", r"1.21\times 10^{-13}", 1.208e-13, tol=1e-2)
check("G5 relative", "s0a", r"\|S''\| / \(\|H_2 term\| \+ \|H_1 term\|\) = ([\d.e+-]+)", r"8.05\times 10^{-15}", 8.047e-15, tol=1e-2)
check("G5 H2 term", "s0a", r"pure-gauge field: H_2 term = ([+-][\d.e+-]+)", r"7.505264", -7.505264, tol=1e-6)
check("G6 eps=1e-3", "s0a", r"eps = 1.0e-3: .* rel diff = ([\d.e+-]+)", r"1.49\times 10^{-6}", 1.490e-6, tol=1e-2)
check("G6 eps=5e-4", "s0a", r"eps = 5.0e-4: .* rel diff = ([\d.e+-]+)", r"2.90\times 10^{-6}", 2.897e-6, tol=1e-2)
check("G7 packed", "s0a", r"packed cos\+i sin transform .* rel = ([\d.e+-]+)", r"1.56\times 10^{-14}", 1.559e-14, tol=1e-2)
check("G9 E8 orbit", "s0a", r"E8 \(exact I_h lattice\): max relative deviation of Z_YM = ([\d.e+-]+)", r"8.80\times 10^{-14}", 8.802e-14, tol=1e-2)
check("G9 Z3 orbit", "s0a", r"Z3 \(O_h lattice, same I_h rotations\): ([\d.e+-]+)", r"5.59\times 10^{-3}", 5.590e-3, tol=1e-2)
check("S0 E8", "s0a", r"E8: S''_0\(Lam=0\.8,1\.2,1\.5\) = \S+ \+([\d.e+-]+)", r"0.49065", 0.4906488, tol=1e-3)
check("S0 Z3", "s0a", r"Z3: S''_0\(Lam=0\.8,1\.2,1\.5\) = \S+ \+([\d.e+-]+)", r"0.49318", 0.4931791, tol=1e-3)
for k0, val, lit in [("0.35", 4.050645e-2, r"4.051\times 10^{-2}"),
                     ("0.55", 3.936603e-2, r"3.937\times 10^{-2}"),
                     ("0.75", 3.778405e-2, r"3.778\times 10^{-2}")]:
    check(f"ZYMwave E8 {k0}", "s0a",
          rf"E8 k0 = {k0}: Z_YM_raw = [\d.e+-]+, CV = [\d.e+-]+%, Z_YM_wave = ([\d.e+-]+)", lit, val, tol=1e-3)
for k0, val, lit in [("0.35", 3.726283e-2, r"3.726\times 10^{-2}"),
                     ("0.55", 3.612199e-2, r"3.612\times 10^{-2}"),
                     ("0.75", 3.453484e-2, r"3.453\times 10^{-2}")]:
    check(f"ZYMwave Z3 {k0}", "s0a",
          rf"Z3 k0 = {k0}: Z_YM_raw = [\d.e+-]+, CV = [\d.e+-]+%, Z_YM_wave = ([\d.e+-]+)", lit, val, tol=1e-3)

# =============================================================================
# Stage 0a -- area law and kappa calibration (same log)
# =============================================================================
for rad, s_e8, s_z3, a_e8, a_z3 in [
    ("1.4", 5.485451, 5.918334, 2.227134e-1, 2.402888e-1),
    ("1.8", 9.410144, 9.665285, 2.311221e-1, 2.373886e-1),
    ("2.2", 1.238606e1, 1.468265e1, 2.036470e-1, 2.414066e-1),
    ("2.6", 1.874442e1, 2.108726e1, 2.206559e-1, 2.482353e-1),
]:
    check(f"area E8 R={rad}", "s0a", rf"R = {rad}: <S> = ([\d.e+-]+)", f"{s_e8:.3f}", s_e8, tol=1e-3)
    check(f"area Z3 R={rad}", "s0a", rf"Z3 R = {rad}: <S> = ([\d.e+-]+)", f"{s_z3:.3f}", s_z3, tol=1e-3)
    check(f"S/A E8 R={rad}", "s0a", rf"R = {rad}: .* S/\(4 pi R\^2\) = ([\d.e+-]+)", f"{a_e8:.5f}", a_e8, tol=1e-3)
    check(f"S/A Z3 R={rad}", "s0a", rf"Z3 R = {rad}: .* S/\(4 pi R\^2\) = ([\d.e+-]+)", f"{a_z3:.5f}", a_z3, tol=1e-3)
check("alpha_Dirac E8", "s0a", r"E8: alpha_Dirac = ([\d.e+-]+)", r"0.21729", 2.172931e-1, tol=1e-3)
check("alpha_Dirac Z3", "s0a", r"Z3: alpha_Dirac = ([\d.e+-]+)", r"0.24459", 2.445887e-1, tol=1e-3)
check("alpha_half eff", "s0a", r"alpha_1/2_raw = [\d.e+-]+, alpha_1/2_eff = ([\d.e+-]+)", r"0.057608", 5.760806e-2, tol=1e-3)
check("alpha_half Z3", "s0a", r"Z3: alpha_1/2_raw = ([\d.e+-]+)", r"0.06115", 6.114717e-2, tol=1e-3)
check("area ratio", "s0a", r"ratio alpha_1/2_eff\(E8\)/alpha_1/2_eff\(Z3\) = ([\d.e+-]+)", r"0.9421", 0.942121, tol=1e-3)
check("eta_1/2", "s0a", r"eta_1/2\^WD = .* = ([\d.e+-]+)", r"2.1384", 2.138384, tol=1e-3)
check("kappa_SM", "s0a", r"kappa_SM\^WD = 2 sqrt\(0.02694 .* = ([\d.e+-]+) l_P", r"4.874", 4.874031, tol=1e-3)
check("kappa_SM+C", "s0a", r"kappa_SM\^WD\+C .* = ([\d.e+-]+) l_P", r"4.726", 4.725559, tol=1e-3)

# =============================================================================
# Stage 0a -- 64-direction OLS and Lambda scan (paper5_stage0a_smoke_n64.log)
# =============================================================================
check("A2 OLS E8", "n64", r"E8: mean = \+1.174659e-1.*A_OLS = ([\d.e+-]+)", r"5.50\times 10^{-12}", 5.50e-12, tol=1e-2)
check("A4 OLS E8", "n64", r"E8: mean = \+1.174659e-1.*A_OLS = [\d.e+-]+ ([\d.e+-]+)", r"9.62\times 10^{-12}", 9.62e-12, tol=1e-2)
check("A6 OLS E8", "n64", r"E8: mean = \+1.174659e-1.*A_OLS = [\d.e+-]+ [\d.e+-]+ ([\d.e+-]+)", r"7.34\times 10^{-7}", 7.34e-7, tol=1e-2)
check("A2 OLS Z3", "n64", r"Z3: mean = \+1.149081e-1.*A_OLS = ([\d.e+-]+)", r"7.63\times 10^{-9}", 7.63e-9, tol=1e-2)
check("A4 OLS Z3", "n64", r"Z3: mean = \+1.149081e-1.*A_OLS = [\d.e+-]+ ([\d.e+-]+)", r"2.18\times 10^{-3}", 2.18e-3, tol=1e-2)
check("A6 OLS Z3", "n64", r"Z3: mean = \+1.149081e-1.*A_OLS = [\d.e+-]+ [\d.e+-]+ ([\d.e+-]+)", r"3.35\times 10^{-6}", 3.35e-6, tol=1e-2)
check("CV E8 L=0.8", "n64", r"E8: mean = \+9.894242e-2, CV = ([\d.e+-]+)%", r"5.102\times 10^{-4}", 5.102e-4, tol=1e-2)
check("CV Z3 L=0.8", "n64", r"Z3: mean = \+9.060076e-2, CV = ([\d.e+-]+)%", r"5.159\times 10^{-2}", 5.159e-2, tol=1e-2)
check("CV E8 L=1.2", "n64", r"E8: mean = \+1.174659e-1, CV = ([\d.e+-]+)%", r"7.276\times 10^{-5}", 7.276e-5, tol=1e-2)
check("CV Z3 L=1.2", "n64", r"Z3: mean = \+1.149081e-1, CV = ([\d.e+-]+)%", r"2.210\times 10^{-1}", 2.210e-1, tol=1e-2)
check("CV E8 L=1.5", "n64", r"E8: mean = \+1.093382e-1, CV = ([\d.e+-]+)%", r"5.840\times 10^{-6}", 5.840e-6, tol=1e-2)
check("CV Z3 L=1.5", "n64", r"Z3: mean = \+1.113966e-1, CV = ([\d.e+-]+)%", r"2.798\times 10^{-1}", 2.798e-1, tol=1e-2)
check("A_est E8 2", "n64", r"E8: mean = \+1.174659e-1.*A_est\(2,4,6\) = ([\d.e+-]+)", r"2.65\times 10^{-8}", 2.65e-8, tol=1e-2)
check("A_est E8 4", "n64", r"E8: mean = \+1.174659e-1.*A_est\(2,4,6\) = [\d.e+-]+ ([\d.e+-]+)", r"4.50\times 10^{-8}", 4.50e-8, tol=1e-2)
check("A_est E8 6", "n64", r"E8: mean = \+1.174659e-1.*A_est\(2,4,6\) = [\d.e+-]+ [\d.e+-]+ ([\d.e+-]+)", r"7.24\times 10^{-7}", 7.24e-7, tol=1e-2)

# =============================================================================
# Off-origin check and shifted-window comparison
# =============================================================================
check("Lambda=2.0 E8 CV", "off", r"E8: mean Z_YM = \+7.412532e-2, CV = ([\d.e+-]+)%", r"2.713\times 10^{-4}", 2.713e-4, tol=1e-2)
check("Lambda=2.0 Z3 CV", "off", r"Z3: mean Z_YM = \+9.011126e-2, CV = ([\d.e+-]+)%", r"3.487\times 10^{-1}", 3.487e-1, tol=1e-2)
check("Lambda=2.0 ratio", "off", r"CV ratio Z3/E8 at Lambda = 2\.0: ([\d.e+-]+)", r"1{,}286", 1.286e3, tol=1e-2)
check("Lambda=1.5 16-dir CV", "off", r"main scan gives CV\(E8\) = ([\d.e+-]+)% at Lambda = 1\.5", r"4.07\times 10^{-6}", 4.066e-6, tol=1e-2)
check("shifted E8", "off", r"E8: Z_YM_raw = [\d.e+-]+, window background = [\d.e+-]+, Z_YM_wave = [\d.e+-]+, CV = ([\d.e+-]+)%", r"0.3327", 3.327e-1, tol=1e-2)
check("shifted Z3", "off", r"Z3: Z_YM_raw = [\d.e+-]+, window background = [\d.e+-]+, Z_YM_wave = [\d.e+-]+, CV = ([\d.e+-]+)%", r"0.2086", 2.086e-1, tol=1e-2)

# =============================================================================
# Ergodicity / spatial self-average (paper5_stage0a_ergodicity.log)
# =============================================================================
check("erg E8 V", "erg", r"E8: V = (\d+), 4V", r"645", 645.0, tol=0)
check("erg Z3 V", "erg", r"Z3: V = (\d+), 4V", r"619", 619.0, tol=0)
check("erg div", "erg", r"E8: V = 645.*div = ([\d.e+-]+)", r"2.62\times 10^{-15}", 2.62e-15, tol=1e-2)
check("erg E8 single mean", "erg", r"E8 single-centre CV: mean ([\d.]+)%", r"0.1354", 0.1354, tol=1e-3)
check("erg E8 single min", "erg", r"E8 single-centre CV: mean [\d.]+%, min ([\d.]+)%", r"0.1284", 0.1284, tol=1e-3)
check("erg E8 single max", "erg", r"E8 single-centre CV: mean [\d.]+%, min [\d.]+%, max ([\d.]+)%", r"0.1439", 0.1439, tol=1e-3)
check("erg Z3 single mean", "erg", r"Z3 single-centre CV: mean ([\d.]+)%", r"0.1421", 0.1421, tol=1e-3)
check("erg m=2", "erg", r"m = 2: E8 CV\(Z_bar\) = ([\d.]+)%", r"0.1105", 0.1105, tol=1e-3)
check("erg m=4", "erg", r"m = 4: E8 CV\(Z_bar\) = ([\d.]+)%", r"0.0510", 0.0510, tol=1e-3)
check("erg m=8", "erg", r"m = 8: E8 CV\(Z_bar\) = ([\d.]+)%", r"0.0129", 0.0129, tol=1e-3)
check("erg m=8 Z3", "erg", r"m = 8: .*Z3 CV\(Z_bar\) = ([\d.]+)%", r"0.1418", 0.1418, tol=1e-3)
check("erg ratio", "erg", r"m = 8: .*ratio Z3/E8 = ([\d.]+)", r"11.0", 11.012, tol=1e-2)

# =============================================================================
# Induced gravity W2 scan (paper5_stage0b_smoke.log)
# =============================================================================
check("G1b flat", "s0b", r"flat limit: max \|H_W\[I\] - H_0\^\(Stage0a\)\| = ([\d.e+-]+)", r"1.14\times 10^{-16}", 1.144e-16, tol=1e-2)
check("G1b det", "s0b", r"TT unimodularity: max \|sqrt\(det g\) - 1\| = ([\d.e+-]+)", r"1.11\times 10^{-16}", 1.110e-16, tol=1e-2)
check("G2b-1", "s0b", r"random SU\(2\) frame covariance: max \|H_W - S\^dag H_0 S\| = ([\d.e+-]+)", r"1.35\times 10^{-15}", 1.351e-15, tol=1e-2)
check("G2b-2i", "s0b", r"linear Abelian rotation: max \|U_spin\^mid - S_u\^dag S_v\| = ([\d.e+-]+)", r"1.45\times 10^{-11}", 1.447e-11, tol=1e-2)
check("G2b-2ii plus", "s0b", r"S''\(\+omega\) = ([\d.e+-]+)", r"1.392\times 10^{-3}", 1.391747e-3, tol=1e-2)
check("G2b-2ii ratio", "s0b", r"S''\(-omega\) = [\d.e+-]+, ratio = ([\d.e+-]+)", r"2.07\times 10^{-3}", 2.071e-3, tol=1e-2)
check("G3b 1e-3", "s0b", r"eps = 1.0e-3: .*rel = ([\d.e+-]+)", r"6.27\times 10^{-8}", 6.271e-8, tol=1e-2)
check("G3b 5e-4", "s0b", r"eps = 5.0e-4: .*rel = ([\d.e+-]+)", r"1.24\times 10^{-5}", 1.244e-5, tol=1e-2)
check("G2b-3", "s0b", r"connection antisymmetry: max \|omega_iab \+ omega_iba\| = ([\d.e+-]+)", r"2.34\times 10^{-11}", 2.341e-11, tol=1e-2)
check("G2b-4", "s0b", r"packed cos\+i sin vs separate phases: .* rel = ([\d.e+-]+)", r"4.85\times 10^{-15}", 4.846e-15, tol=1e-2)
E8ZG = r"Z_grav_wave 0\.35 = ([\d.e+-]+) \(CV ([\d.e+-]+)%\), 0\.55 = ([\d.e+-]+) \(CV ([\d.e+-]+)%\), 0\.75 = ([\d.e+-]+) \(CV ([\d.e+-]+)%\)"
for idx, k0, lit in [(1, "0.35", r"1.929\times 10^{-2}"), (3, "0.55", r"1.884\times 10^{-2}"), (5, "0.75", r"1.832\times 10^{-2}")]:
    check(f"Zgrav E8 {k0}", "s0b", E8ZG, lit, [1.929374e-2, 1.883902e-2, 1.832128e-2][idx // 2], tol=1e-3, group=idx)
for idx, k0, lit, cv in [(2, "0.35", r"0.47\%", 4.718e-1), (4, "0.55", r"0.73\%", 7.337e-1), (6, "0.75", r"0.51\%", 5.134e-1)]:
    check(f"Zgrav CV {k0}", "s0b", E8ZG, lit, cv, tol=3e-2, group=idx)
Z3ZG = r"Z3: Z_grav_wave 0\.35 = ([\d.e+-]+) \(CV ([\d.e+-]+)%\), 0\.55 = ([\d.e+-]+) \(CV ([\d.e+-]+)%\), 0\.75 = ([\d.e+-]+) \(CV ([\d.e+-]+)%\)"
for idx, k0, lit, val in [(1, "0.35", r"1.055\times 10^{-1}", 1.054763e-1),
                          (3, "0.55", r"5.187\times 10^{-2}", 5.187232e-2),
                          (5, "0.75", r"3.045\times 10^{-2}", 3.045356e-2),
                          (4, "0.55 CV", r"37.2\%", 3.724e1)]:
    check(f"Z3 Zgrav {k0}", "s0b", Z3ZG, lit, val, tol=1e-3 if idx != 4 else 3e-2, group=idx)
check("CV ratio W2", "s0b", r"CV ratio Z3/E8 at k0=0\.55: ([\d.e+-]+)", r"50.8\times", 5.076e1, tol=1e-3)
check("G4b orbit", "s0b", r"E8 I_h orbit of Z_grav: max relative deviation = ([\d.e+-]+)", r"2.59\times 10^{-5}", 2.594e-5, tol=1e-2)
check("G4b Z3 orbit", "s0b", r"Z3 under the same I_h rotations: max relative deviation = ([\d.e+-]+)", r"24.2\%", 2.423e-1, tol=1e-2)
check("eta_diff 0.35", "s0b", r"eta_diff\(div0\) = ([\d.e+-]+) / [\d.e+-]+ / [\d.e+-]+", r"807 / 154 / 55.8", 8.068e2, tol=1e-2)
check("eta_diff 0.55", "s0b", r"eta_diff\(div0\) = [\d.e+-]+ / ([\d.e+-]+)", r"807 / 154 / 55.8", 1.539e2, tol=1e-2)
check("eta_diff 0.75", "s0b", r"eta_diff\(div0\) = [\d.e+-]+ / [\d.e+-]+ / ([\d.e+-]+)", r"807 / 154 / 55.8", 5.579e1, tol=1e-2)
check("ratio Zgrav/ZYM", "s0b", r"Z_grav/\(Lam\^2 Z_YM\) = ([\d.e+-]+)", r"0.3323", 0.3323, tol=1e-2)

# =============================================================================
# Unified W4 scale scan (paper5_stage0b_v1_2_diag.log)
# =============================================================================
check("W4 N_h", "v12", r"N_h\(0\.55\) \(W4\) = ([\d.e+-]+)", r"0.6471", 6.470757e-1, tol=1e-3)
check("W4 sum VW2", "v12", r"sum V W4\^2 = ([\d.e+-]+)", r"8.556", 8.556372, tol=1e-3)
check("W4 I_TF", "v12", r"I_TF\(div0\) = ([\d.e+-]+)", r"32.22", 3.221674e1, tol=1e-3)
check("W4 d2V", "v12", r"d2V\(div0\) = ([+-][\d.e+-]+)", r"-7.26\times 10^{-2}", -7.264e-2, tol=1e-2)
W4 = [
    ("0.70", -4.39720e-3, r"-4.397\times 10^{-3}"),
    ("0.90", 3.59625e-3, r"3.596\times 10^{-3}"),
    ("1.00", 8.34883e-3, r"8.349\times 10^{-3}"),
    ("1.20", 1.86119e-2, r"1.861\times 10^{-2}"),
    ("1.50", 3.19496e-2, r"3.195\times 10^{-2}"),
    ("2.00", 4.01378e-2, r"4.014\times 10^{-2}"),
]
for lam, val, lit in W4:
    check(f"W4 Zgrav L={lam}", "v12", rf"Lam={lam} Z_grav=([+-][\d.e+-]+)", lit, val, tol=1e-3)
check("W4 resid 1.20", "v12", r"Lam=1\.20 Z_grav=.*\n\[v11\] E8:\s+resid_d=\+([\d.e+-]+)", r"1.572", 1.57176, tol=1e-3)
check("W4 resid_loc 1.20", "v12", r"Lam=1\.20 Z_grav=.*\n\[v11\] E8:\s+resid_d=\+[\d.e+-]+ resid_loc=\+([\d.e+-]+)", r"8.337\times 10^{-1}", 8.33670e-1, tol=1e-3)
check("W4 eta 1.20", "v12", r"Lam=1\.20 Z_grav=.*\n\[v11\] E8:.*eta_d=([\d.e+-]+)", r"130.5", 1.3051e2, tol=1e-3)
check("W4 eta_loc 1.20", "v12", r"Lam=1\.20 Z_grav=.*\n\[v11\] E8:.*eta_loc=([\d.e+-]+)", r"69.2", 6.9223e1, tol=1e-3)
check("W4 resid 1.50", "v12", r"Lam=1\.50 Z_grav=.*\n\[v11\] E8:\s+resid_d=\+([\d.e+-]+)", r"4.052\times 10^{-1}", 4.05159e-1, tol=1e-3)

# =============================================================================
# Derived ratios quoted in the abstract and conclusions
# =============================================================================
a4_e8 = grep("n64", r"E8: mean = \+1.174659e-1.*A_OLS = [\d.e+-]+ ([\d.e+-]+)")
a4_z3 = grep("n64", r"Z3: mean = \+1.149081e-1.*A_OLS = [\d.e+-]+ ([\d.e+-]+)")
if a4_e8 and a4_z3:
    check_derived("OLS A4 suppression", a4_z3 / a4_e8, 2.27e8, r"2.27\times 10^8\times", tol=0.02)
cv_e8 = grep("n64", r"E8: mean = \+1.174659e-1, CV = ([\d.e+-]+)%")
cv_z3 = grep("n64", r"Z3: mean = \+1.149081e-1, CV = ([\d.e+-]+)%")
if cv_e8 and cv_z3:
    check_derived("CV ratio L=1.2", cv_z3 / cv_e8, 3.037e3, r"3{,}037\times", tol=0.01)
    check_derived("W2 CV ratio", 37.24 / 0.7337, 50.8, r"50.8\times", tol=0.01)
cvz_08 = grep("n64", r"Z3: mean = \+9.060076e-2, CV = ([\d.e+-]+)%")
cve_08 = grep("n64", r"E8: mean = \+9.894242e-2, CV = ([\d.e+-]+)%")
if cvz_08 and cve_08:
    check_derived("CV ratio L=0.8", cvz_08 / cve_08, 101.0, r"101\times", tol=0.02)
check_derived("collapse factor", 0.1439 / 0.0129, 11.2, r"11.2\times", tol=0.02)
check_derived("m^-1.16 fit", math.log(0.1439 / 0.0129) / math.log(8.0), 1.16, r"m^{-1.16}", tol=0.02)
check_derived("eta Z3", 6.114717e-2 / 2.827e-2, 2.163, r"2.163", tol=2e-3)
check_derived("Z3 a6 slope", (3.453484e-2 - 3.726283e-2) / (0.5625 - 0.1225), -0.0062, r"-0.0062", tol=0.03)

# =============================================================================
# Report
# =============================================================================
print(f"checked {_checked} quantities against {len(LOGS)} archived logs")
if _failures:
    print(f"\nFAIL: {len(_failures)} problem(s)")
    for kind, label, got, claimed in _failures:
        if kind == "manuscript literal":
            print(f"  [{kind}] {label}: missing literal {got!r}")
        elif kind == "log regex miss":
            print(f"  [{kind}] {label}: matches={got} expected>={claimed}")
        else:
            print(f"  [{kind}] {label}: log={got!r} paper={claimed!r}")
    sys.exit(1)
print("PASS: every checked number in paper/paper_5.tex traces to an archived log")
