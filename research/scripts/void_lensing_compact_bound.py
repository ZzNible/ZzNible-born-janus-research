#!/usr/bin/env python3
"""Bound on a compact negative mass at void centres from public SDSS void-lensing data.

Data: Melchior, Sutter, Sheldon, Krause & Wandelt (2014), "First measurement of gravitational
lensing by cosmic voids in SDSS", released at https://github.com/pmelchior/void-lensing
(MIT licence).  The data are NOT copied into this repository: clone that repository and pass
its path with --data.

What is fitted (weak field, our sheet; note 2026-12-14, BJ-C375): the shear around a void
centre is that of the effective density rho_+ - rho_-.  A compact body of the other sheet at
the centre, of mass M_c, adds
        Delta Sigma(R) = - M_c / (pi R^2) ,
and if it is offset from the catalogued centre (or extended) with a 2D Gaussian of width sigma,
        Delta Sigma(R) = -(M_c/pi) [ (1 - e^{-u})/R^2 - e^{-u}/(2 sigma^2) ],  u = R^2/(2 sigma^2).
Two normalisations: M_c = eta * rho_mean * (4 pi/3) R_v^3 (mass proportional to void volume),
or one universal mass M for all voids.  A smooth void (Lavaux-Wandelt template of the data
release, free amplitude A) is fitted jointly.

Estimator: weighted linear least squares over all (void, radial bin) entries with the released
inverse-variance weights; errors from a bootstrap over voids and from a spatial jackknife.

Usage:  python3 void_lensing_compact_bound.py --data /path/to/void-lensing [--out DIR]
Needs:  numpy, scipy.
"""
import argparse
import gzip
import json
import os

import numpy as np
from scipy.stats import norm

RHO_CRIT = 0.2775                 # critical density, 1e12 h^2 Msun Mpc^-3
OMEGA_M = 0.30                    # convention for the unit "mean matter mass of the void volume"
RHO_MEAN = OMEGA_M * RHO_CRIT
EDGES = np.exp(0.3883 * np.arange(-10, 12))     # radial bin edges of the release, Mpc/h (21 bins)
S_GRID = (0.0, 0.02, 0.03, 0.05, 0.07, 0.1, 0.15, 0.2, 0.3, 0.5)  # offset / size of the compact component, units of R_v
C_GRID = (0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.7, 1.0)          # radius of a uniform ball of negative mass, units of R_v
LEVELS = {"deficit within R_v (UNIONS)": 0.055, "Janus minimum within 0.5 R_v": 0.0154}
SEED = 20261215


# ------------------------------------------------------------------------------ input
def read_bintable(path):
    """Minimal reader for the first binary-table extension of a gzipped FITS file."""
    raw = gzip.open(path, "rb").read()

    def header(pos):
        cards = {}
        while True:
            block = raw[pos:pos + 2880]
            pos += 2880
            for i in range(0, 2880, 80):
                card = block[i:i + 80].decode("ascii")
                key = card[:8].strip()
                if key == "END":
                    return cards, pos
                if card[8:10] == "= ":
                    cards[key] = card[10:].split("/")[0].strip().strip("'").strip()

    h0, pos = header(0)
    assert int(h0["NAXIS"]) == 0
    h1, pos = header(pos)
    fields = []
    for k in range(1, int(h1["TFIELDS"]) + 1):
        form = h1[f"TFORM{k}"]
        rep = int(form[:-1]) if form[:-1] else 1
        code = {"D": ">f8", "K": ">i8", "E": ">f4", "J": ">i4"}[form[-1]]
        fields.append((h1[f"TTYPE{k}"], code, (rep,)) if rep > 1 else (h1[f"TTYPE{k}"], code))
    dt = np.dtype(fields)
    assert dt.itemsize == int(h1["NAXIS1"])
    return np.frombuffer(raw, dtype=dt, count=int(h1["NAXIS2"]), offset=pos)


def load(data_dir):
    tab = read_bintable(os.path.join(data_dir, "data", "collated-sv03s07.fits.gz"))
    model = np.loadtxt(os.path.join(data_dir, "data", "DSigma_LW12_PM.dat"))
    d = {k: np.array(tab[k], dtype=float) for k in ("ra", "dec", "z", "radius", "rsum", "wsum", "dsum", "osum")}
    d["npair"] = np.array(tab["npair"], dtype=float)
    d["id"] = np.array(tab["id"])
    d["valid"] = (d["npair"] > 0) & (d["wsum"] > 0)
    with np.errstate(divide="ignore", invalid="ignore"):
        d["E"] = np.where(d["valid"], d["dsum"] / d["wsum"], 0.0)       # Delta Sigma, h Msun/pc^2
        d["B"] = np.where(d["valid"], d["osum"] / d["wsum"], 0.0)       # cross component
        d["r"] = np.where(d["valid"], d["rsum"] / d["npair"], np.nan)   # mean pair radius, Mpc/h
    d["model"] = model
    return d


# ------------------------------------------------------------------------------ templates
def annulus_mean(func, n=24):
    """Mean of func(R) over each radial bin, weighted by R dR (uniform density of sources)."""
    xg, wg = np.polynomial.legendre.leggauss(n)
    r1, r2 = EDGES[:-1], EDGES[1:]
    R = 0.5 * (r2 + r1)[None, :, None] + 0.5 * (r2 - r1)[None, :, None] * xg[None, None, :]
    W = wg[None, None, :] * R
    return (func(R) * W).sum(-1) / W.sum(-1)


def g_compact(R, sigma):
    """pi * Delta Sigma of a unit positive mass with a 2D Gaussian profile of width sigma (0: point)."""
    if np.all(sigma == 0):
        return 1.0 / R**2
    u = R**2 / (2 * sigma**2)
    return -np.expm1(-u) / R**2 - np.exp(-u) / (2 * sigma**2)


def template_eta(Rv, s):
    """Delta Sigma [h Msun/pc^2] of a negative mass eta = 1 (in units rho_mean * void volume)."""
    sig = (s * Rv)[:, None, None]
    return -RHO_MEAN * (4.0 / 3.0) * Rv[:, None] ** 3 * annulus_mean(lambda R: g_compact(R, sig) + 0 * sig)


def g_ball(R, a):
    """pi * Delta Sigma of a unit positive mass spread uniformly in a ball of radius a (3D)."""
    x2 = R**2 / a**2
    inside = x2 < 1
    q = np.sqrt(np.clip(1 - x2, 0, None))
    return np.where(inside, 1 - q**3, 1.0) / R**2 - np.where(inside, 1.5 * q / a**2, 0.0)


def template_eta_ball(Rv, c):
    """Delta Sigma [h Msun/pc^2] of a uniform ball of negative mass eta = 1, radius c R_v, centred."""
    a = (c * Rv)[:, None, None]
    return -RHO_MEAN * (4.0 / 3.0) * Rv[:, None] ** 3 * annulus_mean(lambda R: g_ball(R, a))


def template_mass(Rv, s):
    """Delta Sigma [h Msun/pc^2] of a negative mass of 1e12 Msun/h, the same for every void."""
    sig = (s * Rv)[:, None, None]
    return -(1.0 / np.pi) * annulus_mean(lambda R: g_compact(R, sig) + 0 * sig)


def template_void(Rv, model):
    """Smooth void: template of the data release (Delta Sigma / R_v versus r / R_v), amplitude 1."""
    def f(R):
        x = R / Rv[:, None, None]
        return np.interp(x, model[:, 0], model[:, 1], left=0.0, right=0.0)
    return Rv[:, None] * annulus_mean(f)


def dsigma_table(delta, xs):
    """Delta Sigma / R_v per unit rho_mean on the grid xs = r/R_v, for a 3D density contrast delta(r/R_v)."""
    l = np.linspace(0, 6, 6001)
    xf = np.linspace(1e-4, max(xs.max(), 2.6), 2001)
    Sig = np.array([2 * np.trapezoid(delta(np.sqrt(xv**2 + l**2)), l) for xv in xf])
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (Sig[1:] * xf[1:] + Sig[:-1] * xf[:-1]) * np.diff(xf))])
    return np.interp(xs, xf, 2 * cum / xf**2 - Sig)


def lw12_truncated(r):
    return np.where(r < 1, -0.87 + 0.7 * r**3, 0.0)


def template_from_table(Rv, xs, ys):
    """Delta Sigma [h Msun/pc^2] from a table of Delta Sigma / R_v versus r/R_v (zero outside the table)."""
    return Rv[:, None] * annulus_mean(lambda R: np.interp(R / Rv[:, None, None], xs, ys, left=0.0, right=0.0))


# ------------------------------------------------------------------------------ fits
def normal_eq(Ts, y, w, mask):
    Wm = np.where(mask, w, 0.0)
    ym = np.where(mask, y, 0.0)
    G = np.einsum("knj,lnj,nj->nkl", Ts, Ts, Wm)
    b = np.einsum("knj,nj,nj->nk", Ts, ym, Wm)
    return G, b


def solve(G, b):
    return np.linalg.solve(G, b[..., None])[..., 0]


def kmeans_sky(ra, dec, k, rng, iters=60):
    a, d = np.radians(ra), np.radians(dec)
    X = np.c_[np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)]
    C = X[rng.choice(len(X), k, replace=False)]
    for _ in range(iters):
        lab = np.argmax(X @ C.T, axis=1)
        for j in range(k):
            if np.any(lab == j):
                c = X[lab == j].mean(0)
                C[j] = c / np.linalg.norm(c)
    return np.argmax(X @ C.T, axis=1)


def fit(Ts, y, w, mask, counts, patches):
    """Weighted least squares with three error estimates. Returns dict of arrays over templates."""
    G, b = normal_eq(Ts, y, w, mask)
    K = Ts.shape[0]
    Gs, bs = G.sum(0), b.sum(0)
    est = solve(Gs, bs)
    shape = np.sqrt(np.diag(np.linalg.inv(Gs)))
    Gb = (counts @ G.reshape(len(G), -1)).reshape(-1, K, K)
    bb = counts @ b
    boot = solve(Gb, bb)
    jk = []
    for p in np.unique(patches):
        keep = patches != p
        jk.append(solve(G[keep].sum(0), b[keep].sum(0)))
    jk = np.array(jk)
    n = len(jk)
    return {"est": est, "boot": boot.std(0, ddof=1), "jack": np.sqrt((n - 1) / n * ((jk - jk.mean(0)) ** 2).sum(0)),
            "shape": shape, "boot_samples": boot}


def upper95(m, s):
    """95 % upper limit with the physical prior value >= 0 (truncated Gaussian)."""
    p0 = norm.cdf(-m / s)
    return m + s * norm.ppf(p0 + 0.95 * (1 - p0))


# ------------------------------------------------------------------------------ checks and stacks
def check_release(d):
    """Reproduce the statistics published for the full sample (9 bins in r/R_v, unweighted means)."""
    Rv, N = d["radius"], len(d["radius"])
    x = d["r"] / Rv[:, None]
    yE, yB = d["E"] / Rv[:, None], d["B"] / Rv[:, None]
    bins = np.linspace(0.25, 2.4, 10)
    model = d["model"]
    E, eE, Bm, eB, M = [], [], [], [], []
    for k in range(9):
        sel = d["valid"] & (x >= bins[k]) & (x < bins[k + 1])
        E.append(yE[sel].mean()); eE.append(yE[sel].std(ddof=1) / np.sqrt(sel.sum()))
        Bm.append(yB[sel].mean()); eB.append(yB[sel].std(ddof=1) / np.sqrt(sel.sum()))
        xx = bins[k] + (bins[k + 1] - bins[k]) * np.linspace(0, 1, 100)
        M.append(np.interp(xx, model[:, 0], model[:, 1], left=0.0, right=0.0).mean())
    E, eE, Bm, eB, M = map(np.array, (E, eE, Bm, eB, M))
    debias = (N - 9 - 2.0) / (N - 1)
    chi2_m = debias * (((E - M) / eE) ** 2).sum()
    chi2_0 = debias * ((E / eE) ** 2).sum()
    chi2_B = debias * ((Bm / eB) ** 2).sum()
    return {"n_voids": N, "chi2_model": chi2_m, "chi2_null": chi2_0, "K": float(np.exp(-(chi2_m - chi2_0) / 2)),
            "chi2_null_Bmode": chi2_B, "bins": bins, "E": E, "eE": eE, "B": Bm, "eB": eB, "model": M}


def check_template_file(model):
    """Recompute the release's template from the Lavaux-Wandelt density profile; returns implied Omega_m."""
    out = {}
    xs = model[:, 0]
    l = np.linspace(0, 6, 6001)

    def dsigma(delta):
        xf = np.linspace(1e-4, xs.max(), 2001)
        Sig = np.array([2 * np.trapezoid(delta(np.sqrt(xv**2 + l**2)), l) for xv in xf])
        cum = np.concatenate([[0.0], np.cumsum(0.5 * (Sig[1:] * xf[1:] + Sig[:-1] * xf[:-1]) * np.diff(xf))])
        ds = 2 * cum / xf**2 - Sig
        return np.interp(xs, xf, ds)

    xc = 1.0921
    dc = -(-0.87 * xc**3 / 3 + 0.7 * xc**6 / 6) / ((2**3 - xc**3) / 3)       # compensating shell to 2 R_v
    shapes = {
        "truncated at R_v": lambda r: np.where(r < 1, -0.87 + 0.7 * r**3, 0.0),
        "compensated shell 1.0921-2 R_v": lambda r: np.where(r < xc, -0.87 + 0.7 * r**3, np.where(r < 2, dc, 0.0)),
    }
    sel = xs > 0
    for name, fdelta in shapes.items():
        t = dsigma(fdelta)
        rho = (t[sel] * model[sel, 1]).sum() / (t[sel] ** 2).sum()
        resid = np.sqrt(((rho * t[sel] - model[sel, 1]) ** 2).mean()) / np.abs(model[sel, 1]).max()
        out[name] = {"rho_mean": rho, "Omega_m": rho / RHO_CRIT, "rms_residual_rel": resid}
    return out


def radial_estimates(d, xbins, counts):
    """In each bin of r/R_v: weighted mean of Delta Sigma / R_v, and the central mass eta that
    would by itself produce the shear of that bin (point template), with bootstrap errors."""
    Rv = d["radius"]
    x = d["r"] / Rv[:, None]
    T = template_eta(Rv, 0.0)
    rows = []
    for k in range(len(xbins) - 1):
        m = d["valid"] & (x >= xbins[k]) & (x < xbins[k + 1])
        w = np.where(m, d["wsum"], 0.0)
        num_y = (w * Rv[:, None] * np.where(m, d["E"], 0)).sum(1)
        den_y = (w * Rv[:, None] ** 2).sum(1)
        num_x = (w * Rv[:, None] ** 2 * np.where(m, x, 0)).sum(1)
        num_e = (w * T * np.where(m, d["E"], 0)).sum(1)
        num_b = (w * T * np.where(m, d["B"], 0)).sum(1)
        den_e = (w * T**2).sum(1)
        row = {"x_lo": xbins[k], "x_hi": xbins[k + 1], "x_mean": num_x.sum() / den_y.sum(), "n_entries": int(m.sum()),
               "dsigma_over_rv": num_y.sum() / den_y.sum(),
               "dsigma_over_rv_err": ((counts @ num_y) / (counts @ den_y)).std(ddof=1),
               "eta": num_e.sum() / den_e.sum(), "eta_err": ((counts @ num_e) / (counts @ den_e)).std(ddof=1),
               "eta_Bmode": num_b.sum() / den_e.sum(), "eta_Bmode_err": ((counts @ num_b) / (counts @ den_e)).std(ddof=1)}
        rows.append(row)
    return rows


def limit_scan(d, make_T, grid, Tvoids, w, mask, counts, patches, y=None):
    """95 % upper limits on eta along a grid of scales, joint fit with the smooth-void templates Tvoids."""
    y = d["E"] if y is None else y
    k = len(Tvoids)
    rows = []
    for g in grid:
        f = fit(np.array(list(Tvoids) + [make_T(d["radius"], g)]), y, w, mask, counts, patches)
        sig = max(f["boot"][k], f["jack"][k])
        rows.append({"scale": g, "eta": f["est"][k], "eta_err": sig, "eta_up95": upper95(f["est"][k], sig)})
    return rows


def crossing(rows, level):
    """Scale below which eta = level is excluded at 95 % (log interpolation of the limit curve)."""
    xs = np.array([r["scale"] for r in rows if r["scale"] > 0])
    ls = np.array([r["eta_up95"] for r in rows if r["scale"] > 0])
    if ls[0] >= level:
        return "not excluded at the smallest scale"
    i = np.where((ls[:-1] < level) & (ls[1:] >= level))[0]
    if len(i) == 0:
        return f"excluded up to {xs[-1]:g} at least"
    i = i[0]
    t = (np.log(level) - np.log(ls[i])) / (np.log(ls[i + 1]) - np.log(ls[i]))
    return float(np.exp(np.log(xs[i]) + t * (np.log(xs[i + 1]) - np.log(xs[i]))))


def info_quantiles(T, w, mask, x):
    """r/R_v below which 10, 50, 90 % of the (marginal) information w T^2 lies."""
    info = np.where(mask, w * T**2, 0.0).ravel()
    xv = np.where(mask, x, np.inf).ravel()
    order = np.argsort(xv)
    cum = np.cumsum(info[order]) / info.sum()
    return [float(xv[order][min(np.searchsorted(cum, q), len(cum) - 1)]) for q in (0.1, 0.5, 0.9)]


# ------------------------------------------------------------------------------ main analysis
def analyse(data_dir, nboot=2000, npatch=30):
    d = load(data_dir)
    Rv, N = d["radius"], len(d["radius"])
    rng = np.random.default_rng(SEED)
    counts = rng.multinomial(N, np.full(N, 1.0 / N), size=nboot).astype(float)
    patches = kmeans_sky(d["ra"], d["dec"], npatch, rng)
    res = {"n_voids": N, "z_median": float(np.median(d["z"])), "Rv_median": float(np.median(Rv)),
           "Rv_range": [float(Rv.min()), float(Rv.max())], "nboot": nboot, "npatch": npatch,
           "omega_m_convention": OMEGA_M}

    # sanity of the reading
    inside = d["valid"] & (d["r"] >= EDGES[None, :-1]) & (d["r"] <= EDGES[None, 1:])
    res["frac_mean_radius_inside_bin"] = float(inside.sum() / d["valid"].sum())
    zsc = (d["E"] * np.sqrt(d["wsum"]))[d["valid"]]
    res["std_of_E_times_sqrt_weight"] = float(zsc.std())
    zfull = np.where(d["valid"], d["E"] * np.sqrt(d["wsum"]), np.nan)
    res["std_by_physical_bin"] = [float(np.nanstd(zfull[:, k])) if np.isfinite(zfull[:, k]).sum() > 20 else None
                                  for k in range(zfull.shape[1])]
    res["release_check"] = {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in check_release(d).items()}
    res["template_check"] = check_template_file(d["model"])

    Tvoid = template_void(Rv, d["model"])
    w, valid = d["wsum"], d["valid"]

    # main scan over the offset / size s
    scan = []
    for s in S_GRID:
        Te, Tm = template_eta(Rv, s), template_mass(Rv, s)
        f_eta = fit(np.array([Tvoid, Te]), d["E"], w, valid, counts, patches)
        f_eta_B = fit(np.array([Tvoid, Te]), d["B"], w, valid, counts, patches)
        f_M = fit(np.array([Tvoid, Tm]), d["E"], w, valid, counts, patches)
        sig = max(f_eta["boot"][1], f_eta["jack"][1])
        sigM = max(f_M["boot"][1], f_M["jack"][1])
        corr = float(np.corrcoef(f_eta["boot_samples"].T)[0, 1])
        scan.append({"s": s, "A": f_eta["est"][0], "A_err_boot": f_eta["boot"][0],
                     "eta": f_eta["est"][1], "eta_err_boot": f_eta["boot"][1], "eta_err_jack": f_eta["jack"][1],
                     "eta_err_shape": f_eta["shape"][1], "eta_up95": upper95(f_eta["est"][1], sig),
                     "corr_A_eta": corr,
                     "eta_Bmode": f_eta_B["est"][1], "eta_Bmode_err": f_eta_B["boot"][1],
                     "M": f_M["est"][1], "M_err_boot": f_M["boot"][1], "M_err_jack": f_M["jack"][1],
                     "M_up95": upper95(f_M["est"][1], sigM)})
    res["scan"] = scan

    # smooth void alone: weighted fit, the same by subsample, and the unweighted estimate of the release
    f_void = fit(np.array([Tvoid]), d["E"], w, valid, counts, patches)
    res["void_only"] = {"A": f_void["est"][0], "A_err_boot": f_void["boot"][0], "A_err_jack": f_void["jack"][0]}
    med_R = np.median(Rv)
    sub = {}
    for name, m in [("R_v below median", valid & (Rv[:, None] < med_R)), ("R_v above median", valid & (Rv[:, None] >= med_R)),
                    ("R_v > 40 Mpc/h", valid & (Rv[:, None] > 40)), ("r/R_v in 0.25-2.4", valid & (d["r"] / Rv[:, None] >= 0.25)
                                                                   & (d["r"] / Rv[:, None] < 2.4))]:
        f = fit(np.array([Tvoid]), d["E"], w, m, counts, patches)
        sub[name] = {"A": f["est"][0], "A_err": max(f["boot"][0], f["jack"][0])}
    rc = res["release_check"]
    E, eE, M = (np.array(rc[k]) for k in ("E", "eE", "model"))
    sub["unweighted, 9 bins (as published)"] = {"A": float((E * M / eE**2).sum() / (M**2 / eE**2).sum()),
                                                "A_err": float((M**2 / eE**2).sum() ** -0.5)}
    res["void_amplitude_variants"] = sub

    # robustness for the centred point (s = 0) and for s = 0.2
    rob = []
    lo = EDGES[None, :-1]
    med = np.median(Rv)
    variants = [("all bins", valid),
                ("R > 0.1 Mpc/h", valid & (lo >= 0.1)),
                ("R > 0.3 Mpc/h", valid & (lo >= 0.3)),
                ("R > 1 Mpc/h", valid & (lo >= 1.0)),
                ("R_v below median", valid & (Rv[:, None] < med)),
                ("R_v above median", valid & (Rv[:, None] >= med)),
                ("z below median", valid & (d["z"][:, None] < np.median(d["z"]))),
                ("z above median", valid & (d["z"][:, None] >= np.median(d["z"])))]
    for s in (0.0, 0.1, 0.2):
        Te = template_eta(Rv, s)
        for name, m in variants:
            f = fit(np.array([Tvoid, Te]), d["E"], w, m, counts, patches)
            sig = max(f["boot"][1], f["jack"][1])
            rob.append({"s": s, "variant": name, "eta": f["est"][1], "eta_err": sig, "eta_up95": upper95(f["est"][1], sig)})
        f = fit(np.array([Tvoid, Te]), d["E"], np.where(valid, 1.0, 0.0), valid, counts, patches)
        sig = max(f["boot"][1], f["jack"][1])
        rob.append({"s": s, "variant": "unweighted", "eta": f["est"][1], "eta_err": sig, "eta_up95": upper95(f["est"][1], sig)})
    res["robustness"] = rob

    # where the information on a centred point mass comes from
    Te = template_eta(Rv, 0.0)
    info_R = (np.where(valid, w, 0) * Te**2).sum(0)
    res["info_by_physical_bin"] = {"R_lo": EDGES[:-1].tolist(), "R_hi": EDGES[1:].tolist(),
                                   "fraction": (info_R / info_R.sum()).tolist()}
    x = d["r"] / Rv[:, None]
    info = np.where(valid, w, 0) * Te**2
    order = np.argsort(np.where(valid, x, np.inf), axis=None)
    cum = np.cumsum(info.ravel()[order]) / info.sum()
    xs = np.where(valid, x, np.inf).ravel()[order]
    res["info_x_quantiles"] = {q: float(xs[np.searchsorted(cum, q)]) for q in (0.1, 0.5, 0.9)}
    frac = info_R / info_R.sum()
    res["info_R_summary"] = (f"{100 * frac[EDGES[1:] <= 0.1].sum():.0f} % below 0.1 Mpc/h,"
                             f" {100 * frac[EDGES[1:] <= 1.0].sum():.0f} % below 1 Mpc/h")

    xbins = np.geomspace(0.005, 2.56, 10)
    res["radial"] = radial_estimates(d, xbins, counts)

    # two families (Gaussian size or offset s, uniform ball of radius c), several data selections
    medz = np.median(d["z"])
    sel = {"weighted, all voids": (w, valid),
           "unweighted": (np.where(valid, 1.0, 0.0), valid),
           "R_v above median": (w, valid & (Rv[:, None] >= med)),
           "R_v below median": (w, valid & (Rv[:, None] < med)),
           "R > 1 Mpc/h only": (w, valid & (lo >= 1.0)),
           "z below median": (w, valid & (d["z"][:, None] < medz)),
           "z above median": (w, valid & (d["z"][:, None] >= medz))}
    fam = {"gaussian s": (template_eta, [g for g in S_GRID if g > 0]), "ball c": (template_eta_ball, list(C_GRID))}
    xs_t = np.linspace(0, 2.6, 261)
    Tvoid_trunc = template_from_table(Rv, xs_t, RHO_MEAN * dsigma_table(lw12_truncated, xs_t))
    res["families"] = {}
    for fname, (make_T, grid) in fam.items():
        res["families"][fname] = {}
        for vname, (ww, mm) in sel.items():
            rows = limit_scan(d, make_T, grid, [Tvoid], ww, mm, counts, patches)
            res["families"][fname][vname] = {"rows": rows, "crossings": {k: crossing(rows, v) for k, v in LEVELS.items()}}
        for vname, Tv in [("void model: none", []), ("void model: LW12 truncated at R_v", [Tvoid_trunc]),
                          ("void model: both templates free", [Tvoid, Tvoid_trunc])]:
            rows = limit_scan(d, make_T, grid, Tv, w, valid, counts, patches)
            res["families"][fname][vname] = {"rows": rows, "crossings": {k: crossing(rows, v) for k, v in LEVELS.items()}}
        rows_B = limit_scan(d, make_T, grid, [Tvoid], w, valid, counts, patches, y=d["B"])
        res["families"][fname]["B-mode (null test)"] = {"rows": rows_B}
        res["families"][fname]["info_quantiles_r_over_Rv"] = {
            str(g): info_quantiles(make_T(Rv, g), w, valid, x) for g in grid}
    return res


def to_jsonable(o):
    if isinstance(o, dict):
        return {str(k): to_jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [to_jsonable(v) for v in o]
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, (np.floating, np.integer)):
        return o.item()
    return o


def report(res):
    rc = res["release_check"]
    print(f"voids: {res['n_voids']}, median z = {res['z_median']:.3f}, median R_v = {res['Rv_median']:.1f} Mpc/h,"
          f" range {res['Rv_range'][0]:.1f} to {res['Rv_range'][1]:.1f}")
    print(f"C1 mean pair radius inside its bin: {100 * res['frac_mean_radius_inside_bin']:.1f} % of entries;"
          f" std of Delta Sigma * sqrt(weight): {res['std_of_E_times_sqrt_weight']:.3f}; by physical bin:",
          " ".join("-" if v is None else f"{v:.2f}" for v in res["std_by_physical_bin"]))
    print(f"C2 published statistics (full sample, 9 bins): chi2_model = {rc['chi2_model']:.2f} (paper 8.35),"
          f" K = {rc['K']:.2f} (paper 17.44), chi2_null(B) = {rc['chi2_null_Bmode']:.2f} (paper 6.83)")
    for name, v in res["template_check"].items():
        print(f"C3 release template from the density profile, {name}: Omega_m = {v['Omega_m']:.3f},"
              f" rms residual = {100 * v['rms_residual_rel']:.2f} % of the peak")
    vo = res["void_only"]
    print(f"F0 smooth void alone: A = {vo['A']:.2f} +- {vo['A_err_boot']:.2f} (bootstrap), +- {vo['A_err_jack']:.2f} (jackknife)")
    for name, v in res["void_amplitude_variants"].items():
        print(f"   {name:34s}: A = {v['A']:+.2f} +- {v['A_err']:.2f}")
    print("F1 compact negative mass, joint fit with the smooth void (eta in units of rho_mean * void volume,"
          " M in 1e12 Msun/h):")
    for r in res["scan"]:
        print(f"   s = {r['s']:.2f}: eta = {r['eta']:+.2e} +- {r['eta_err_boot']:.1e} (boot) {r['eta_err_jack']:.1e} (jack)"
              f" {r['eta_err_shape']:.1e} (shape); eta < {r['eta_up95']:.2e} (95 %);"
              f" B-mode eta = {r['eta_Bmode']:+.1e} +- {r['eta_Bmode_err']:.1e};"
              f" M = {r['M']:+.2e} +- {max(r['M_err_boot'], r['M_err_jack']):.1e}, M < {r['M_up95']:.2e}; A = {r['A']:.2f}")
    print("F2 robustness:")
    for r in res["robustness"]:
        print(f"   s = {r['s']:.1f}, {r['variant']:18s}: eta = {r['eta']:+.2e} +- {r['eta_err']:.1e}, eta < {r['eta_up95']:.2e}")
    q = res["info_x_quantiles"]
    print(f"F3 information on a centred point mass: 10/50/90 % at r/R_v = {q[0.1]:.4f} / {q[0.5]:.4f} / {q[0.9]:.4f};"
          f" by physical radius: {res['info_R_summary']}")
    for fname, fam in res["families"].items():
        print(f"F5 family {fname}: 95 % limit on eta, and scale below which each level is excluded")
        main = fam["weighted, all voids"]["rows"]
        print("   " + "  ".join(f"{r['scale']:g}: {r['eta_up95']:.2g}" for r in main))
        for vname, v in fam.items():
            if vname in ("B-mode (null test)", "info_quantiles_r_over_Rv"):
                continue
            cr = v["crossings"]
            print(f"   {vname:20s}: " + "; ".join(f"{k} -> {c if isinstance(c, str) else round(c, 3)}" for k, c in cr.items()))
        bm = fam["B-mode (null test)"]["rows"]
        print("   B-mode eta/err: " + "  ".join(f"{r['scale']:g}: {r['eta'] / r['eta_err']:+.1f}" for r in bm))
        iq = fam["info_quantiles_r_over_Rv"]
        print("   information 10/50/90 % at r/R_v: " + "  ".join(f"{k}: {v[0]:.2f}/{v[1]:.2f}/{v[2]:.2f}" for k, v in iq.items()))
    print("F4 per radial bin (r/R_v): Delta Sigma/R_v [1e12 h^2 Msun/Mpc^3] and equivalent central mass eta:")
    for r in res["radial"]:
        print(f"   {r['x_lo']:.3f}-{r['x_hi']:.3f}: {r['dsigma_over_rv']:+.4f} +- {r['dsigma_over_rv_err']:.4f};"
              f" eta = {r['eta']:+.2e} +- {r['eta_err']:.1e}; B: {r['eta_Bmode']:+.1e} +- {r['eta_Bmode_err']:.1e}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="path to a clone of github.com/pmelchior/void-lensing")
    ap.add_argument("--out", default=".", help="folder for void_lensing_compact_bound.json")
    ap.add_argument("--nboot", type=int, default=2000)
    args = ap.parse_args()
    results = analyse(args.data, nboot=args.nboot)
    report(results)
    with open(os.path.join(args.out, "void_lensing_compact_bound.json"), "w") as fh:
        json.dump(to_jsonable(results), fh, indent=1)
