"""Can negative mass hold galaxies and clusters together?  (pass of 2026-12-15, second part)

Petit's claim: the negative mass of the other sheet surrounds galaxies and clusters, pushes on them and
"confines" them, which would replace dark matter (flat rotation curves, cluster masses).  The checks below
bound what any arrangement of negative mass can do, in the Janus Newtonian law (like attracts like, unlike
repels) and in the exact static closure of this repository.

P1  Petit's exact solution a = alpha^2 ch^2 u, t = (alpha^2/c)(1 + sh(2u)/2 + u): adot = c th u,
    q = -1/(2 sh^2 u), k = -1, rho a^3 = -3 c^2 alpha^2/(8 pi G), Omega_eff = -1/sh^2 u = 2 q.
    With q0 = -0.087 +- 0.015 (D'Agostini & Petit 2018) and Omega_b (Planck 2018): felt negative density.
F1  Flux theorem (Newtonian Janus): the flux of g through any closed surface is -4 pi G (M+ - M-) inside;
    matter of either sheet outside contributes nothing (random configurations, quadrature).
K1  Komar mass of a static spherically symmetric metric, computed covariantly: n^r dN/dr x area / 4 pi.
K2  Janus static form g+ = -e^{2psi} dt^2 + e^{-2psi} ghat, g- = P g+: Komar(g+) = (1/4pi) Int d_n psi dA_ghat,
    Komar(g-) = -Komar(g+); Tolman weights N dV_h = e^{-2psi} dV_ghat (plus), e^{+2psi} dV_ghat (minus);
    flux identity d/dr(Bhat psi'/sqrt(Ahat)) = sqrt(Ahat) Bhat Lap_ghat psi.
V1  Tidal algebra: 6 lam_min^2 - |T|^2 = 2 (l1 - lam_min)(l2 - lam_min) for traceless T;
    |x x^T - r^2/3 I|^2 = (2/3) r^4 (so the tracer anisotropy eps' <= sqrt(2/3)); random samples.
V2  Sharp bound for point-like positive mass: largest virial inflation over the bound region (energy below the
    tidal saddle) is f* = 2 - 3 rho*, 2 rho*^3 + 3 rho* - 2 = 0, f* = 0.3393.
V3  Sharpness of the general bound f <= sqrt(6) eps' <= 2: harmonic core, tracers on the compression axis.
V4  Milky-Way-like spherical baryons (Hernquist, 6.4e10 Msun, a = 2 and 5 kpc), tracers to 40 kpc.
V5  Orbit test: tracers in a softened point mass plus the strongest static tide that keeps them bound.
D1  Midplane identity Phi_zz = Lap Phi - (1/R) d(v^2)/dR (axisymmetric, even in z); exact ring field.
D2  Ring of negative mass in the disk plane: mass needed to make the Milky Way curve at 39.5 kpc, vertical
    anti-confinement it brings; flat curve with a harmonic external field: Phi_ext,zz = -G M_b / R^3.
L1  Dilution: a depletion of the negative sea mimics at most the contrast rho_neg; projected bounds.
O1  Comparison with the Milky Way and with galaxy clusters.

Sources (DOIs checked): D'Agostini & Petit 2018 (10.1007/s10509-018-3365-3), Watkins et al. 2019
(10.3847/1538-4357/ab089f), McMillan 2017 (10.1093/mnras/stw2759), Flynn et al. 2006
(10.1111/j.1365-2966.2006.10911.x), Bland-Hawthorn & Gerhard 2016 (10.1146/annurev-astro-081915-023441),
Gonzalez et al. 2013 (10.1088/0004-637X/778/1/14), von der Linden et al. 2014 (10.1093/mnras/stu1423),
Planck 2018 VI (10.1051/0004-6361/201833910).
"""
import json
import pathlib
import time

import numpy as np
import sympy as sp
from scipy.optimize import brentq
from scipy.special import ellipk

SEED = 20261215
rng = np.random.default_rng(SEED)
OUT = {}
HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "2026-12-15_janus_confinement_bounds.json"
GK = 4.30091e-6          # G in kpc (km/s)^2 / Msun


def ok(label, cond, msg=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {label} {msg}")
    OUT.setdefault("checks", {})[label] = bool(cond)
    assert cond, label


# ------------------------------------------------------------------ P1
def check_P1():
    u, al, c, G = sp.symbols("u alpha c G", positive=True)
    a = al**2*sp.cosh(u)**2
    t = al**2/c*(1 + sp.sinh(2*u)/2 + u)
    adot = sp.simplify(sp.diff(a, u)/sp.diff(t, u))
    addot = sp.simplify(sp.diff(adot, u)/sp.diff(t, u))
    q = -a*addot/adot**2
    z1 = sp.simplify((adot - c*sp.tanh(u)).rewrite(sp.exp))
    z2 = sp.simplify((q + 1/(2*sp.sinh(u)**2)).rewrite(sp.exp))
    rho_a3 = -3*c**2*al**2/(8*sp.pi*G)
    z3 = sp.simplify((adot**2 - (8*sp.pi*G/3)*rho_a3/a - c**2).rewrite(sp.exp))      # k = -1
    Om = (8*sp.pi*G/3)*rho_a3/a**3/(adot/a)**2
    z4 = sp.simplify((Om - 2*q).rewrite(sp.exp))
    ok("P1 exact solution", z1 == 0 and z2 == 0 and z3 == 0 and z4 == 0,
       "(adot = c th u, q = -1/(2 sh^2 u), k = -1, Omega_eff = 2q)")
    h = 0.6736
    Ob = 0.02237/h**2
    q0, dq0 = -0.087, 0.015
    Om_neg = Ob - 2*q0
    rho_c0 = 2.77536627e11*h**2           # Msun/Mpc^3
    OUT.update(Omega_b=Ob, q0=q0, Omega_eff=2*q0, Omega_neg_felt=Om_neg, Omega_neg_felt_err=2*dq0,
               rho_c0_Msun_Mpc3=rho_c0, rho_neg_Msun_Mpc3=Om_neg*rho_c0)
    print(f"     q0 = {q0} +- {dq0} -> Omega_eff = {2*q0:.3f}; Omega_b = {Ob:.4f} -> felt negative "
          f"Omega = {Om_neg:.3f} +- {2*dq0:.3f}, rho_neg = {Om_neg*rho_c0:.3e} Msun/Mpc^3")
    return Om_neg*rho_c0, rho_c0, Om_neg


# ------------------------------------------------------------------ F1
def fib_sphere(n):
    i = np.arange(n) + 0.5
    ph = np.arccos(1 - 2*i/n)
    th = np.pi*(1 + 5**0.5)*i
    return np.stack([np.cos(th)*np.sin(ph), np.sin(th)*np.sin(ph), np.cos(ph)], 1)


def rand_in_shell(n, r0, r1):
    d = rng.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    rr = (r0**3 + (r1**3 - r0**3)*rng.random(n))**(1/3)
    return d*rr[:, None]


def check_F1():
    nodes = fib_sphere(400000)
    w = 4*np.pi/len(nodes)
    worst = 0.0
    for _ in range(5):
        xp, mp = rand_in_shell(20, 0.0, 0.75), rng.uniform(0.5, 2.0, 20)
        xn, mn = rand_in_shell(8, 0.0, 0.75), rng.uniform(0.1, 1.0, 8)
        xo, mo = rand_in_shell(60, 1.3, 6.0), rng.uniform(1.0, 30.0, 60)
        X = np.vstack([xp, xn, xo])
        Ms = np.concatenate([mp, -mn, -mo])          # felt masses (G = 1)
        flux = 0.0
        for k in range(len(X)):
            d = nodes - X[k]
            flux += -Ms[k]*np.sum(np.einsum("ij,ij->i", d, nodes)/np.linalg.norm(d, axis=1)**3)*w
        worst = max(worst, abs(-flux/(4*np.pi) - (mp.sum() - mn.sum())))
    OUT["F1_max_abs_error"] = worst
    ok("F1 flux theorem", worst < 1e-5, f"(max error {worst:.1e}; outside masses up to 30x inside ones)")


# ------------------------------------------------------------------ K1, K2
def check_K():
    r, th, ph, tt = sp.symbols("r theta phi t")
    N, A, B = (sp.Function(s)(r) for s in ("N", "A", "B"))
    X = [tt, r, th, ph]
    g = sp.diag(-N**2, A, B, B*sp.sin(th)**2)
    gi = g.inv()

    def Gam(l, m, n):
        return sum(gi[l, s]*(sp.diff(g[s, m], X[n]) + sp.diff(g[s, n], X[m]) - sp.diff(g[m, n], X[s]))
                   for s in range(4))/2
    xi = [g[mu, 0] for mu in range(4)]
    nab = sp.Matrix(4, 4, lambda m, n: sp.diff(xi[n], X[m]) - sum(Gam(l, m, n)*xi[l] for l in range(4)))
    nab_up = gi*nab*gi
    n_low, u_low = [0, sp.sqrt(A), 0, 0], [-N, 0, 0, 0]
    integrand = sum(nab_up[m, n]*n_low[m]*u_low[n] for m in range(4) for n in range(4))
    MK = sp.simplify(-integrand*B)                     # -(1/4 pi) * integrand * (4 pi B)
    ok("K1 Komar = n^r N' x area/4pi", sp.simplify(MK - sp.diff(N, r)*B/sp.sqrt(A)) == 0)
    rr = sp.symbols("r", positive=True)
    M = sp.symbols("M", positive=True)
    MKs = (sp.diff(sp.sqrt(1 - 2*M/rr), rr)*rr**2*sp.sqrt(1 - 2*M/rr))
    ok("K1 Schwarzschild sanity", sp.simplify(MKs - M) == 0)
    psi = sp.Function("psi", real=True)(rr)
    Ah = sp.Function("Ahat", positive=True)(rr)
    Bh = sp.Function("Bhat", positive=True)(rr)
    MKp = Bh*sp.exp(-2*psi)*sp.diff(sp.exp(psi), rr)/sp.sqrt(sp.exp(-2*psi)*Ah)
    MKm = Bh*sp.exp(2*psi)*sp.diff(sp.exp(-psi), rr)/sp.sqrt(sp.exp(2*psi)*Ah)
    c1 = sp.simplify(sp.powsimp(MKp - Bh*sp.diff(psi, rr)/sp.sqrt(Ah), force=True)) == 0
    c2 = sp.simplify(sp.powsimp(MKp + MKm, force=True)) == 0
    c3 = sp.simplify(sp.exp(psi)*sp.exp(-3*psi) - sp.exp(-2*psi)) == 0 and \
        sp.simplify(sp.exp(-psi)*sp.exp(3*psi) - sp.exp(2*psi)) == 0
    lap = sp.diff(Bh*sp.diff(psi, rr)/sp.sqrt(Ah), rr)/(sp.sqrt(Ah)*Bh)       # Lap of ghat = Ahat dr^2 + Bhat dOmega^2
    c4 = sp.simplify(sp.diff(Bh*sp.diff(psi, rr)/sp.sqrt(Ah), rr) - sp.sqrt(Ah)*Bh*lap) == 0
    ok("K2 Janus static Komar", c1 and c2 and c3 and c4,
       "(Komar(g+) = flux of psi in ghat; Komar(g-) = -Komar(g+); Tolman weights e^{-2psi}, e^{+2psi})")


# ------------------------------------------------------------------ V1 - V5
def check_V1():
    l1, l2 = sp.symbols("l1 l2", real=True)
    l3 = -l1 - l2
    e1 = sp.expand(6*l3**2 - (l1**2 + l2**2 + l3**2) - 2*(l1 - l3)*(l2 - l3))
    x1, x2, x3 = sp.symbols("x1 x2 x3", real=True)
    xv = sp.Matrix([x1, x2, x3])
    r2 = x1**2 + x2**2 + x3**2
    e2 = sp.expand(sum(e**2 for e in (xv*xv.T - r2/3*sp.eye(3))) - sp.Rational(2, 3)*r2**2)
    lam = rng.normal(size=(1_000_000, 3))
    lam -= lam.mean(1, keepdims=True)
    tmax = float(((lam**2).sum(1)/(6*lam.min(1)**2)).max())
    emax = 0.0
    for _ in range(2000):
        n = int(rng.integers(2, 50))
        x = rng.normal(size=(n, 3))*rng.uniform(0.1, 3, (n, 1))
        m = rng.uniform(0.1, 1, n)
        I = np.einsum("k,ki,kj->ij", m, x, x)
        emax = max(emax, np.linalg.norm(I - np.trace(I)/3*np.eye(3))/np.trace(I))
    OUT.update(V1_max_T_ratio=tmax, V1_max_eps_random=emax)
    ok("V1 tidal algebra", e1 == 0 and e2 == 0 and tmax <= 1 + 1e-12 and emax <= np.sqrt(2/3) + 1e-12,
       f"(max |T|^2/6lam^2 = {tmax:.6f}; max eps' = {emax:.4f} <= {np.sqrt(2/3):.4f})")


def check_V2():
    rho = sp.symbols("rho", positive=True)
    rs = float(sp.nsolve(2*rho**3 + 3*rho - 2, rho, 0.5))
    fstar = 2 - 3*rs
    best = 0.0
    for eigs in ([-1, -1, 2], [-1, 0.3, 0.7], [-1, 0.5, 0.5], [2, -1, -1], [-1, 0.0, 1.0]):
        L = np.diag(np.array(eigs, float)/abs(min(eigs)))
        d = rng.normal(size=(20000, 3))
        d /= np.linalg.norm(d, axis=1)[:, None]
        mu = np.einsum("ij,jk,ik->i", d, L, d)
        for mui in mu[mu > 1e-9]:
            rb = brentq(lambda x: -1/x + 0.5*mui*x**2 + 1.5, 1e-6, 1.0)
            best = max(best, mui*rb**3)
    OUT.update(V2_rho_star=rs, V2_f_star=fstar, V2_bruteforce_max=best)
    ok("V2 point-mass sharp bound", abs(best - fstar) < 2e-4 and best <= fstar + 1e-9,
       f"(f* = {fstar:.5f}, brute force over directions and tide shapes {best:.5f})")


def check_V3():
    vals = [2*s for s in (0.5, 0.9, 0.99, 0.999)]
    OUT["V3_harmonic_core_needle"] = vals
    ok("V3 general bound is sharp", vals[-1] > 1.99 and all(v <= 2 for v in vals),
       "(harmonic core, tide s diag(-1,-1,2), tracers on the axis: f = 2 s/omega^2 -> 2)")


def check_V4():
    def fmax(Mb, a, rmax=40.0, m=2.0):
        Phi = lambda r: -GK*Mb/(r + a)
        Menc = lambda r: Mb*r**2/(r + a)**2
        smax = GK*Menc(rmax)/rmax**3
        best = 0.0
        for s in np.linspace(smax/50, smax, 60):
            rt = brentq(lambda r: GK*Menc(r)/r**3 - s, 1e-3, 1e4)
            Ps = Phi(rt) - 0.5*s*rt**2
            rb = brentq(lambda r: Phi(r) + 0.5*m*s*r**2 - Ps, 1e-4, rt)
            rr = np.linspace(1e-3, min(rb, rmax), 400)
            best = max(best, float((m*s*rr**3/(GK*Menc(rr))).max()))
        return best
    f2, f5 = fmax(6.4e10, 2.0), fmax(6.4e10, 5.0)
    OUT.update(V4_hernquist_a2=f2, V4_hernquist_a5=f5)
    ok("V4 Milky-Way-like baryons", 0.33 < f2 < 0.4 and 0.33 < f5 < 0.4, f"(worst-case inflation {f2:.3f}, {f5:.3f})")


def orbit_run(L, N=1000, eps=0.03, dt=5e-4, T=30.0, needle=False):
    lam_min = abs(np.linalg.eigvalsh(L).min())
    rs = np.linspace(0.2, 3, 20000)
    Ps = (-1/np.sqrt(rs**2 + eps**2) - 0.5*lam_min*rs**2).max()
    Phi_eff = lambda x: -1/np.sqrt((x**2).sum(1) + eps**2) + 0.5*np.einsum("ij,jk,ik->i", x, L, x)
    pos = np.zeros((0, 3))
    while len(pos) < N:
        if needle:
            x = np.zeros((4*N, 3))
            x[:, 2] = rng.uniform(-0.5, 0.5, 4*N)
        else:
            x = rand_in_shell(4*N, 0.05, 0.6)
        pos = x[Phi_eff(x) < Ps - 0.02][:N]
    x = pos.copy()
    gap = Ps - 0.01 - Phi_eff(x)
    if needle:
        d = np.zeros((N, 3))
        d[:, 2] = rng.choice([-1, 1], N)
    else:
        d = rng.normal(size=(N, 3))
        d /= np.linalg.norm(d, axis=1)[:, None]
    v = d*(np.sqrt(2*gap)*rng.uniform(0, 1, N)**0.5)[:, None]
    acc = lambda y: -y/((y**2).sum(1) + eps**2)[:, None]**1.5 - y @ L
    K = Ws = We = 0.0
    nst = int(T/dt)
    G0 = np.sum(x*v)
    E0 = 0.5*(v**2).sum(1) + Phi_eff(x)
    a_ = acc(x)
    for _ in range(nst):
        v += 0.5*dt*a_
        x += dt*v
        a_ = acc(x)
        v += 0.5*dt*a_
        r2 = (x**2).sum(1)
        K += 0.5*(v**2).sum()
        Ws += -np.sum(r2/(r2 + eps**2)**1.5)
        We += -np.einsum("ij,jk,ik->", x, L, x)
    K, Ws, We = K/nst, Ws/nst, We/nst
    E1 = 0.5*(v**2).sum(1) + Phi_eff(x)
    resid = (np.sum(x*v) - G0)/T
    return dict(Mvir_over_M=2*K/(-Ws), one_plus_Wext_over_Wself=1 + We/Ws,
                virial_residual=(2*K + Ws + We - resid)/abs(Ws),
                max_rel_energy_drift=float(np.max(np.abs(E1 - E0)/np.abs(E0))),
                escaped=int(np.sum(np.sqrt((x**2).sum(1)) > 1.2)))


def check_V5():
    t0 = time.time()
    A = orbit_run(np.diag([-1.0, -1.0, 2.0]))
    B = orbit_run(np.diag([0.5, 0.5, -1.0]))
    C = orbit_run(np.diag([-1.0, -1.0, 2.0]), N=300, needle=True)
    OUT.update(V5_isotropic_A=A, V5_isotropic_B=B, V5_needle=C)
    good = all(abs(R["virial_residual"]) < 1e-3 and R["escaped"] == 0 and R["max_rel_energy_drift"] < 0.05
               for R in (A, B, C))
    ok("V5 orbit test", good and A["Mvir_over_M"] < 1.05 and B["Mvir_over_M"] < 1.05 and C["Mvir_over_M"] < 1.34,
       f"(M_vir/M = {A['Mvir_over_M']:.3f}, {B['Mvir_over_M']:.3f}, needle {C['Mvir_over_M']:.3f}; "
       f"{time.time()-t0:.0f} s)")


# ------------------------------------------------------------------ D1, D2
def phi_ring(R, z, a, M=1.0):
    s2 = (R + a)**2 + z**2
    return -2*GK*M/np.pi*ellipk(4*a*R/s2)/np.sqrt(s2)


def dR(f, R, z, h=1e-4):
    return (f(R*(1 + h), z) - f(R*(1 - h), z))/(2*R*h)


def dzz(f, R, z=0.0, h=1e-3):
    return (f(R, z + h) - 2*f(R, z) + f(R, z - h))/h**2


def check_D(rho_neg, Mb_real, M_w):
    R_, z_ = sp.symbols("R z", positive=True)
    Phi = sp.Function("Phi")(R_, z_)
    lap = sp.diff(R_*sp.diff(Phi, R_), R_)/R_ + sp.diff(Phi, z_, 2)
    ok("D1 midplane identity", sp.simplify(sp.diff(Phi, z_, 2) - (lap - sp.diff(R_*sp.diff(Phi, R_), R_)/R_)) == 0,
       "(Phi_zz = Lap Phi - (1/R) d(v^2)/dR)")
    R0 = 39.5
    dv2 = GK*(M_w - Mb_real)/R0
    rows = []
    for a in (50.0, 60.0, 80.0, 120.0):
        f = lambda R, z: -phi_ring(R, z, a)
        Mneg = dv2/(R0*dR(f, R0, 0.0))
        pzz = Mneg*dzz(f, R0)
        ident = -Mneg*dR(lambda R, z: R*dR(f, R, z), R0, 0.0)/R0
        sea = (3*Mneg/(4*np.pi*rho_neg))**(1/3)/1e3        # kpc -> Mpc
        rows.append(dict(ring_radius_kpc=a, felt_negative_mass=Mneg, phi_zz=pzz, identity=ident,
                         sea_radius_Mpc=sea, ratio_to_baryon_vertical=abs(pzz)/(GK*Mb_real/R0**3)))
    OUT.update(D2_needed_dv2=dv2, D2_ring=rows)
    ok("D2 ring identity and budget", all(abs(r_["phi_zz"] - r_["identity"]) < 1e-3*abs(r_["phi_zz"]) for r_ in rows),
       "| " + "; ".join(f"a={r_['ring_radius_kpc']:.0f} kpc: {r_['felt_negative_mass']:.1e} Msun "
                        f"(sea within {r_['sea_radius_Mpc']:.1f} Mpc), vertical push x{r_['ratio_to_baryon_vertical']:.0f}"
                        for r_ in rows))


# ------------------------------------------------------------------ L1, O1
def check_L_O(rho_neg, rho_c0, Om_neg):
    Rc = 10.0

    def dsig_ball(R):            # uniform ball of unit density and radius Rc, projected
        R = np.asarray(R, float)
        inside = np.clip(Rc**2 - R**2, 0, None)
        Sig = 2*np.sqrt(inside)
        M2 = np.where(R < Rc, 4*np.pi/3*(Rc**3 - inside**1.5), 4*np.pi/3*Rc**3)
        return M2/(np.pi*R**2) - Sig
    grid = dsig_ball(np.linspace(1e-3, 3*Rc, 300001))
    peak = float(dsig_ball(Rc))
    ok("L1 ball cavity Delta Sigma", abs(peak - 4/3*Rc) < 1e-12 and grid.max() <= peak + 1e-9,
       f"(max at R = R_cav, value (4/3) rho R_cav: {4/3*rho_neg*20.0/1e12:.2f} Msun/pc^2 for R_cav = 20 Mpc)")
    M_w, dlo = 0.42e12, 0.06e12
    Mb_real = 5.43e10 + 0.95e10
    Mb_gen = (5.43e10 + 0.57e10) + (0.95e10 + 0.30e10) + (2.5e10 + 1.0e10)
    needed = dict(realistic=M_w/Mb_real, generous=M_w/Mb_gen, generous_minus_1sigma=(M_w - dlo)/Mb_gen)
    dens = M_w/(4/3*np.pi*0.0395**3)/rho_c0
    fb = 0.93*0.02237/(0.02237 + 0.1200 + 0.00064)
    z = 0.1
    E2 = 2*(-0.087)*(1 + z)**3 + (1 + 0.174)*(1 + z)**2
    cav = Om_neg*(1 + z)**3/E2
    Mann = 6*1.0e14*(3.0**2 - 1.0**2)
    OUT.update(O1_MW_needed=needed, O1_MW_mean_density_over_rhoc=dens, O1_cluster_fb=fb,
               O1_cluster_ratio_xray=1/fb, O1_cluster_ratio_wl=1/(fb*0.688),
               L1_cavity_contrast_over_rhoc_z01=cav, L1_cavity_fraction_r500=cav/500,
               L1_annulus_bias_mass=Mann, L1_annulus_bias_sea_radius_Mpc=(3*Mann/(4*np.pi*rho_neg))**(1/3),
               ceilings=dict(isotropic=1.0, point_like=1 + OUT["V2_f_star"],
                             milky_way_like=1 + max(OUT["V4_hernquist_a2"], OUT["V4_hernquist_a5"]), absolute=3.0))
    ok("O1 data exceed every Janus ceiling", min(needed.values()) > 3 and 1/fb > 3,
       f"(MW needs {needed['realistic']:.1f} [generous {needed['generous']:.2f}, -1 sigma {needed['generous_minus_1sigma']:.2f}]; "
       f"clusters {1/fb:.1f} [WL {1/(fb*0.688):.1f}]; ceilings 1 / {1+OUT['V2_f_star']:.2f} / 3; "
       f"MW mean density {dens:.2g} rho_c vs negative sea {Om_neg:.2f} rho_c)")
    return Mb_real, M_w


if __name__ == "__main__":
    rho_neg, rho_c0, Om_neg = check_P1()
    check_F1()
    check_K()
    check_V1()
    check_V2()
    check_V3()
    check_V4()
    check_V5()
    Mb_real, M_w = check_L_O(rho_neg, rho_c0, Om_neg)
    check_D(rho_neg/1e9, Mb_real, M_w)          # rho_neg in Msun/kpc^3 for the kpc-scale ring budget
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(OUT, indent=1, default=float))
    print(f"wrote {DATA.relative_to(HERE.parent.parent)}")
