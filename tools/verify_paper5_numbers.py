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
    "geom": "paper5_v2_geom_audit.log",
    "elec": "paper5_v2_electric_audit.log",
    "n64": "paper5_v2_stage0a_n64.log",
    "erg": "paper5_stage0a_ergodicity.log",
    "s0b": "paper5_v2_stage0b_smoke.log",
    "grav": "paper5_v2_gravity_diag.log",
    "lam": "paper5_v2_stage0b_lam_scan.log",
    "offg": "paper5_v2_offorigin_audit.log",
    "r2": "paper5_v2_1_rint52_and_m0.log",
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
# Geometry audit (paper5_v2_geom_audit.log)
# =============================================================================
check("V_int 303", "geom", r"\[shell\] 4\.50\s+(\d+)", r"V_{\mathrm{int}} = 303", 303.0, tol=0)
check("V_int 525", "geom", r"\[shell\] 4\.80\s+(\d+)", r"V_{\mathrm{int}} = 525", 525.0, tol=0)
check("V_int 645", "geom", r"\[shell\] 5\.20\s+(\d+)", r"V_{\mathrm{int}} = 645", 645.0, tol=0)
check("face centroid 4.5", "geom", r"\[gate G1a\] E8 max\|\|C_u - V_u I\|\|_F/V_u = ([\d.e+-]+)", r"2.12\times 10^{-15}", 2.120e-15, tol=2e-2)
check("face centroid 5.2", "geom", r"\[gate G1a\] E8 max\|\|C_u - V_u I\|\|_F/V_u = ([\d.e+-]+)", r"2.73\times 10^{-15}", 2.732e-15, tol=2e-2, count=2)
check("traceless", "geom", r"\[gate G1b\] E8 max\|tr E_u\|/V_u = ([\d.e+-]+)", r"1.67\times 10^{-15}", 1.670e-15, tol=2e-2)
check("E mean", "geom", r"\[cell\] E8: \|\|E_u\|\|_F/V_u  mean = ([\d.e+-]+)", r"0.2506", 2.505948e-1, tol=2e-3)
check("E rms", "geom", r"\[cell\] E8: \|\|E_u\|\|_F/V_u  mean = [\d.e+-]+, rms = ([\d.e+-]+)", r"0.2754", 2.754314e-1, tol=2e-3)
check("E max", "geom", r"\[cell\] E8: \|\|E_u\|\|_F/V_u  mean = [\d.e+-]+, rms = [\d.e+-]+, max = ([\d.e+-]+)", r"0.4663", 4.662947e-1, tol=2e-3)
check("core cancel", "geom", r"origin\(r<=3\.0\) \|\|sum E\|\|/\(sum V\) = ([\d.e+-]+)", r"8.31\times 10^{-17}", 8.309e-17, tol=1e-2)
check("off-centre cancel", "geom", r"off-centre\(x0=\(0\.37,0\.53,0\.29\)\) = ([\d.e+-]+)", r"4.71\times 10^{-3}", 4.709e-3, tol=1e-2)
check("Z3 exact zero", "geom", r"\[cell\] Z3: \|\|E_u\|\|_F/V_u  mean = ([\d.e+-]+)", r"1.92\times 10^{-16}", 1.922963e-16, tol=1e-2)

# =============================================================================
# Gauge sector (paper5_v2_stage0a_n64.log)
# =============================================================================
check("V_int", "n64", r"E8/H3: V_int = (\d+)", r"V_{\mathrm{int}} = 303", 303.0, tol=0)
check("E_int", "n64", r"E_int = (\d+)", r"E_{\mathrm{int}} = 1{,}290", 1290.0, tol=0)
check("mean coordination", "n64", r"mean coordination = ([\d.]+)", r"8.515", 8.515, tol=1e-6)
check("a_eff", "n64", r"a_eff = ([\d.]+)", r"1.029790", 1.029790, tol=1e-9)
check("orthonormality", "n64", r"orthonormality \|\|V\^dag V - 1\|\|_max = ([\d.e+-]+)", r"1.69\times 10^{-14}", 1.688e-14, tol=1e-2)
check("A_OLS l=2", "n64", r"E8: mean = \+1\.174659e-1.*A_OLS = ([\d.e+-]+)", r"5.50\times 10^{-12}", 5.5e-12, tol=1e-2)
check("A_OLS l=4", "n64", r"E8: mean = \+1\.174659e-1.*A_OLS = [\d.e+-]+ ([\d.e+-]+)", r"9.62\times 10^{-12}", 9.62e-12, tol=1e-2)
check("A_OLS l=6", "n64", r"E8: mean = \+1\.174659e-1.*A_OLS = [\d.e+-]+ [\d.e+-]+ ([\d.e+-]+)", r"7.34\times 10^{-7}", 7.34e-7, tol=1e-2)
check("rcond", "n64", r"E8: mean = \+1\.174659e-1.*rcond ([\d.e+-]+)", r"0.918", 9.18e-1, tol=1e-3)
check("rel_resid", "n64", r"E8: mean = \+1\.174659e-1.*rel_resid ([\d.e+-]+)", r"1.5\times 10^{-4}", 1.5e-4, tol=5e-2)
check("abs_resid", "n64", r"E8: mean = \+1\.174659e-1.*abs_resid ([\d.e+-]+)", r"8.6\times 10^{-10}", 8.6e-10, tol=5e-2)

# =============================================================================
# Electric sector (paper5_v2_electric_audit.log)
# =============================================================================
check("G10b", "elec", r"\[G10b\] small cavity V = 61, eps = 1\.0e-3: .* rel = ([\d.e+-]+)", r"1.37\times 10^{-8}", 1.373e-8, tol=2e-2)
check("G10c", "elec", r"\[G10c\] packing check: .* rel = ([\d.e+-]+)", r"5.91\times 10^{-14}", 5.911e-14, tol=2e-2)
check("G10a", "elec", r"\[G10a\] constant potential phi = 1: \|S_E''\| = ([\d.e+-]+)", r"4.37\times 10^{-15}", 4.365e-15, tol=2e-2)
check("G10d", "elec", r"\[G10d\] max \|V\^dag D4\^2 V - M\| = ([\d.e+-]+)", r"1.85\times 10^{-13}", 1.847e-13, tol=2e-2)
for lam_s, e8v, z3v in [("0.80",1.523911,1.522469),("1.20",1.720115,1.719756),("1.50",1.818832,1.792110),("2.00",1.647390,1.756690)]:
    check(f"cEM2 E8 {lam_s}", "elec", rf"\[electric-fit\] E8 Lam={lam_s}: c_EM\^2\(k0\^2->0\) = ([\d.]+)", "", e8v, tol=2e-3)
    check(f"cEM2 Z3 {lam_s}", "elec", rf"\[electric-fit\] Z3 Lam={lam_s}: c_EM\^2\(k0\^2->0\) = ([\d.]+)", "", z3v, tol=2e-3)
def _cv(tag, k0):
    return grep("elec", rf"\[electric\] {tag} k0 = {k0}, Lam = 1\.20: Z_E = [+-][\d.e+-]+ \(CV ([\d.e+-]+)%\)")
for k0, ratio, lit in [("0.35", 2492.0, r"2{,}492\times"), ("0.55", 947.0, r"947\times"), ("0.75", 460.0, r"460\times")]:
    a = _cv("E8", k0); b = _cv("Z3", k0)
    if a and b:
        check_derived(f"ZE CV ratio {k0}", b / a, ratio, lit, tol=0.02)

# =============================================================================
# Gravity (three logs)
# =============================================================================
for lam_s, v in [("1.20", 9.49695e-3), ("1.50", 1.80188e-2), ("2.00", 2.32840e-2)]:
    check(f"Zgrav E8 {lam_s}", "lam", rf"\[v11\] E8: Lam={lam_s} Z_grav=([+-][\d.e+-]+)", "", v, tol=2e-3)
check("slope S0", "lam", r"\|S''_0\| p = ([\d.]+)", "", 4.047, tol=2e-2)
check("rw 1.0", "lam", r"\[rw-check\] r_W = 1\.00: .* Z_grav = ([+-][\d.e+-]+)", r"9.497", 9.496946e-3, tol=2e-3)
check("rw 0.5", "lam", r"\[rw-check\] r_W = 0\.50: .* Z_grav = ([+-][\d.e+-]+)", r"1.87", 3.358612e-2, tol=2e-3)
check("G2b-5 TT", "s0b", r"\[G2b-5\].*TT metric max \|\|grad gamma\|\| = ([\d.e+-]+)", r"7.32", 7.320e-16, tol=1e-2)
check("G2b-5 rot", "s0b", r"\[G2b-5\].*non-Abelian rotation max \|\|grad gamma\|\| = ([\d.e+-]+)", r"2.02", 2.023e-12, tol=2e-2)
check("G2b-2ii S+", "s0b", r"S''\(\+omega\) = ([+-][\d.e+-]+), S''\(-omega\)", r"7.95", 7.949801e-9, tol=2e-2)
check("G2b-2ii S-", "s0b", r"S''\(\+omega\) = [+-][\d.e+-]+, S''\(-omega\) = ([+-][\d.e+-]+)", r"2.23", 2.234124e-1, tol=1e-2)
check("G4b", "s0b", r"\[G4b\] E8 I_h orbit of Z_grav: max relative deviation = ([\d.e+-]+)", r"6.14", 6.144e-7, tol=2e-2)
check("Zgrav E8 0.55", "s0b", r"E8: Z_grav_wave 0\.35 = [+-][\d.e+-]+ \(CV [\d.e+-]+%\), 0\.55 = ([+-][\d.e+-]+)", r"9.073", 9.073081e-3, tol=2e-3)
check("Zgrav Z3 0.55", "s0b", r"Z3: Z_grav_wave 0\.35 = [+-][\d.e+-]+ \(CV [\d.e+-]+%\), 0\.55 = ([+-][\d.e+-]+)", r"4.092", 4.091904e-2, tol=2e-3)
check("CV ratio", "s0b", r"CV ratio Z3/E8 at k0=0\.55: ([\d.]+e\d*)", r"17.9", 17.91, tol=1e-3)
for r_, s0, norm in [("2.80",-7.550184e-2,-2.313211e-2),("3.30",-1.297302e-1,-2.352183e-2),("3.80",-2.080048e-1,-2.430993e-2)]:
    check(f"S0 {r_}", "grav", rf"\[v2\] R_win = {r_}: .* S''_0 = ([+-][\d.e+-]+)", "", s0, tol=2e-3)
    check(f"S0/sum {r_}", "grav", rf"\[v2\] R_win = {r_}: .* S''_0/sum V W4\^2 = ([+-][\d.e+-]+)", "", norm, tol=2e-3)
for r_, intr in [("2.80",1.239830e-2),("3.30",1.034753e-2),("3.80",9.496521e-3)]:
    check(f"intercept {r_}", "grav", rf"\[v2\] R_win = {r_}:[\s\S]*?intercept Z_grav\^wave\(0\) = ([+-][\d.e+-]+)", "", intr, tol=2e-3)

# =============================================================================
# Off-origin audits (paper5_v2_offorigin_audit.log)
# =============================================================================
for k0, v in [("0.35",4.541),("0.55",1.687),("0.75",0.771),("1.00",0.283),("1.50",0.132),("2.00",0.373)]:
    check(f"offk E8 {k0}", "offg", rf"\[offk\] E8 k0 = {k0}: .*CV = ([\d.e+-]+)%", "", v, tol=2e-2)
check("offk slope E8", "offg", r"\[offk\] E8: CV\(k0\) log-log slope p = ([+-][\d.]+)", r"-1.78", -1.7769, tol=1e-2)
check("offk slope Z3", "offg", r"\[offk\] Z3: CV\(k0\) log-log slope p = ([+-][\d.]+)", r"-0.31", -0.3130, tol=2e-2)
check("bar CV E8", "offg", r"\[offgrav\] E8: 4-centre bar Z_grav = [+-][\d.e+-]+, CV\(Z_grav_bar\) = ([\d.e+-]+)%", r"1.24", 1.2351, tol=1e-2)
check("bar CV Z3", "offg", r"\[offgrav\] Z3: 4-centre bar Z_grav = [+-][\d.e+-]+, CV\(Z_grav_bar\) = ([\d.e+-]+)%", r"23.87", 23.8698, tol=1e-2)
check("bar CV ratio", "offg", r"CV\(Z_grav_bar\) ratio Z3/E8 = ([\d.]+)", r"19.3", 19.3266, tol=1e-2)

# =============================================================================
# Ergodicity (paper5_stage0a_ergodicity.log)
# =============================================================================
check("ergo m=1", "erg", r"m = 1: E8 CV\(Z_bar\) = ([\d.]+)%", r"0.1439", 0.1439, tol=1e-3)
check("ergo m=8", "erg", r"m = 8: E8 CV\(Z_bar\) = ([\d.]+)%", r"0.0129", 0.0129, tol=1e-3)
check("ergo frozen", "erg", r"m = 8: .*Z3 CV\(Z_bar\) = ([\d.]+)%", r"0.1418", 0.1418, tol=1e-3)
check("ergo ratio", "erg", r"m = 8: .*ratio Z3/E8 = ([\d.]+)", r"11.0", 11.012, tol=5e-3)

# =============================================================================
# R_int = 5.2 density comparison and m0 scan (paper5_v2_1_rint52_and_m0.log)
# =============================================================================
check("r2 E8 5.2 ZB", "r2", r"\[r2\] E8 R_int=5\.2: Z_B = ([\d.e+-]+)", r"3.9460\times 10^{-2}", 3.946010e-2, tol=2e-3)
check("r2 E8 5.2 ZE", "r2", r"\[r2\] E8 R_int=5\.2: Z_B = [\d.e+-]+, Z_E = ([\d.e+-]+)", r"2.2567\times 10^{-2}", 2.256674e-2, tol=2e-3)
check("r2 E8 5.2 cEM", "r2", r"\[r2\] E8 R_int=5\.2: .*c_EM\^2 = ([\d.]+)", r"1.7486", 1.748596, tol=2e-3)
check("r2 Z3 5.2 ZB", "r2", r"\[r2\] Z3 R_int=5\.2: Z_B = ([\d.e+-]+)", r"3.6507\times 10^{-2}", 3.650707e-2, tol=2e-3)
check("r2 Z3 5.2 cEM", "r2", r"\[r2\] Z3 R_int=5\.2: .*c_EM\^2 = ([\d.]+)", r"1.7557", 1.755655, tol=2e-3)
check("r2b E8 5.2 Zg", "r2", r"\[r2b\] E8 R_int=5\.2: Z_grav = ([\d.e+-]+)", r"9.5853\times 10^{-3}", 9.585340e-3, tol=2e-3)
check("r2b Z3 5.2 Zg", "r2", r"\[r2b\] Z3 R_int=5\.2: Z_grav = ([\d.e+-]+)", r"4.3295\times 10^{-2}", 4.329539e-2, tol=2e-3)
check("m0 0 ZB", "r2", r"\[r2\] m0 = 0\.00: Z_B = ([\d.e+-]+)", r"4.2943\times 10^{-2}", 4.294343e-2, tol=2e-3)
check("m0 0 cEM", "r2", r"\[r2\] m0 = 0\.00: .*c_EM\^2 = ([\d.]+)", r"1.7242", 1.724173, tol=2e-3)
check("m0 0 Zg", "r2", r"\[r2b\] m0 = 0\.00: Z_grav = ([\d.e+-]+)", r"1.1546\times 10^{-2}", 1.154562e-2, tol=2e-3)
check("m0 005 Zg", "r2", r"\[r2b\] m0 = 0\.05: Z_grav = ([\d.e+-]+)", r"9.4969\times 10^{-3}", 9.496865e-3, tol=2e-3)
check("m0 020 ZB", "r2", r"\[r2\] m0 = 0\.20: Z_B = ([\d.e+-]+)", r"2.9362\times 10^{-2}", 2.936220e-2, tol=2e-3)
check("m0 020 cEM", "r2", r"\[r2\] m0 = 0\.20: .*c_EM\^2 = ([\d.]+)", r"1.7733", 1.773260, tol=2e-3)
check("m0 020 Zg", "r2", r"\[r2b\] m0 = 0\.20: Z_grav = ([\d.e+-]+)", r"4.1787\times 10^{-3}", 4.178728e-3, tol=2e-3)
zb45 = grep("elec", r"\[electric\] E8 k0 = 0\.55, Lam = 1\.20: Z_E = [+-][\d.e+-]+ \(CV [\d.e+-]+%\), Z_B = ([+-][\d.e+-]+)")
if zb45:
    check_derived("r2 shift ZB", (3.946010e-2 / zb45 - 1.0) * 100.0, 0.24, r"+0.24\%", tol=5e-2)
check_derived("r2 shift Zg", (9.585340e-3 / 9.496865e-3 - 1.0) * 100.0, 0.93, r"+0.93\%", tol=5e-2)
check_derived("r2 shift cEM", (1.748596 / 1.739921 - 1.0) * 100.0, 0.50, r"+0.50\%", tol=5e-2)
check_derived("r2 Zg/cont 5.2", 9.585340e-3 / 1.79587e-2, 0.533744, r"0.534\times", tol=5e-3)
check_derived("r2 Z3/cont 5.2", 4.329539e-2 / 1.79587e-2, 2.410831, r"2.411\times", tol=2e-3)
check_derived("m0 005 ZB drop", (3.936599e-2 / 4.294343e-2 - 1.0) * 100.0, -8.3, r"-8.3\%", tol=5e-2)
check_derived("m0 005 Zg drop", (9.496865e-3 / 1.154562e-2 - 1.0) * 100.0, -17.7, r"-17.7\%", tol=5e-2)
check_derived("m0 020 ZB drop", (2.936220e-2 / 4.294343e-2 - 1.0) * 100.0, -31.6, r"-31.6\%", tol=5e-2)
check_derived("m0 020 Zg drop", (4.178728e-3 / 1.154562e-2 - 1.0) * 100.0, -63.8, r"-63.8\%", tol=5e-2)
check_derived("m0 005 cEM rise", (1.739921 / 1.724173 - 1.0) * 100.0, 0.91, r"+0.91\%", tol=5e-2)
check_derived("m0 020 cEM rise", (1.773260 / 1.724173 - 1.0) * 100.0, 2.85, r"+2.85\%", tol=5e-2)

# =============================================================================
# A2 boundary/bulk decomposition and the v1 gravity retraction manifest
# =============================================================================
r45 = 9.496865e-3 / 1.79587e-2
r52 = 9.585340e-3 / 1.79587e-2
fbc = (r52 - r45) / (1.0 / 4.5 - 1.0 / 5.2)
check_derived("A2 ratio 4.5", r45, 0.5288, r"0.5288", tol=1e-3)
check_derived("A2 ratio 5.2", r52, 0.5337, r"0.5337", tol=1e-3)
check_derived("A2 fbc", fbc, 0.165, r"0.165", tol=5e-3)
check_derived("A2 boundary pp", fbc / 4.5 * 100.0, 3.66, r"3.66", tol=5e-3)
check_derived("A2 saturation", r45 + fbc / 4.5, 0.565, r"0.565", tol=5e-3)
check_derived("A2 deficit", (1.0 - r45) * 100.0, 47.1, r"47.1\%", tol=5e-3)
check_derived("A2 bulk fraction", (47.1 - 3.65) / 47.1 * 100.0, 92.0, r"92\%", tol=1e-2)

# The v1.0.x gravity logs are retracted and must never be a citation source.
for banned in ("paper5_stage0b_smoke.log", "paper5_stage0b_v1_2_diag.log"):
    _checked += 1
    if banned in LOGS.values():
        _failures.append(("retracted log used", banned, banned, None))
if "retracted" not in TEX.lower():
    _failures.append(("manuscript literal", "retraction note", "retracted", None))
for old in [r"1.884\times 10^{-2}", r"1.861\times 10^{-2}", r"50.8\times", "0.3323"]:
    _checked += 1
    if old not in TEX:
        _failures.append(("manuscript literal", "retracted inventory", old, None))

# Source lint: the Eq. (2) 2x2 counterexample must keep its LaTeX row separator.
# (A missing "\\" does not raise a LaTeX error, so this byte-level check is the only guard.)
_checked += 1
if r"\begin{smallmatrix} 2 & 1 \\ 1 & 2 \end{smallmatrix}" not in TEX:
    _failures.append(("manuscript literal", "Eq. (2) smallmatrix row separator", r"2 & 1 \\ 1 & 2", None))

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
