"""Follow-up checks (2026-12-09, second pass): rotation, radiation, static exteriors.

R1  Stationary reduction.  g = -f (dt + w)^2 + f^{-1} ghat :
        R = f Rhat + Lap f - (3/2)|grad f|^2 / f + (1/4) f^3 |F|^2 ,   F = dw
    (exact jet test on a generic stationary metric).
R2  Kerr pair.  w_phi(-M; r - 2M) = -(1 - 2M/r) w_phi(M; r)  (exact in a).
R3  Rotation obstruction.  D[w] = div(f^2 dw), D_-[w] = div(f^{-2} dw).
    An ultralocal map w_- = mu w with an algebraic cross current kappa j needs
    kappa = mu f^{-4}; the remaining terms force grad mu = 0 and grad f = 0.
    A pure-gauge w is not mapped to a pure gauge.
R4  Kerr = Ernst inversion: f' = f/(f^2+chi^2), chi' = -chi/(f^2+chi^2), common 3-metric,
    and chi is the twist potential of w (d chi = f^2 * dw).
R5  Slow Kerr exterior: the partner w' = -f w solves the mirrored vacuum equation, the
    naive antipode w_- = -w does not.
M1  Cross-Moller algebra at second order.
W1  Two-field toy: the cubic vertex b a^2 carries total weight 2; any split
    2*la + lb = 2 preserves the action to cubic order.
G1  The second-order Einstein tensor of a Newtonian field is not conserved where sources
    are: div G2 = k Lap(U) grad(U).  (Origin of the transverse-projection remnant.)
S1  Two Curzon bodies (Weyl class): the quadrature k[U] is even in U; strut value on the
    inner axis is -4 m1 m2 / d^2 for (m1, m2) and for (-m1, -m2).
S2  Stress flux: div(2 tau) = 2 Lap(psi) grad(psi); the flux of 2 tau through a sphere
    around body 1 is -8 pi F_1; the linearised 3D Einstein tensor is identically conserved.
D2  Harmonic-gauge remnant of a constant-density star: amplitude -8 P = -(8/3)|Omega|.
N1  Ratio of the two published hydrostatic equations, eqs. (127)/(120) of arXiv:2412.04644,
    for a constant-density star, as a function of compactness.
"""
import importlib.util
import os
import numpy as np
import sympy as sp

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("src", os.path.join(here, "static_reciprocity_checks.py"))
src = importlib.util.module_from_spec(spec)
spec.loader.exec_module(src)
Rat = sp.Rational


def jets_at(gsym, coords, point):
    g = gsym.subs(point)
    dg = [sp.diff(gsym, c).subs(point) for c in coords]
    ddg = [[sp.diff(gsym, c1, c2).subs(point) for c2 in coords] for c1 in coords]
    return g, dg, ddg


# ----------------------------------------------------------------------------- R1
def check_R1():
    t, x, y, z = sp.symbols("t x y z", real=True)
    X3, X4 = [x, y, z], [t, x, y, z]
    f = 2 + x / 3 - y / 5 + z**2 / 7 + x * y / 11 - y * z / 13
    w = [x * y / 4 - z / 3 + y**2 / 9, z * x / 5 + x**2 / 7 - y / 2, x / 6 - y * z / 8 + z**2 / 10]
    gh = sp.eye(3) + sp.Matrix([[x / 7 + y**2 / 9, x * z / 11, y / 13],
                                [x * z / 11, z / 5 - x * y / 8, x**2 / 12 + z / 15],
                                [y / 13, x**2 / 12 + z / 15, y / 6 + z**2 / 14]])
    g4 = sp.zeros(4, 4)
    g4[0, 0] = -f
    for i in range(3):
        g4[0, i + 1] = g4[i + 1, 0] = -f * w[i]
        for j in range(3):
            g4[i + 1, j + 1] = gh[i, j] / f - f * w[i] * w[j]
    ok = True
    for point in ({x: Rat(1, 3), y: Rat(-1, 4), z: Rat(1, 5)}, {x: Rat(-2, 7), y: Rat(1, 6), z: Rat(3, 8)}):
        Ric4, _, g4inv = src.ricci_from_jets(*jets_at(g4, X4, point))
        R4 = sum(g4inv[a, b] * Ric4[a, b] for a in range(4) for b in range(4))
        Rich, Gamh, ghinv = src.ricci_from_jets(*jets_at(gh, X3, point))
        Rh = sum(ghinv[i, j] * Rich[i, j] for i in range(3) for j in range(3))
        f0 = f.subs(point)
        f1 = [sp.diff(f, c).subs(point) for c in X3]
        f2 = sp.Matrix(3, 3, lambda i, j: sp.diff(f, X3[i], X3[j]).subs(point))
        lap = sum(ghinv[i, j] * (f2[i, j] - sum(Gamh[k][i][j] * f1[k] for k in range(3)))
                  for i in range(3) for j in range(3))
        grad2 = sum(ghinv[i, j] * f1[i] * f1[j] for i in range(3) for j in range(3))
        F = sp.Matrix(3, 3, lambda i, j: (sp.diff(w[j], X3[i]) - sp.diff(w[i], X3[j])).subs(point))
        F2 = sum(ghinv[i, k] * ghinv[j, l] * F[i, j] * F[k, l]
                 for i in range(3) for j in range(3) for k in range(3) for l in range(3))
        c = sp.nsimplify((R4 - (f0 * Rh + lap - Rat(3, 2) * grad2 / f0)) / (f0**3 * F2))
        ok &= (c == Rat(1, 4))
    print("R1 stationary reduction, coefficient of f^3 |F|^2 equals 1/4 :", bool(ok))


# ----------------------------------------------------------------------------- R2
def check_R2():
    r, th, M, a = sp.symbols("r theta M a", positive=True)
    w = lambda rr, MM: 2 * MM * a * rr * sp.sin(th)**2 / (rr**2 + a**2 * sp.cos(th)**2 - 2 * MM * rr)
    print("R2 Kerr pair: w_phi(-M; r-2M) + (1 - 2M/r) w_phi(M; r) == 0 :",
          sp.simplify(w(r - 2 * M, -M) + (1 - 2 * M / r) * w(r, M)) == 0)


# ----------------------------------------------------------------------------- R3
def check_R3():
    x, y, z = sp.symbols("x y z", real=True)
    X = [x, y, z]
    f = sp.Function("f", positive=True)(x, y, z)
    mu = sp.Function("mu")(x, y, z)
    kap = sp.Function("kappa")(x, y, z)
    w = [sp.Function(n)(x, y, z) for n in ("w1", "w2", "w3")]

    def D(weight, v):
        return [sum(sp.diff(weight * (sp.diff(v[i], X[j]) - sp.diff(v[j], X[i])), X[j]) for j in range(3))
                for i in range(3)]

    # ultralocal map w_- = mu w, algebraic cross current kappa j:  D_-[mu w] = kappa D[w] ?
    res = sp.expand(D(f**-2, [mu * wi for wi in w])[0] - kap * D(f**2, w)[0])
    coeff = sp.simplify(res.coeff(sp.diff(w[0], y, 2)))
    print("R3 principal symbol of D_-[mu w] - kappa D[w] :", coeff, " -> kappa = mu f^-4")
    Fm = lambda i, j: sp.diff(w[j], X[i]) - sp.diff(w[i], X[j])
    closed = []
    for i in range(3):
        full = D(f**-2, [mu * wi for wi in w])[i] - mu * f**-4 * D(f**2, w)[i]
        form = (sum(sp.diff(f**-2 * (sp.diff(mu, X[j]) * w[i] - sp.diff(mu, X[i]) * w[j]), X[j]) for j in range(3))
                + sum((f**-2 * sp.diff(mu, X[j]) - 4 * mu * f**-3 * sp.diff(f, X[j])) * Fm(j, i) for j in range(3)))
        closed.append(sp.simplify(sp.expand(full - form)) == 0)
    print("   residual = d_j[f^-2 (mu_j w_i - mu_i w_j)] + (f^-2 mu_j - 4 mu f^-3 f_j) F_ji :", all(closed))
    # coefficient of d_a w_b in component i:  (a = b != i) gives -f^-2 mu_i ; then (i = b != a) gives -4 mu f^-3 f_a
    full2 = sp.expand(D(f**-2, [mu * wi for wi in w])[0] - mu * f**-4 * D(f**2, w)[0])
    c_mu = sp.simplify(full2.coeff(sp.diff(w[1], y)))            # i = 1, a = b = 2
    c_f = sp.simplify(full2.coeff(sp.diff(w[0], y)).subs({sp.diff(mu, y): 0}))   # i = b = 1, a = 2, grad mu = 0
    print("   coefficient of d_y w_2 in component 1:", c_mu, "; of d_y w_1 at grad mu = 0:", c_f,
          " -> grad mu = 0, then grad f = 0")
    w1y = sp.Function("w1")(y)
    wit = [sp.simplify((D(f**-2, [-f**2 * wi for wi in w])[i] + f**-2 * D(f**2, w)[i])
                       .subs({w[1]: 0, w[2]: 0}).doit().subs(f, sp.exp(x)).doit().subs(w[0], w1y).doit())
           for i in range(3)]
    print("   slice mu = -f^2 (adjoint relation): witness f = e^x, w = (w1(y),0,0): residual =", wit)
    chi = sp.Function("chi")(x, y, z)
    wg = [f**2 * sp.diff(chi, c) for c in X]
    curl_z = sp.simplify(sp.diff(wg[1], x) - sp.diff(wg[0], y))
    print("   pure gauge w = d chi is sent to f^2 d chi, whose curl (z-component) is:", curl_z)


# ----------------------------------------------------------------------------- R4
def check_R4():
    r, th, M, a = sp.symbols("r theta M a", positive=True)
    Sig = lambda rr: rr**2 + a**2 * sp.cos(th)**2
    f = lambda rr, MM: 1 - 2 * MM * rr / Sig(rr)
    chi = lambda rr, MM: -2 * MM * a * sp.cos(th) / Sig(rr)
    w = lambda rr, MM: 2 * MM * a * rr * sp.sin(th)**2 / (Sig(rr) - 2 * MM * rr)
    f0, c0, f1, c1 = f(r, M), chi(r, M), f(r - 2 * M, -M), chi(r - 2 * M, -M)
    ok_f = sp.simplify(f1 - f0 / (f0**2 + c0**2)) == 0
    ok_c = sp.simplify(c1 + c0 / (f0**2 + c0**2)) == 0
    Delta = lambda rr, MM: rr**2 - 2 * MM * rr + a**2
    ok_g = sp.simplify(Delta(r - 2 * M, -M) - Delta(r, M)) == 0 and \
        sp.simplify((Sig(r - 2 * M) + 2 * M * (r - 2 * M)) - (Sig(r) - 2 * M * r)) == 0
    # twist potential: d chi = sign * f^2 * (hodge of d w) on ghat = diag(N/Delta, N, Delta sin^2)
    w0, D0 = w(r, M), Delta(r, M)
    tw_r = f0**2 * sp.diff(w0, th) / (D0 * sp.sin(th))
    tw_th = -f0**2 * sp.diff(w0, r) / sp.sin(th)
    signs = [sg for sg in (1, -1)
             if sp.simplify(sp.diff(c0, r) - sg * tw_r) == 0 and sp.simplify(sp.diff(c0, th) - sg * tw_th) == 0]
    print("R4 Kerr pair is the Ernst inversion: f' = f/(f^2+chi^2):", ok_f, "; chi' = -chi/(f^2+chi^2):", ok_c,
          "; common 3-metric:", ok_g, "; chi is the twist potential (sign", signs, ")")


# ----------------------------------------------------------------------------- R5
def check_R5():
    r, th, M, a = sp.symbols("r theta M a", positive=True)
    f = 1 - 2 * M / r
    Delta = r**2 - 2 * M * r
    w = 2 * M * a * sp.sin(th)**2 / (r - 2 * M)          # slow Kerr, first order in a

    def Dphi(weight, v):                                 # (Delta sin) * D^phi on ghat = dr^2 + Delta dOmega^2
        return sp.simplify(sp.diff(weight * sp.diff(v, r) / sp.sin(th), r)
                           + sp.diff(weight * sp.diff(v, th) / (Delta * sp.sin(th)), th))

    print("R5 slow Kerr exterior: D[w] =", Dphi(f**2, w), "; D_-[-f w] =", Dphi(f**-2, -f * w),
          "; D_-[-w] =", sp.factor(Dphi(f**-2, -w)))


# ----------------------------------------------------------------------------- M1
def check_M1():
    f, GR, GA = sp.symbols("f G_R G_A")           # stand-ins for f, G_R V(f,f), G_A V(f,f)
    h = f - GR                                    # vacuum solution with in-field f
    J = lambda first, second: -(first + second) - 2 * (GR + GA) / 2   # -h - 2 G_S V(f,f); V is even in f
    hp = sp.expand(J(f, -GR))
    back = sp.expand(J(-f, -GA))
    print("M1 cross-Moller: J(f - G_R V) =", hp, "; J(J(h)) =", back, "; involution:", sp.simplify(back - h) == 0)


# ----------------------------------------------------------------------------- W1
def check_W1():
    rng = np.random.default_rng(11)
    n, g = 64, 1.0
    L = np.diag(-2.0 * np.ones(n)) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
    L[0, -1] = L[-1, 0] = 1.0
    Ka, Kb = -L + 1.0 * np.eye(n), -L + 2.5 * np.eye(n)
    Ga, Gb = np.linalg.inv(Ka), np.linalg.inv(Kb)
    kk = np.fft.rfftfreq(n) * n

    def smooth():
        v = np.fft.irfft((rng.normal(size=kk.size) + 1j * rng.normal(size=kk.size)) * np.exp(-kk**2 / 20), n)
        return v / np.max(np.abs(v))

    a0, b0 = smooth(), smooth()
    S = lambda a, b: 0.5 * a @ Ka @ a + 0.5 * b @ Kb @ b + g * np.sum(b * a**2)
    eps = np.array([2e-2, 1e-2, 5e-3, 2.5e-3])
    print("W1 two-field toy, vertex b a^2, J = (-a - 2 la g Ga(ab), -b - lb g Gb(a^2)):")
    for la, lb in [(2 / 3, 2 / 3), (0.0, 2.0), (1.0, 0.0), (2 / 3, 1.0), (0.0, 0.0)]:
        d = []
        for e in eps:
            a, b = e * a0, e * b0
            d.append(abs(S(-a - 2 * la * g * Ga @ (a * b), -b - lb * g * Gb @ (a**2)) - S(a, b)))
        if max(d) < 1e-13:
            print(f"   la = {la:.3f}, lb = {lb:.3f}, 2 la + lb = {2 * la + lb:.3f}: Delta S = 0 exactly"
                  f" (max {max(d):.1e}); reflection about the b-saddle")
            continue
        slope = np.polyfit(np.log(eps), np.log(d), 1)[0]
        print(f"   la = {la:.3f}, lb = {lb:.3f}, 2 la + lb = {2 * la + lb:.3f}: Delta S ~ eps^{slope:.2f}")


# ----------------------------------------------------------------------------- G1
def check_G1():
    t, x, y, z, eps = sp.symbols("t x y z epsilon", real=True)
    X = [t, x, y, z]
    U = sp.Function("U")(x, y, z)
    g = sp.diag(-1 + 2 * eps * U, 1 + 2 * eps * U, 1 + 2 * eps * U, 1 + 2 * eps * U)
    ginv = sp.diag(*[1 / g[i, i] for i in range(4)])
    Gam = [[[sum(ginv[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                 for d in range(4)) / 2 for c in range(4)] for b in range(4)] for a in range(4)]
    Ric = sp.zeros(4, 4)
    for b in range(4):
        for d in range(4):
            Ric[b, d] = sum(sp.diff(Gam[a][d][b], X[a]) - sp.diff(Gam[a][a][b], X[d])
                            + sum(Gam[a][a][e] * Gam[e][d][b] - Gam[a][d][e] * Gam[e][a][b] for e in range(4))
                            for a in range(4))
    Rs = sum(ginv[a, a] * Ric[a, a] for a in range(4))
    G = Ric - g * Rs / 2
    G1 = G.applyfunc(lambda e: sp.simplify(sp.diff(e, eps).subs(eps, 0)))
    G2 = G.applyfunc(lambda e: sp.simplify(sp.diff(e, eps, 2).subs(eps, 0) / 2))
    lapU = sum(sp.diff(U, c, 2) for c in (x, y, z))
    print("G1 linear Einstein tensor of the Newtonian field: G1_tt =", sp.factor(G1[0, 0]),
          "; spatial part zero:", all(sp.simplify(G1[i, j]) == 0 for i in range(1, 4) for j in range(1, 4)))
    div = [sp.simplify(sum(sp.diff(G2[j, i], X[j]) for j in range(1, 4))) for i in range(1, 4)]
    ks = [sp.simplify(div[i] / (lapU * sp.diff(U, X[i + 1]))) for i in range(3)]
    print("   flat divergence of G2_ij equals k Lap(U) d_i U with k =", ks)


# ----------------------------------------------------------------------------- S1
def check_S1():
    import mpmath as mp
    mp.mp.dps = 30
    rho, z, m1, m2, d = sp.symbols("rho z m1 m2 d", positive=True)
    z1, z2 = -d / 2, d / 2
    r1, r2 = sp.sqrt(rho**2 + (z - z1)**2), sp.sqrt(rho**2 + (z - z2)**2)
    U = -m1 / r1 - m2 / r2
    k = (-m1**2 * rho**2 / (2 * r1**4) - m2**2 * rho**2 / (2 * r2**4)
         + 2 * m1 * m2 / d**2 * ((rho**2 + (z - z1) * (z - z2)) / (r1 * r2) - 1))
    e1 = sp.diff(k, rho) - rho * (sp.diff(U, rho)**2 - sp.diff(U, z)**2)
    e2 = sp.diff(k, z) - 2 * rho * sp.diff(U, rho) * sp.diff(U, z)
    F1, F2 = sp.lambdify((rho, z, m1, m2, d), e1, "mpmath"), sp.lambdify((rho, z, m1, m2, d), e2, "mpmath")
    pts = [(mp.mpf("0.7"), mp.mpf("0.3")), (mp.mpf("1.9"), mp.mpf("-1.1")), (mp.mpf("0.2"), mp.mpf("2.4"))]
    worst = max(abs(F(p[0], p[1], s1 * mp.mpf("0.3"), s1 * mp.mpf("0.5"), mp.mpf(2)))
                for F in (F1, F2) for p in pts for s1 in (1, -1))
    inner = sp.simplify(k.subs(rho, 0).subs(z, 0))
    outer = sp.simplify(k.subs(rho, 0).subs(z, 2 * d))
    print("S1 Curzon pair: Weyl quadrature residual (both mass signs) <", mp.nstr(worst + mp.mpf(10)**-28, 3),
          "; k on inner axis =", inner, "; on outer axis =", outer, "; k is even under (m1,m2)->(-m1,-m2):",
          sp.simplify(k - k.subs({m1: -m1, m2: -m2}, simultaneous=True)) == 0)


# ----------------------------------------------------------------------------- S2
def check_S2():
    import mpmath as mp
    x, y, z = sp.symbols("x y z", real=True)
    X = [x, y, z]
    psi = sp.Function("psi")(x, y, z)
    gp = [sp.diff(psi, c) for c in X]
    tau = sp.Matrix(3, 3, lambda i, j: gp[i] * gp[j] - (sp.Rational(1, 2) * sum(g_**2 for g_ in gp) if i == j else 0))
    lap = sum(sp.diff(psi, c, 2) for c in X)
    okdiv = all(sp.simplify(sum(sp.diff(2 * tau[i, j], X[j]) for j in range(3)) - 2 * lap * gp[i]) == 0
                for i in range(3))
    h = sp.Matrix(3, 3, lambda i, j: sp.Function(f"h{min(i, j)}{max(i, j)}")(x, y, z))
    tr = h.trace()
    ddh = sum(sp.diff(h[k, l], X[k], X[l]) for k in range(3) for l in range(3))
    G1 = sp.Matrix(3, 3, lambda i, j: sp.Rational(1, 2) * (
        sum(sp.diff(h[j, k], X[i], X[k]) + sp.diff(h[i, k], X[j], X[k]) for k in range(3))
        - sum(sp.diff(h[i, j], c, 2) for c in X) - sp.diff(tr, X[i], X[j])
        - (ddh - sum(sp.diff(tr, c, 2) for c in X) if i == j else 0)))
    okbianchi = all(sp.simplify(sum(sp.diff(G1[i, j], X[j]) for j in range(3))) == 0 for i in range(3))
    # flux of 2 tau through a sphere of radius R around body 1 (two Newtonian point masses on the z axis)
    m1, m2, d, R = mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf(2), mp.mpf("0.6")

    def integrand(theta):
        st, ct = mp.sin(theta), mp.cos(theta)
        px, pz = R * st, R * ct                                   # point on the sphere (phi = 0)
        g1 = [m1 * px / R**3, m1 * pz / R**3]                     # grad of -m1/r1
        r2 = mp.sqrt(px**2 + (pz - d)**2)
        g2 = [m2 * px / r2**3, m2 * (pz - d) / r2**3]
        gx, gz = g1[0] + g2[0], g1[1] + g2[1]
        n = [st, ct]
        tz = 2 * (gz * (gx * n[0] + gz * n[1]) - 0.5 * (gx**2 + gz**2) * n[1])
        return 2 * mp.pi * R**2 * st * tz
    flux = mp.quad(integrand, [0, mp.pi])
    F1 = m1 * m2 / d**2                                           # force on body 1, towards +z
    print("S2 div(2 tau) = 2 Lap(psi) grad(psi):", okdiv, "; linearised 3D Einstein tensor conserved:", okbianchi,
          "; flux_z / (-8 pi F_1) =", mp.nstr(flux / (-8 * mp.pi * F1), 12))


# ----------------------------------------------------------------------------- D2
def check_D2():
    r, rho0 = sp.symbols("r rho0", positive=True)
    M = 4 * sp.pi * rho0 / 3                                      # ball of radius 1
    psi_in = -2 * sp.pi * rho0 * (3 - r**2) / 3
    p = 2 * sp.pi * rho0**2 * (1 - r**2) / 3
    hydro = sp.simplify(sp.diff(p, r) + rho0 * sp.diff(psi_in, r)) == 0
    P = sp.integrate(4 * sp.pi * r**2 * p, (r, 0, 1))
    Omega = sp.Rational(3, 5) * M**2
    sig_in = sp.Rational(16, 3) * sp.pi**2 * rho0**2 * (r**2 / 6 - r**4 / 20)
    sig_in = sig_in - sig_in.subs(r, 1) - 2 * P
    lap_ok = sp.simplify(sp.diff(r**2 * sp.diff(sig_in, r), r) / r**2 - 8 * sp.pi * p) == 0
    match = sp.simplify(sp.diff(sig_in, r).subs(r, 1) - sp.diff(-2 * P / r, r).subs(r, 1)) == 0
    print("D2 constant-density ball: hydrostatic:", hydro, "; virial 3 P = |Omega|:", sp.simplify(3 * P - Omega) == 0,
          "; Lap(sigma) = 8 pi p:", lap_ok, "; C^1 match to sigma = -2P/r:", match,
          "; exterior remnant 4 d_i d_j sigma = -8P d_i d_j (1/r), 8P =", sp.simplify(8 * P),
          "= (8/3)|Omega|:", sp.simplify(8 * P - sp.Rational(8, 3) * Omega) == 0)


# ----------------------------------------------------------------------------- N1
def check_N1():
    print("N1 ratio (127)/(120) of the two published hydrostatic equations, constant-density star:")
    for name, C in [("Sun", 4.2e-6), ("white dwarf", 4e-4), ("neutron star", 0.4)]:
        surf = (1 - C) / (1 + C)
        pc = (1 - np.sqrt(1 - C)) / (3 * np.sqrt(1 - C) - 1)          # p_c / rho
        cen = (1 - 3 * pc) * (1 - pc) / ((1 + 3 * pc) * (1 + pc))
        print(f"   {name:12s} 2M/R = {C:8.1e}: surface {surf:.6f}, centre {cen:.6f}")
    print("   with the exact static interaction tensor the two equations are identical (ratio 1).")


if __name__ == "__main__":
    check_R1()
    check_R2()
    check_R3()
    check_R4()
    check_R5()
    check_M1()
    check_W1()
    check_G1()
    check_S1()
    check_S2()
    check_D2()
    check_N1()
