#!/usr/bin/env python3
"""What would a Janus expansion need?  (pass of 2026-12-16)

After NG-121 (the published law a^2 a'' = const is excluded), this script asks what any universe built like
Janus could do.  Our sheet obeys a Friedmann equation in which the other sheet enters as a felt density
Omega_neg(z) >= 0 with a minus sign (it repels our matter); Omega_M is the attractive matter (baryons only, in
Janus), x = 1 + z:

    E^2(z) = Omega_M x^3 + Omega_r x^4 + Omega_k x^2 - Omega_neg(z),
    adot^2/adot0^2 = E^2/x^2 = Omega_M x + Omega_r x^2 + Omega_k - g(z),   g = Omega_neg/x^2,
    Omega_k = 1 - Omega_M - Omega_r + Omega_neg(0)     (sum rule, E(0) = 1).

Checks
K1  Ceiling (DESI radial BAO only, no fit): if the felt component has w >= -1/3 (matter or radiation of the
    other sheet), g cannot decrease toward the past and adot(2.33)/adot(0.934) <= sqrt(1 + [Omega_M dz +
    Omega_r d(x^2)]/X), X = adot(0.934)^2/adot0^2.  Compared with DESI.
K2  Acceleration since z = 0.93 without a model: E(z) free (piecewise linear, 12 or 22 nodes), curvature free;
    cost of imposing adot(0.934) >= adot0.  With DESI's deceleration before z = 0.93 (K1), the acceleration
    changed sign; Petit's published equation a^2 a'' = -(4 pi G/c^2) E (E constant) forbids that.
K3  The felt negative density that the data need, g(z) - g(0) = 1 + Omega_b z + Omega_r (x^2 - 1) -
    adot^2/adot0^2: it rises then falls.  Separately conserved fluids give a log-convex g: impossible.
F1  Fits with baryons only: one negative fluid with constant w, a w0-wa fluid (Pantheon+ and DES-SN5YR).
F2  Fits with baryons only and a negative density of free shape (11 to 41 nodes): how the misfit depends on the
    sharpness allowed, and what the sharpest fits do.
F3  How much attractive matter the fits need (free shape on 11 and 21 nodes, w0-wa fluid).

Usage: python3 janus_expansion_requirements.py --sn PATH/sn_data --bao PATH/bao_data
Needs: numpy, scipy; janus_cosmology_modern_data.py in the same folder.  About 10 minutes.
"""
import argparse
import importlib.util
import json
import pathlib
import time

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import differential_evolution, minimize, minimize_scalar

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("jcmd", HERE / "janus_cosmology_modern_data.py")
jcmd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(jcmd)

OMR = 9.1e-5
OB = 0.02237/0.6736**2
Q0_PETIT = -0.087
ZG = np.linspace(0, 2.4, 2401)
X = 1 + ZG
Z1, Z2 = 0.934, 2.33
ZN11 = np.array([0, 0.1, 0.25, 0.4, 0.6, 0.8, 1.0, 1.3, 1.6, 2.0, 2.4])
ZK12 = np.array([0, 0.1, 0.25, 0.4, 0.6, 0.8, Z1, 1.1, 1.3, 1.6, 2.0, 2.4])
ZK22 = np.unique(np.concatenate([np.linspace(0, 2.4, 21), [Z1]]))
OUT = {"checks": {}}
T0 = time.time()


def ok(label, cond, msg=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {label} {msg}  [{time.time() - T0:.0f} s]", flush=True)
    OUT["checks"][label] = bool(cond)
    assert cond, label


def distances(E2, Ok):
    if np.any(E2 <= 0):
        return None
    E = np.sqrt(E2)
    chi = cumulative_trapezoid(1/E, ZG, initial=0.0)
    DM = (np.sinh(np.sqrt(Ok)*chi)/np.sqrt(Ok) if Ok > 1e-8 else
          np.sin(np.sqrt(-Ok)*chi)/np.sqrt(-Ok) if Ok < -1e-8 else chi)
    if np.any(DM[1:] <= 0):
        return None
    return E, DM


def cpl(w0, wa):
    return X**(3*(1 + w0 + wa))*np.exp(-3*wa*ZG/X)


class Data:
    def __init__(self, sn_root, bao_root):
        self.sn = jcmd.load_sn(sn_root)
        self.bz, self.bv, self.bq, self.bcov = jcmd.load_bao(bao_root)
        self.bic = np.linalg.inv(self.bcov)

    def chi2(self, E, DM, snkey):
        s = self.sn[snkey]
        c = jcmd.sn_chi2(s, (1 + s["z"])*np.interp(s["z"], ZG, DM))
        f = jcmd.bao_vector(self.bz, self.bq, np.interp(self.bz, ZG, DM), np.interp(self.bz, ZG, E))
        return c + jcmd.bao_chi2(f, self.bv, self.bic)[0]

    def chi_E(self, E, Ok, snkey="Pantheon+"):
        d = distances(E**2, Ok)
        return 1e9 if d is None else self.chi2(*d, snkey)

    def lcdm(self, Om, snkey="Pantheon+"):
        return self.chi_E(np.sqrt(Om*X**3 + OMR*X**4 + (1 - Om - OMR)), 0.0, snkey)

    def fluid(self, Om, Ox, w0, wa, snkey="Pantheon+"):
        """attractive matter Om, one negative fluid Ox (w0, wa), curvature from the sum rule"""
        if Ox < 0:
            return 1e9
        Ok = 1 - Om - OMR + Ox
        with np.errstate(invalid="ignore", over="ignore"):   # a negative E^2 gives NaN, rejected (chi2 = inf)
            E = np.sqrt(np.clip(Om*X**3 + OMR*X**4 + Ok*X**2 - Ox*cpl(w0, wa), -1, None))
        return self.chi_E(E, Ok, snkey)

    def free_E(self, p, zn, snkey="Pantheon+"):
        """p = (Omega_k, E at the nodes after z = 0)"""
        return self.chi_E(np.interp(ZG, zn, np.concatenate([[1.0], p[1:]])), p[0], snkey)

    def shape(self, p, Om, zn, snkey="Pantheon+"):
        """negative density of free shape: E = sqrt(B) rho, 0 < rho <= 1, B the envelope without it;
        p = (u, rho at the nodes after z = 0), Omega_neg(0) = u^2"""
        Ok = 1 - Om - OMR + p[0]**2
        B = Om*X**3 + OMR*X**4 + Ok*X**2
        rho = np.concatenate([[1/np.sqrt(1 + p[0]**2)], p[1:]])
        return self.chi_E(np.sqrt(B)*np.interp(ZG, zn, rho), Ok, snkey)


def fit_free_E(D, zn, cmin=None, snkey="Pantheon+"):
    xn = 1 + zn
    j = int(np.argmin(abs(zn - Z1)))
    best = None
    for Ok0, E0 in ((0.0, np.sqrt(0.3*xn**3 + 0.7)), (0.5, np.sqrt(0.2*xn**3 + 0.5*xn**2 + 0.3)),
                    (0.95, xn*np.sqrt(np.clip(1 - 0.05*zn, 0.1, None)))):
        b = [(-0.5, 1.3)] + [(0.2, 12)]*(len(zn) - 1)
        E0 = E0.copy()
        if cmin is not None:
            b[j] = (cmin*(1 + zn[j]), 12)
            E0[j] = max(E0[j], cmin*(1 + zn[j]) + 1e-6)
        r = minimize(lambda p: D.free_E(p, zn, snkey), np.concatenate([[Ok0], E0[1:]]), method="L-BFGS-B",
                     bounds=b, options=dict(maxiter=4000, maxfun=100000))
        if best is None or r.fun < best.fun:
            best = r
    return best


def rho_full(p):
    return np.concatenate([[1/np.sqrt(1 + p[0]**2)], p[1:]])


def fit_shape(D, Om, zn, warm=None, quick=False, snkey="Pantheon+"):
    xn = 1 + zn
    B0 = Om*xn**3 + OMR*xn**4 + (1 - Om - OMR)*xn**2
    starts = []
    if warm is not None:
        zp, pp = warm
        starts.append(np.concatenate([[pp[0]], np.clip(np.interp(zn, zp, rho_full(pp))[1:], 0.02, 1.0)]))
    starts.append(np.concatenate([[0.0], np.clip(np.sqrt(0.3*xn**3 + 0.7)/np.sqrt(B0), 0.02, 1.0)[1:]]))
    if not quick:
        starts.append(np.concatenate([[0.0], np.ones(len(zn) - 1)]))
        for extra in (0.05, 0.2):
            Bx = B0 + extra*xn**2
            starts.append(np.concatenate([[np.sqrt(extra)], np.clip(np.sqrt(0.3*xn**3 + 0.7)/np.sqrt(Bx), 0.02, 1.0)[1:]]))
        Okj = 1 - 2*Q0_PETIT
        Bj = Om*xn**3 + OMR*xn**4 + Okj*xn**2
        uj = np.sqrt(max(Okj - (1 - Om - OMR), 0.0))
        starts.append(np.concatenate([[uj], np.clip(xn*np.sqrt(np.clip(1 + 2*Q0_PETIT*zn, 0.05, None))/np.sqrt(Bj),
                                                    0.02, 1.0)[1:]]))
    bounds = [(0, 4)] + [(0.02, 1.0)]*(len(zn) - 1)
    best = None
    for s in starts:
        r = minimize(lambda p: D.shape(p, Om, zn, snkey), s, method="L-BFGS-B", bounds=bounds,
                     options=dict(maxiter=6000, maxfun=400000))
        if best is None or r.fun < best.fun:
            best = r
    return best


def de(fun, bounds, seed=1):
    r = differential_evolution(fun, bounds=bounds, seed=seed, popsize=18, maxiter=250, tol=1e-7, polish=True,
                               init="sobol")
    return float(r.fun), [float(v) for v in r.x]


def needed_g(E):
    """g(z) - g(0) that a baryons-only Janus universe needs to give the expansion rate E(z)"""
    return 1 + OB*ZG + OMR*(X**2 - 1) - (E/X)**2


def main(sn_root, bao_root):
    D = Data(sn_root, bao_root)
    rl = minimize_scalar(D.lcdm, bounds=(0.2, 0.4), method="bounded")
    El = np.sqrt(rl.x*X**3 + OMR*X**4 + 1 - rl.x - OMR)
    OUT["lcdm"] = dict(Om=float(rl.x), chi2=float(rl.fun))
    print(f"flat LCDM: Omega_m {rl.x:.4f}, chi2 {rl.fun:.1f}", flush=True)

    # ---- K1 ceiling from DESI radial BAO ----
    iH = [i for i, s in enumerate(D.bq) if s == "DH_over_rs"]
    zH, DH, CH = D.bz[iH], D.bv[iH], D.bcov[np.ix_(iH, iH)]
    y = (1 + zH)*DH
    i1 = int(np.argmin(abs(zH - Z1)))
    ratio, err = [], []
    for i in range(len(zH)):
        r = y[i1]/y[i]
        if i == i1:
            ratio.append(1.0); err.append(0.0); continue
        g = np.zeros(len(zH)); g[i1], g[i] = 1/y[i], -y[i1]/y[i]**2
        ratio.append(float(r)); err.append(float(np.sqrt(g @ (np.outer(1 + zH, 1 + zH)*CH) @ g)))
    i2 = int(np.argmin(abs(zH - Z2)))
    R, sR = ratio[i2], err[i2]
    prev = json.loads((HERE.parent/"data"/"2026-12-15_janus_cosmology_modern_data.json").read_text())
    OUT["desi_adot_ratio"] = dict(z=[float(v) for v in zH], ratio=ratio, err=err)
    # ---- K2 acceleration since z1, no model ----
    k2 = {}
    for name, zn in (("12 nodes", ZK12), ("22 nodes", ZK22)):
        j = int(np.argmin(abs(zn - Z1)))
        ru = fit_free_E(D, zn)
        c_lo = np.sqrt(1 + OB*Z1 + OMR*((1 + Z1)**2 - 1))
        r1, r2 = fit_free_E(D, zn, 1.0), fit_free_E(D, zn, c_lo)
        k2[name] = dict(chi2=float(ru.fun), Ok=float(ru.x[0]), adot_ratio=float(ru.x[j]/(1 + Z1)),
                        cost_no_acceleration=float(r1.fun - ru.fun), cost_log_convex_threshold=float(r2.fun - ru.fun),
                        threshold=float(c_lo), E_nodes=[1.0] + [float(v) for v in ru.x[1:]], nodes=[float(v) for v in zn])
        print(f"     {name}: free E(z) and Omega_k: chi2 {ru.fun:.1f} (Omega_k {ru.x[0]:+.2f}, adot(0.934)/adot0 "
              f"{ru.x[j]/(1 + Z1):.3f}); adot(0.934) >= adot0 costs {r1.fun - ru.fun:+.1f}; >= {c_lo:.4f} adot0 costs "
              f"{r2.fun - ru.fun:+.1f}", flush=True)
    OUT["K2"] = k2
    Xf = k2["12 nodes"]["adot_ratio"]**2
    dz, dx2 = Z2 - Z1, (1 + Z2)**2 - (1 + Z1)**2
    ceil = float(np.sqrt(1 + (OB*dz + OMR*dx2)/Xf))
    Rlo = R - 2*sR
    Xmin = (OB*dz + OMR*dx2)/(Rlo**2 - 1)
    OmM_c = ((R**2 - 1)*Xf - OMR*dx2)/dz
    OmM_2s = ((Rlo**2 - 1)*Xf - OMR*dx2)/dz
    OUT["K1"] = dict(R=R, R_err=sR, X=Xf, ceiling=ceil, sigma=(R - ceil)/sR, X_escape_2sigma=float(Xmin),
                     adot_escape_2sigma=float(np.sqrt(Xmin)), OmM_needed_central=float(OmM_c),
                     OmM_needed_2sigma=float(OmM_2s),
                     ceiling_if_OmM_0p1=float(np.sqrt(1 + (0.1*dz + OMR*dx2)/Xf)))
    same = bool(np.allclose(ratio, prev["K1"]["adot_rel"], atol=1e-6) and np.allclose(err, prev["K1"]["adot_rel_err"], atol=1e-6))
    ok("K1 matter of the other sheet cannot brake enough", (R - ceil)/sR > 5 and np.sqrt(Xmin) < 0.6,
       f"(DESI adot(2.33)/adot(0.934) = {R:.3f} +- {sR:.3f}; ceiling {ceil:.3f} with adot(0.934) = {np.sqrt(Xf):.3f} "
       f"adot0: {(R - ceil)/sR:.1f} sigma; escape needs adot(0.934) < {np.sqrt(Xmin):.2f} adot0 or Omega_M > "
       f"{OmM_2s:.3f} [2 sigma], {OmM_c:.3f} [central]; ratios as in NG-121: {same})")
    ok("K2 acceleration changed sign", (R - 1)/sR > 5 and k2["12 nodes"]["cost_no_acceleration"] > 25
       and k2["22 nodes"]["cost_no_acceleration"] > 25,
       f"(deceleration before z = 0.93: {(R - 1)/sR:.1f} sigma; acceleration after: chi2 cost "
       f"{k2['12 nodes']['cost_no_acceleration']:.1f} / {k2['22 nodes']['cost_no_acceleration']:.1f})")
    # ---- K3 needed negative history ----
    zf = np.array(k2["12 nodes"]["nodes"]); Ef = np.interp(ZG, zf, k2["12 nodes"]["E_nodes"])
    Gl, Gf = needed_g(El), needed_g(Ef)
    jz1, jz2 = int(np.argmin(abs(ZG - Z1))), int(np.argmin(abs(ZG - Z2)))
    kmax = int(np.argmax(Gl))
    OUT["K3"] = dict(z=[float(v) for v in ZG[::20]], G_lcdm=[float(v) for v in Gl[::20]],
                     G_free=[float(v) for v in Gf[::20]], z_peak=float(ZG[kmax]), G_peak=float(Gl[kmax]),
                     G_lcdm_z1=float(Gl[jz1]), G_lcdm_z2=float(Gl[jz2]), G_free_z1=float(Gf[jz1]),
                     G_free_z2=float(Gf[jz2]), G_petit_z1=float((OB - 2*Q0_PETIT)*Z1),
                     G_petit_z2=float((OB - 2*Q0_PETIT)*Z2))
    ok("K3 the negative density would have to rise then fall", Gl[jz1] > 0.1 and Gl[jz1] - Gl[jz2] > 0.1
       and Gf[jz1] > 0.1 and Gf[jz1] - Gf[jz2] > 0.1,
       f"(g - g(0): +{Gl[jz1]:.3f} at z = 0.934, {Gl[jz2]:+.3f} at 2.33, peak {Gl[kmax]:.3f} at z = {ZG[kmax]:.2f} "
       f"[flat LCDM]; {Gf[jz1]:+.3f} and {Gf[jz2]:+.3f} [free E(z)])")
    # ---- F1 fluids, baryons only ----
    c_const, x_const = de(lambda p: D.fluid(OB, p[0], p[1], 0.0), [(0, 100), (-3, 3)])
    c_cpl, x_cpl = de(lambda p: D.fluid(OB, p[0], p[1], p[2]), [(0, 5), (-3, 3), (-10, 10)])
    rld = minimize_scalar(lambda O: D.lcdm(O, "DES-SN5YR"), bounds=(0.2, 0.4), method="bounded")
    c_des, x_des = de(lambda p: D.fluid(OB, p[0], p[1], p[2], "DES-SN5YR"), [(0, 5), (-3, 3), (-10, 10)])
    OUT["F1"] = dict(constant_w=dict(chi2=c_const, delta=c_const - rl.fun, Ox=x_const[0], w=x_const[1]),
                     cpl=dict(chi2=c_cpl, delta=c_cpl - rl.fun, Ox=x_cpl[0], w0=x_cpl[1], wa=x_cpl[2]),
                     cpl_des=dict(chi2=c_des, lcdm=float(rld.fun), delta=c_des - float(rld.fun)))
    ok("F1 negative fluids with baryons only", min(c_const, c_cpl) - rl.fun > 100 and c_des - rld.fun > 100,
       f"(constant w: {c_const - rl.fun:+.1f}; w0-wa: {c_cpl - rl.fun:+.1f}, DES-SN5YR {c_des - rld.fun:+.1f}; "
       f"against flat LCDM)")
    # ---- F2 free shape, baryons only ----
    f2, warm = {}, None
    for n in (11, 16, 21, 31, 41):
        zn = ZN11 if n == 11 else np.linspace(0, 2.4, n)
        r = fit_shape(D, OB, zn, warm=warm, quick=(n >= 31))
        warm = (zn, r.x)
        f2[str(n)] = dict(chi2=float(r.fun), delta=float(r.fun - rl.fun), Ok=float(1 - OB - OMR + r.x[0]**2),
                          spacing=float(np.max(np.diff(zn))))
        print(f"     free shape, {n:2d} nodes: Delta chi2 {r.fun - rl.fun:+7.1f}, Omega_k {1 - OB - OMR + r.x[0]**2:.2f}",
              flush=True)
    zn, p = warm
    xn = 1 + zn
    Ok41 = 1 - OB - OMR + p[0]**2
    B41 = OB*xn**3 + OMR*xn**4 + Ok41*xn**2
    neg = B41*(1 - rho_full(p)**2)
    zdesi = np.unique(D.bz)
    hi = zn >= 0.6
    nonzero = hi & (neg > 0.01)
    near = [float(np.min(abs(zdesi - z))) for z in zn[nonzero]]
    zero = int(np.sum(hi & (neg <= 0.01)))
    speed = np.sqrt(B41)*rho_full(p)/np.interp(zn, ZG, El)
    f2["41_structure"] = dict(z_nonzero=[float(z) for z in zn[nonzero]], density_nonzero=[float(v) for v in neg[nonzero]],
                              distance_to_desi=near, nodes_zero=zero, nodes_above_0p6=int(np.sum(hi)),
                              max_speed_over_lcdm=float(np.max(speed)), Ok=float(Ok41))
    OUT["F2"] = f2
    ok("F2 free shapes improve only through spikes at the DESI redshifts",
       f2["11"]["delta"] > 250 and f2["16"]["delta"] > 200 and max(near) <= 0.08 and zero >= np.sum(hi)/2,
       f"(11 nodes {f2['11']['delta']:+.0f}, 16 {f2['16']['delta']:+.0f}, 21 {f2['21']['delta']:+.0f}, 31 "
       f"{f2['31']['delta']:+.0f}, 41 {f2['41']['delta']:+.0f}; at 41 nodes and z >= 0.6 the density is zero at {zero} "
       f"of {int(np.sum(hi))} nodes, the others lie within {max(near):.3f} of a DESI redshift; expansion up to "
       f"{np.max(speed):.2f} times LCDM's; Omega_k {Ok41:.2f})")
    # ---- F3 attractive matter needed ----
    f3 = {"11": {}, "21": {}, "cpl": {}}
    for Om in (OB, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
        r = fit_shape(D, Om, ZN11)
        f3["11"][f"{Om:.3f}"] = float(r.fun - rl.fun)
    for Om in (0.2, 0.3, 0.4, 0.5, 0.6, 0.8):
        r = fit_shape(D, Om, np.linspace(0, 2.4, 21))
        f3["21"][f"{Om:.3f}"] = float(r.fun - rl.fun)
    for Om in (OB, 0.3, 1.0, 2.0, 4.0, 8.0):
        c, x = de(lambda p: D.fluid(Om, p[0], p[1], p[2]), [(0, 3*Om + 5), (-3, 3), (-10, 10)])
        f3["cpl"][f"{Om:.3f}"] = dict(delta=c - rl.fun, Ox=x[0], cancellation=x[0]/Om)
    OUT["F3"] = f3
    print("     free shape, 11 nodes:", {k: round(v, 1) for k, v in f3["11"].items()}, flush=True)
    print("     free shape, 21 nodes:", {k: round(v, 1) for k, v in f3["21"].items()}, flush=True)
    print("     w0-wa fluid:", {k: (round(v["delta"], 1), round(v["cancellation"], 2)) for k, v in f3["cpl"].items()},
          flush=True)
    b11, b21 = min(f3["11"].values()), min(f3["21"].values())
    need11 = min(float(k) for k, v in f3["11"].items() if v < b11 + 9)
    need21 = min(float(k) for k, v in f3["21"].items() if v < b21 + 9)
    OUT["F3"]["needed"] = dict(nodes11=need11, nodes21=need21, best11=b11, best21=b21)
    ok("F3 attractive matter several times the baryons", need11 >= 0.3 and need21 >= 0.3 and OmM_2s > 3*OB,
       f"(within chi2 + 9 of the best: Omega_M >= {need11:.1f} [11 nodes], {need21:.1f} [21 nodes]; DESI ceiling "
       f"{OmM_2s:.2f}; baryons {OB:.3f})")
    OUT["runtime_s"] = time.time() - T0


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--sn", required=True)
    a.add_argument("--bao", required=True)
    a.add_argument("--out", default=str(HERE.parent / "data" / "2026-12-16_janus_expansion_requirements.json"))
    args = a.parse_args()
    main(args.sn, args.bao)
    pathlib.Path(args.out).write_text(json.dumps(OUT, indent=1))
    print(f"wrote {args.out}")
