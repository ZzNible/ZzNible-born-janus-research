#!/usr/bin/env python3
"""The Janus expansion law against the supernova and BAO data of 2022-2026 (pass of 2026-12-15, third part).

Model.  Petit's exact solution for our sheet (D'Agostini & Petit 2018; the same law in Petit, Margnat & Zejli
2024 and in the manuscript of April 2025): a = alpha^2 ch^2 u, k = -1, a^2 a'' = const > 0.  It is a
Lambda = 0 dust Friedmann model with Omega_eff = 2 q0 < 0, hence

    d_L H0/c = z + z^2 (1 - q0) / (1 + q0 z + sqrt(1 + 2 q0 z))      (Mattig, Terrell's form; Petit's eq.)
    H(z)/H0  = (1 + z) sqrt(1 + 2 q0 z),       adot(z)/adot0 = sqrt(1 + 2 q0 z),
    q(z)     = q0 (1 + z) / (1 + 2 q0 z)        (always < 0, more negative in the past, z < -1/(2 q0)).

The whole Lambda = 0 dust family (any q0) is fitted; "Janus" is the part q0 <= 0.  Competitors: flat LCDM
(one shape parameter Omega_m, radiation 9.1e-5 included) and the empty Milne model (q0 = 0).

Data (read from local clones, not copied into this repository):
  github.com/CobayaSampler/sn_data  (JLA, Pantheon+, DES-SN5YR, DES-Dovekie, Union3), commit 61d9643
  github.com/CobayaSampler/bao_data (DESI DR2 BAO), commit bb0c1c9
Likelihood conventions follow the Cobaya SN and BAO likelihoods (distance offsets and c/(H0 r_d) profiled).

Checks
V1  Terrell form = direct integration of the k = -1 dust model, |rel. diff| < 1e-7.
V2  Published flat-LCDM fits reproduced: Pantheon+ 0.334 +- 0.018, DES-SN5YR 0.352 +- 0.017, Union3
    0.356 +0.028 -0.026, JLA 0.295 +- 0.034, DESI DR2 BAO 0.2975 +- 0.0086 and h r_d = 101.54 +- 0.73.
V3  JLA: the Lambda = 0 fit is compatible with Petit's q0 = -0.087 +- 0.015.
S1  Every SN set: chi^2 of the best Janus solution, of Petit's q0, of Milne and of flat LCDM.
B1  DESI DR2 BAO (free r_d), with and without Lyman-alpha, and the Alcock-Paczynski ratio D_M/D_H alone.
J1  SN + BAO together.
K1  Model-independent kinematics: adot(z) proportional to 1/[(1+z) D_H/r_d]; adot(2.33)/adot(0.934).

Usage: python3 janus_cosmology_modern_data.py --sn PATH/sn_data --bao PATH/bao_data
Needs: numpy, scipy.  About 2 minutes.
"""
import argparse
import json
import pathlib
import time

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import minimize, minimize_scalar

OMR = 9.1e-5
C_KMS = 299792.458
Q_PETIT = -0.087
OUT = {"checks": {}}
ZG = np.linspace(0, 2.6, 26001)


def ok(label, cond, msg=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {label} {msg}")
    OUT["checks"][label] = bool(cond)
    assert cond, label


# ------------------------------------------------------------------ theory (distances in units of c/H0)
def janus_dl(z, q0):
    z = np.asarray(z, float)
    s = 1 + 2*q0*z
    out = np.full_like(z, np.nan)
    m = s >= 0
    out[m] = z[m] + z[m]**2*(1 - q0)/(1 + q0*z[m] + np.sqrt(s[m]))
    return out


def janus_E(z, q0):
    s = 1 + 2*q0*np.asarray(z, float)
    return np.where(s >= 0, (1 + z)*np.sqrt(np.clip(s, 0, None)), np.nan)


def lcdm_E(z, Om):
    return np.sqrt(Om*(1 + z)**3 + OMR*(1 + z)**4 + (1 - Om - OMR))


def lcdm_DM(z, Om):
    chi = cumulative_trapezoid(1/lcdm_E(ZG, Om), ZG, initial=0.0)
    return np.interp(z, ZG, chi)


def check_V1():
    worst = 0.0
    for q0 in (-0.2, -0.087, 0.0, 0.3):
        zz = np.linspace(0, 2.3, 23001)
        chi = cumulative_trapezoid(1/janus_E(zz, q0), zz, initial=0.0)
        Ok = 1 - 2*q0
        DM = (np.sinh(np.sqrt(Ok)*chi)/np.sqrt(Ok) if Ok > 0 else
              np.sin(np.sqrt(-Ok)*chi)/np.sqrt(-Ok) if Ok < 0 else chi)
        worst = max(worst, np.max(np.abs((1 + zz[1:])*DM[1:]/janus_dl(zz[1:], q0) - 1)))
    OUT["V1_max_rel_diff"] = worst
    ok("V1 Terrell form", worst < 1e-7, f"(max rel. diff {worst:.1e})")


# ------------------------------------------------------------------ data
def read_cols(path, cols, sep=None):
    with open(path) as f:
        names = [c.strip().lower() for c in f.readline().lstrip("#").strip().split(sep)]
        rows = [l.split(sep) for l in f if l.strip()]
    idx = [names.index(c) for c in cols]
    return {c: np.array([float(r[i]) for r in rows]) for c, i in zip(cols, idx)}


def read_cov(path):
    a = np.loadtxt(path)
    n = int(a[0])
    return a[1:].reshape(n, n)


def load_sn(root):
    sn = {}
    p = read_cols(f"{root}/PantheonPlus/Pantheon+SH0ES.dat", ["m_b_corr", "zhd", "zhel"])
    cov = read_cov(f"{root}/PantheonPlus/Pantheon+SH0ES_STAT+SYS.cov")
    m = p["zhd"] > 0.01
    sn["Pantheon+"] = dict(z=p["zhd"][m], zhel=p["zhel"][m], mag=p["m_b_corr"][m], cov=cov[np.ix_(m, m)])
    d = read_cols(f"{root}/DESY5/DES-SN5YR_HD.csv", ["zhd", "zhel", "mu", "muerr_final"], sep=",")
    cov = read_cov(f"{root}/DESY5/covsys_000.txt")
    cov[np.diag_indices_from(cov)] += d["muerr_final"]**2
    sn["DES-SN5YR"] = dict(z=d["zhd"], zhel=d["zhel"], mag=d["mu"], cov=cov)
    d = read_cols(f"{root}/DES-Dovekie/DES-Dovekie_HD.csv", ["zhd", "zhel", "mu"], sep=",")
    zf = np.load(f"{root}/DES-Dovekie/covtot_inv_000.npz")
    n = int(zf[zf.files[0]][0])
    ic = np.zeros((n, n))
    ic[np.triu_indices(n)] = zf[zf.files[1]]
    il = np.tril_indices(n, -1)
    ic[il] = ic.T[il]
    sn["DES-Dovekie"] = dict(z=d["zhd"], zhel=d["zhel"], mag=d["mu"], icov=ic)
    u = read_cols(f"{root}/Union3/lcparam_full.txt", ["zcmb", "mb"])
    sn["Union3"] = dict(z=u["zcmb"], zhel=u["zcmb"], mag=u["mb"], cov=read_cov(f"{root}/Union3/mag_covmat.txt"))
    for v in sn.values():
        if "icov" not in v:
            v["icov"] = np.linalg.inv(v.pop("cov"))
    return sn


def sn_chi2(dat, dl):
    if not np.all(np.isfinite(dl)):
        return np.inf
    r = dat["mag"] - 5*np.log10((1 + dat["zhel"])/(1 + dat["z"])*dl)
    ic = dat["icov"]
    icr = ic @ r
    return float(r @ icr - icr.sum()**2/ic.sum())


def load_bao(root):
    rows = [l.split() for l in open(f"{root}/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt")
            if not l.startswith("#")]
    z = np.array([float(r[0]) for r in rows])
    v = np.array([float(r[1]) for r in rows])
    q = [r[2] for r in rows]
    cov = np.loadtxt(f"{root}/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt")
    return z, v, q, cov


def bao_vector(z, q, DM, H):
    DH = 1/H
    return np.array([DM[i] if s == "DM_over_rs" else DH[i] if s == "DH_over_rs" else (z[i]*DM[i]**2*DH[i])**(1/3)
                     for i, s in enumerate(q)])


def bao_chi2(f, v, icov):
    if not np.all(np.isfinite(f)):
        return np.inf, np.nan
    a = f @ icov @ v
    b = f @ icov @ f
    return float(v @ icov @ v - a**2/b), a/b


def fit1(fun, lo, hi, width=0.15, n=601):
    r = minimize_scalar(fun, bounds=(lo, hi), method="bounded", options=dict(xatol=1e-6))
    g = np.linspace(max(lo, r.x - width), min(hi, r.x + width), n)
    c = np.array([fun(x) for x in g])
    inside = g[c <= r.fun + 1]
    return float(r.x), float(r.fun), (float(inside.min()), float(inside.max()))


def compare(name, fj, fl, qlo):
    q, cq, ci = fit1(fj, qlo, 1.5)
    Om, cL, ciL = fit1(fl, 0.05, 0.7)
    cjan = cq if q <= 0 else fj(0.0)
    row = dict(q0_best=q, q0_interval=ci, chi2_best_lambda0=cq, chi2_janus=cjan, chi2_petit=fj(Q_PETIT),
               chi2_milne=fj(0.0), Om_lcdm=Om, Om_interval=ciL, chi2_lcdm=cL,
               delta_janus=cjan - cL, delta_petit=fj(Q_PETIT) - cL)
    OUT.setdefault("fits", {})[name] = row
    print(f"     {name:18s} q0 {q:+.3f} [{ci[0]:+.3f},{ci[1]:+.3f}] | Janus-LCDM {cjan - cL:+8.1f} | "
          f"Petit-LCDM {fj(Q_PETIT) - cL:+8.1f} | LCDM Om {Om:.3f} chi2 {cL:.1f}")
    return row


# ------------------------------------------------------------------ JLA
def jla_setup(root):
    J = {}
    with open(f"{root}/JLA/jla_lcparams.txt") as f:
        cols = f.readline().lstrip("#").split()
        rows = [l.split() for l in f if l.strip()]
    for i, c in enumerate(cols[1:], start=1):
        J[c] = np.array([float(r[i]) for r in rows])
    J["C"] = {k: read_cov(f"{root}/JLA/jla_{f}_covmatrix.dat")
              for k, f in dict(v0="v0", va="va", vb="vb", v0a="v0a", v0b="v0b", vab="vab").items()}
    a1 = (J["3rdvar"] <= 10).astype(float)
    J["A"] = np.stack([a1, 1 - a1], 1)
    return J


def jla_chi2(J, dl, alpha, beta):
    if not np.all(np.isfinite(dl)):
        return np.inf
    C = J["C"]
    M = C["v0"] + alpha**2*C["va"] + beta**2*C["vb"] + 2*alpha*C["v0a"] - 2*beta*C["v0b"] - 2*alpha*beta*C["vab"]
    M = M + np.diag(J["dmb"]**2 + alpha**2*J["dx1"]**2 + beta**2*J["dcolor"]**2 + 2*alpha*J["cov_m_s"]
                    - 2*beta*J["cov_m_c"] - 2*alpha*beta*J["cov_s_c"])
    W = np.linalg.inv(M)
    r = J["mb"] - 5*np.log10((1 + J["zhel"])/(1 + J["zcmb"])*dl) + alpha*J["x1"] - beta*J["color"]
    Wr = W @ r
    b = J["A"].T @ Wr
    return float(r @ Wr - b @ np.linalg.solve(J["A"].T @ W @ J["A"], b))


def jla_profile(J, dlfun, x):
    return minimize(lambda p: jla_chi2(J, dlfun(x), p[0], p[1]), [0.14, 3.1], method="Nelder-Mead",
                    options=dict(xatol=1e-4, fatol=1e-3)).fun


def check_jla(root):
    J = jla_setup(root)
    dj = lambda q: janus_dl(J["zcmb"], q)
    dlc = lambda Om: (1 + J["zcmb"])*lcdm_DM(J["zcmb"], Om)
    rj = minimize_scalar(lambda q: jla_profile(J, dj, q), bounds=(-0.25, 0.2), method="bounded",
                         options=dict(xatol=1e-4))
    rl = minimize_scalar(lambda O: jla_profile(J, dlc, O), bounds=(0.1, 0.6), method="bounded",
                         options=dict(xatol=1e-4))
    g = np.linspace(rj.x - 0.06, rj.x + 0.06, 25)
    c = np.array([jla_profile(J, dj, q) for q in g])
    inside = g[c <= rj.fun + 1]
    cp = jla_profile(J, dj, Q_PETIT)
    row = dict(q0_best=float(rj.x), q0_interval=(float(inside.min()), float(inside.max())), chi2_janus=float(rj.fun),
               chi2_petit=float(cp), Om_lcdm=float(rl.x), chi2_lcdm=float(rl.fun),
               delta_janus=float(rj.fun - rl.fun), delta_petit=float(cp - rl.fun))
    OUT.setdefault("fits", {})["JLA"] = row
    ok("V2 JLA flat LCDM", abs(rl.x - 0.295) < 0.01, f"(Om = {rl.x:.3f}, published 0.295 +- 0.034)")
    ok("V3 JLA reproduces Petit's q0 within errors", abs(rj.x - Q_PETIT) < 0.03,
       f"(q0 = {rj.x:+.3f} [{inside.min():+.3f}, {inside.max():+.3f}] vs -0.087 +- 0.015; "
       f"Janus - LCDM = {rj.fun - rl.fun:+.1f})")


# ------------------------------------------------------------------ main
def main(sn_root, bao_root):
    t0 = time.time()
    check_V1()
    sn = load_sn(sn_root)
    bz, bv, bq, bcov = load_bao(bao_root)
    bic = np.linalg.inv(bcov)
    bj = lambda q: bao_chi2(bao_vector(bz, bq, janus_dl(bz, q)/(1 + bz), janus_E(bz, q)), bv, bic)[0]
    bl = lambda Om: bao_chi2(bao_vector(bz, bq, lcdm_DM(bz, Om), lcdm_E(bz, Om)), bv, bic)[0]
    published = {"Pantheon+": (0.334, 0.018), "DES-SN5YR": (0.352, 0.017), "Union3": (0.356, 0.027)}
    print("S1/B1/J1 fits (Lambda=0 family; Janus = q0 <= 0; flat LCDM):")
    qlo = -1/(2*2.33) + 1e-6
    for k in ("JLA",):
        check_jla(sn_root)
    for k in ("Pantheon+", "DES-SN5YR", "DES-Dovekie", "Union3"):
        row = compare(k, lambda x, k=k: sn_chi2(sn[k], janus_dl(sn[k]["z"], x)),
                      lambda x, k=k: sn_chi2(sn[k], (1 + sn[k]["z"])*lcdm_DM(sn[k]["z"], x)), qlo)
        if k in published:
            ok(f"V2 {k} flat LCDM", abs(row["Om_lcdm"] - published[k][0]) < 0.5*published[k][1],
               f"(Om = {row['Om_lcdm']:.3f}, published {published[k][0]} +- {published[k][1]})")
    row = compare("DESI DR2 BAO", bj, bl, qlo)
    beta = bao_chi2(bao_vector(bz, bq, lcdm_DM(bz, row["Om_lcdm"]), lcdm_E(bz, row["Om_lcdm"])), bv, bic)[1]
    hrd = C_KMS/100/beta
    OUT["fits"]["DESI DR2 BAO"]["h_rd"] = hrd
    ok("V2 DESI DR2 flat LCDM", abs(row["Om_lcdm"] - 0.2975) < 0.003 and abs(hrd - 101.54) < 0.4,
       f"(Om = {row['Om_lcdm']:.4f}, h r_d = {hrd:.2f}; published 0.2975 +- 0.0086, 101.54 +- 0.73)")
    keep = bz < 2.0
    bic_n = np.linalg.inv(bcov[np.ix_(keep, keep)])
    bq_n = [s for s, k in zip(bq, keep) if k]
    compare("DESI without Ly-alpha",
            lambda q: bao_chi2(bao_vector(bz[keep], bq_n, janus_dl(bz[keep], q)/(1 + bz[keep]), janus_E(bz[keep], q)),
                               bv[keep], bic_n)[0],
            lambda Om: bao_chi2(bao_vector(bz[keep], bq_n, lcdm_DM(bz[keep], Om), lcdm_E(bz[keep], Om)), bv[keep], bic_n)[0],
            -0.3)
    pairs = [(i, j) for i, a in enumerate(bq) for j, b in enumerate(bq)
             if a == "DM_over_rs" and b == "DH_over_rs" and bz[i] == bz[j]]
    F = np.array([bv[i]/bv[j] for i, j in pairs])
    zF = np.array([bz[i] for i, _ in pairs])
    JF = np.zeros((len(pairs), len(bv)))
    for k, (i, j) in enumerate(pairs):
        JF[k, i], JF[k, j] = 1/bv[j], -bv[i]/bv[j]**2
    iCF = np.linalg.inv(JF @ bcov @ JF.T)

    def ap(model):
        r = F - model
        return float(r @ iCF @ r) if np.all(np.isfinite(model)) else np.inf
    compare("DESI AP ratio only", lambda q: ap(janus_dl(zF, q)/(1 + zF)*janus_E(zF, q)),
            lambda Om: ap(lcdm_DM(zF, Om)*lcdm_E(zF, Om)), qlo)
    for k in ("Pantheon+", "DES-SN5YR", "DES-Dovekie", "Union3"):
        compare(f"{k} + DESI", lambda x, k=k: sn_chi2(sn[k], janus_dl(sn[k]["z"], x)) + bj(x),
                lambda x, k=k: sn_chi2(sn[k], (1 + sn[k]["z"])*lcdm_DM(sn[k]["z"], x)) + bl(x), qlo)
    rows = OUT["fits"]
    ok("S1 Janus worse than LCDM on every data set", all(r["delta_janus"] > 5 for r in rows.values()),
       f"(smallest Janus - LCDM: {min(r['delta_janus'] for r in rows.values()):+.1f})")
    # K1 model-independent kinematics
    iH = [i for i, s in enumerate(bq) if s == "DH_over_rs"]
    zH, DH, CH = bz[iH], bv[iH], bcov[np.ix_(iH, iH)]
    y = (1 + zH)*DH
    Cy = np.outer(1 + zH, 1 + zH)*CH
    i1, i2 = int(np.argmin(abs(zH - 0.934))), int(np.argmin(abs(zH - 2.33)))
    R = y[i1]/y[i2]
    g = np.zeros(len(zH))
    g[i1], g[i2] = 1/y[i2], -y[i1]/y[i2]**2
    sR = float(np.sqrt(g @ Cy @ g))
    pred = float(np.sqrt((1 + 2*Q_PETIT*zH[i2])/(1 + 2*Q_PETIT*zH[i1])))
    zbar = 0.5*(zH[i1] + zH[i2])
    qbar = (1 + zbar)*np.log(R)/(zH[i2] - zH[i1])
    i3 = int(np.argmin(abs(zH - 1.484)))
    R3 = y[i1]/y[i3]
    g3 = np.zeros(len(zH))
    g3[i1], g3[i3] = 1/y[i3], -y[i1]/y[i3]**2
    sR3 = float(np.sqrt(g3 @ Cy @ g3))
    ref = i1
    rel, err = y[ref]/y, np.zeros(len(zH))
    for i in range(len(zH)):
        if i != ref:
            gg = np.zeros(len(zH))
            gg[ref], gg[i] = 1/y[i], -y[ref]/y[i]**2
            err[i] = np.sqrt(gg @ Cy @ gg)
    OUT["K1"] = dict(z=zH.tolist(), adot_rel=rel.tolist(), adot_rel_err=err.tolist(), reference_z=float(zH[ref]),
                     ratio_233_0934=float(R), ratio_err=sR, sigma_above_1=float((R - 1)/sR),
                     petit_prediction=pred, sigma_from_petit=float((R - pred)/sR), mean_q=float(qbar),
                     mean_q_err=float((1 + zbar)*sR/R/(zH[i2] - zH[i1])),
                     ratio_1484_0934=float(R3), ratio_1484_err=sR3)
    ok("K1 deceleration between z = 2.33 and z = 0.934", (R - 1)/sR > 5,
       f"(adot(2.33)/adot(0.934) = {R:.3f} +- {sR:.3f}, {(R - 1)/sR:.1f} sigma above 1; Janus with Petit's q0 "
       f"predicts {pred:.3f}; mean q = {qbar:+.2f}; without Ly-alpha adot(1.484)/adot(0.934) = {R3:.3f} +- {sR3:.3f})")
    OUT["runtime_s"] = time.time() - t0


if __name__ == "__main__":
    ap_ = argparse.ArgumentParser()
    ap_.add_argument("--sn", required=True, help="clone of github.com/CobayaSampler/sn_data")
    ap_.add_argument("--bao", required=True, help="clone of github.com/CobayaSampler/bao_data")
    ap_.add_argument("--out", default=str(pathlib.Path(__file__).resolve().parent.parent / "data" /
                                         "2026-12-15_janus_cosmology_modern_data.json"))
    a = ap_.parse_args()
    main(a.sn, a.bao)
    pathlib.Path(a.out).write_text(json.dumps(OUT, indent=1, default=float))
    print(f"wrote {a.out}")
