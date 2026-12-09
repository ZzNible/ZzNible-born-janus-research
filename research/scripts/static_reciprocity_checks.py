"""Exact checks for the static reciprocal (Buchdahl) deck of the Born-Janus project.

Conventions: signature (-,+,+,+); a static metric is written

    g = -e^{2 psi} dt^2 + e^{-2 psi} ghat_ij dx^i dx^j ,

psi(x) a scalar and ghat a Riemannian 3-metric.  The reciprocal deck is

    P : (psi, ghat) -> (-psi, ghat)     i.e.   g_tt -> 1/g_tt ,  g_ij -> g_tt^2 g_ij .

All "jet" checks are exact (rational arithmetic) polynomial-identity tests on random
2-jets of a fully general static metric (non-diagonal ghat).  They verify

 A1  R_tt = e^{4psi} Lap_hat(psi),  R_ij = Rhat_ij - 2 psi_i psi_j + ghat_ij Lap_hat(psi),
     R = e^{2psi}(Rhat - 2|grad psi|^2 + 2 Lap_hat psi)                (static reduction)
 A2  G[Pg]^t_t = e^{-4psi}(-G[g]^t_t + 2 G[g]^k_k),  G[Pg]^i_j = e^{-4psi} G[g]^i_j
 A3  uniqueness witnesses: for psi -> F(psi), ghat -> e^{2 sigma(psi)} ghat the transformed
     Einstein tensor is a function of G[g] only if sigma' = 0 and F'^2 = 1.

Symbolic checks (arbitrary functions):
 B1  static spherical metric with arbitrary N(r), B(r): identity A2 holds identically
 B2  isotropic chart: G^t_t = 4 Lap(psi)/psi^5 and Lap(chi) = chi psi^4 (-G^t_t + 2 G^k_k)/4
     with chi = N psi; P is the swap (psi, chi) -> (chi, psi)
 B3  Schwarzschild(M) -> Schwarzschild(-M) under P; soldering tensor s = (-1, ghat)
 B4  constant-density star: exact partner metric and its effective source
     rho_eff = -e^{-4psi}(rho + 6p),  p_eff = +e^{-4psi} p ; hydrostatic transfer
 B5  Kerr: Ernst potential inversion E -> 1/E maps (M, r) -> (-M, r - 2M); ghat invariant
"""
import random
import sympy as sp

random.seed(20261209)
Rat = sp.Rational


# ----------------------------------------------------------------------------- jets
def ricci_from_jets(g, dg, ddg):
    """Ricci tensor and Christoffels at a point from the 2-jet of the metric.
    g: Matrix n x n; dg[k]: Matrix of d_k g_ab; ddg[k][l]: Matrix of d_k d_l g_ab."""
    n = g.shape[0]
    ginv = g.inv()
    dginv = [-ginv * dg[k] * ginv for k in range(n)]

    def low(d, b, c):
        return (dg[b][d, c] + dg[c][d, b] - dg[d][b, c]) / 2

    def dlow(e, d, b, c):
        return (ddg[e][b][d, c] + ddg[e][c][d, b] - ddg[e][d][b, c]) / 2

    R = range(n)
    Gam = [[[sum(ginv[a, d] * low(d, b, c) for d in R) for c in R] for b in R] for a in R]
    dGam = [[[[sum(dginv[e][a, d] * low(d, b, c) + ginv[a, d] * dlow(e, d, b, c) for d in R)
               for c in R] for b in R] for a in R] for e in R]
    Ric = sp.zeros(n, n)
    for b in R:
        for d in R:
            Ric[b, d] = sum(dGam[a][a][d][b] - dGam[d][a][a][b]
                            + sum(Gam[a][a][e] * Gam[e][d][b] - Gam[a][d][e] * Gam[e][a][b] for e in R)
                            for a in R)
    return Ric, Gam, ginv


def rnd(lo=-3, hi=3, den=7):
    return Rat(random.randint(lo * den, hi * den), den)


def random_static_jet():
    """Random 2-jet of (psi, ghat) at a point: E = e^{2 psi}, psi_i, psi_ij, ghat, d ghat, dd ghat."""
    A = sp.Matrix(3, 3, lambda i, j: rnd())
    gh = A.T * A + sp.eye(3) * Rat(1, 2)                       # SPD rational
    dgh = []
    for k in range(3):
        M = sp.Matrix(3, 3, lambda i, j: rnd())
        dgh.append((M + M.T) / 2)
    ddgh = [[None] * 3 for _ in range(3)]
    for k in range(3):
        for l in range(k, 3):
            M = sp.Matrix(3, 3, lambda i, j: rnd())
            ddgh[k][l] = ddgh[l][k] = (M + M.T) / 2
    E = Rat(random.randint(3, 40), random.randint(3, 40))
    p1 = [rnd() for _ in range(3)]
    H = sp.Matrix(3, 3, lambda i, j: rnd())
    p2 = (H + H.T) / 2
    return dict(E=E, p1=p1, p2=p2, gh=gh, dgh=dgh, ddgh=ddgh)


def static4_from_jet(J, sign=+1):
    """4D metric 2-jet of g = -e^{2s psi} dt^2 + e^{-2 s psi} ghat, s = sign (+1: g, -1: P g)."""
    E = J["E"] if sign > 0 else 1 / J["E"]
    p1 = [sign * v for v in J["p1"]]
    p2 = sign * J["p2"]
    gh, dgh, ddgh = J["gh"], J["dgh"], J["ddgh"]
    g = sp.zeros(4, 4)
    g[0, 0] = -E
    g[1:, 1:] = gh / E
    dg = [sp.zeros(4, 4) for _ in range(4)]
    ddg = [[sp.zeros(4, 4) for _ in range(4)] for _ in range(4)]
    for k in range(3):
        dg[k + 1][0, 0] = -2 * p1[k] * E
        dg[k + 1][1:, 1:] = (dgh[k] - 2 * p1[k] * gh) / E
        for l in range(3):
            ddg[k + 1][l + 1][0, 0] = -(2 * p2[k, l] + 4 * p1[k] * p1[l]) * E
            ddg[k + 1][l + 1][1:, 1:] = (ddgh[k][l] - 2 * p1[l] * dgh[k] - 2 * p1[k] * dgh[l]
                                         - 2 * p2[k, l] * gh + 4 * p1[k] * p1[l] * gh) / E
    return g, dg, ddg


def einstein_mixed_from_jet(g, dg, ddg):
    Ric, _, ginv = ricci_from_jets(g, dg, ddg)
    Rs = sum(ginv[a, b] * Ric[a, b] for a in range(4) for b in range(4))
    return ginv * Ric - sp.eye(4) * Rs / 2, Ric, Rs


def check_A(ntrials=4):
    ok1 = ok2 = True
    for _ in range(ntrials):
        J = random_static_jet()
        E, p1, p2, gh = J["E"], J["p1"], J["p2"], J["gh"]
        Rich, Gamh, ghinv = ricci_from_jets(gh, J["dgh"], J["ddgh"])
        lap = sum(ghinv[i, j] * (p2[i, j] - sum(Gamh[k][i][j] * p1[k] for k in range(3)))
                  for i in range(3) for j in range(3))
        grad2 = sum(ghinv[i, j] * p1[i] * p1[j] for i in range(3) for j in range(3))
        Rh = sum(ghinv[i, j] * Rich[i, j] for i in range(3) for j in range(3))
        G, Ric, Rs = einstein_mixed_from_jet(*static4_from_jet(J, +1))
        # A1
        ok1 &= sp.simplify(Ric[0, 0] - E**2 * lap) == 0
        for i in range(3):
            ok1 &= Ric[0, i + 1] == 0
            for j in range(3):
                ok1 &= sp.simplify(Ric[i + 1, j + 1] - (Rich[i, j] - 2 * p1[i] * p1[j] + gh[i, j] * lap)) == 0
        ok1 &= sp.simplify(Rs - E * (Rh - 2 * grad2 + 2 * lap)) == 0
        # A2
        GP, _, _ = einstein_mixed_from_jet(*static4_from_jet(J, -1))
        tr = sum(G[k, k] for k in range(1, 4))
        ok2 &= sp.simplify(GP[0, 0] - (-G[0, 0] + 2 * tr) / E**2) == 0
        for i in range(1, 4):
            ok2 &= GP[0, i] == 0 and GP[i, 0] == 0
            for j in range(1, 4):
                ok2 &= sp.simplify(GP[i, j] - G[i, j] / E**2) == 0
    print("A1 static reduction formulas (general ghat)        :", bool(ok1))
    print("A2 Einstein-tensor identity for the reciprocal deck:", bool(ok2))


def transformed_jet(J, f0, f1, f2, c0, s1, s2):
    """Jet of (F(psi), e^{2 sigma(psi)} ghat): e^{2F} = f0, F' = f1, F'' = f2,
    e^{2 sigma} = c0, sigma' = s1, sigma'' = s2 at the point."""
    p1, p2, gh, dgh, ddgh = J["p1"], J["p2"], J["gh"], J["dgh"], J["ddgh"]
    F1 = [f1 * v for v in p1]
    F2 = sp.Matrix(3, 3, lambda i, j: f1 * p2[i, j] + f2 * p1[i] * p1[j])
    S1 = [s1 * v for v in p1]
    S2 = sp.Matrix(3, 3, lambda i, j: s1 * p2[i, j] + s2 * p1[i] * p1[j])
    gh2 = c0 * gh
    dgh2 = [c0 * (dgh[k] + 2 * S1[k] * gh) for k in range(3)]
    ddgh2 = [[c0 * (ddgh[k][l] + 2 * S1[l] * dgh[k] + 2 * S1[k] * dgh[l]
                    + 2 * S2[k, l] * gh + 4 * S1[k] * S1[l] * gh) for l in range(3)] for k in range(3)]
    return dict(E=f0, p1=F1, p2=F2, gh=gh2, dgh=dgh2, ddgh=ddgh2)


def check_A3():
    J = random_static_jet()
    ghinv = J["gh"].inv()
    # a ghat-traceless symmetric perturbation of the coordinate Hessian of psi leaves G[g] unchanged
    X = sp.Matrix(3, 3, lambda i, j: rnd())
    X = (X + X.T) / 2
    trX = sum(ghinv[i, j] * X[i, j] for i in range(3) for j in range(3))
    X = X - J["gh"] * trX / 3
    J2 = dict(J)
    J2["p2"] = J["p2"] + X
    G1, _, _ = einstein_mixed_from_jet(*static4_from_jet(J, +1))
    G2, _, _ = einstein_mixed_from_jet(*static4_from_jet(J2, +1))
    same_source = sp.simplify(G1 - G2) == sp.zeros(4, 4)
    out = {}
    for name, par in [("sigma'=1/3 (F=-psi)", (1 / J["E"], -1, 0, 1, Rat(1, 3), 0)),
                      ("sigma'=0   (F=-psi)", (1 / J["E"], -1, 0, 1, 0, 0))]:
        Ga, _, _ = einstein_mixed_from_jet(*static4_from_jet(transformed_jet(J, *par), +1))
        Gb, _, _ = einstein_mixed_from_jet(*static4_from_jet(transformed_jet(J2, *par), +1))
        out[name] = sp.simplify(Ga - Gb) == sp.zeros(4, 4)
    print("A3 two jets with identical G[g] (different traceless Hessian of psi):", same_source)
    for k, v in out.items():
        print(f"   transformed Einstein tensors coincide for {k}: {v}")
    # F' != +-1 with sigma = 0: G'^i_j/E' - G^i_j/E = 2 (1 - F'^2) tau^i_j, tau = psi^i psi_j - delta |grad psi|^2/2
    f1 = Rat(3, 2)
    Gc, _, _ = einstein_mixed_from_jet(*static4_from_jet(transformed_jet(J, Rat(5, 3), f1, 0, 1, 0, 0), +1))
    grad2 = sum(ghinv[i, j] * J["p1"][i] * J["p1"][j] for i in range(3) for j in range(3))
    up = [sum(ghinv[i, k] * J["p1"][k] for k in range(3)) for i in range(3)]
    tau = sp.Matrix(3, 3, lambda i, j: up[i] * J["p1"][j] - (grad2 / 2 if i == j else 0))
    lhs = Gc[1:, 1:] / Rat(5, 3) - G1[1:, 1:] / J["E"]
    print("   F'=3/2, sigma=0: G'^i_j/E' - G^i_j/E == 2(1-F'^2) tau^i_j :",
          sp.simplify(lhs - 2 * (1 - f1**2) * tau) == sp.zeros(3, 3))


# ------------------------------------------------------------------- symbolic tools
def einstein_mixed(g, X):
    n = len(X)
    ginv = g.inv()
    ginv = ginv.applyfunc(sp.simplify)
    Gam = [[[sum(ginv[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                 for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.zeros(n, n)
    for b in range(n):
        for d in range(n):
            Ric[b, d] = sum(sp.diff(Gam[a][d][b], X[a]) - sp.diff(Gam[a][a][b], X[d])
                            + sum(Gam[a][a][e] * Gam[e][d][b] - Gam[a][d][e] * Gam[e][a][b] for e in range(n))
                            for a in range(n))
    Rs = sum(ginv[a, b] * Ric[a, b] for a in range(n) for b in range(n))
    G = ginv * Ric - sp.eye(n) * Rs / 2
    return G.applyfunc(sp.simplify)


def check_B():
    t, r, th, ph = sp.symbols("t r theta phi", positive=True)
    X = [t, r, th, ph]
    N = sp.Function("N", positive=True)(r)
    B = sp.Function("B", positive=True)(r)
    # B1: arbitrary static spherical metric in areal gauge
    g = sp.diag(-N**2, 1 / B, r**2, r**2 * sp.sin(th)**2)
    gP = sp.diag(-1 / N**2, N**4 / B, N**4 * r**2, N**4 * r**2 * sp.sin(th)**2)
    G, GP = einstein_mixed(g, X), einstein_mixed(gP, X)
    tr = G[1, 1] + G[2, 2] + G[3, 3]
    okB1 = sp.simplify(GP[0, 0] - (-G[0, 0] + 2 * tr) / N**4) == 0
    okB1 &= all(sp.simplify(GP[i, i] - G[i, i] / N**4) == 0 for i in (1, 2, 3))
    print("B1 identity A2 for arbitrary N(r), B(r) (symbolic)   :", bool(okB1))

    # B2: isotropic chart, chi = N psi
    psi = sp.Function("psi", positive=True)(r)
    chi = sp.Function("chi", positive=True)(r)
    Niso = chi / psi
    giso = sp.diag(-Niso**2, psi**4, psi**4 * r**2, psi**4 * r**2 * sp.sin(th)**2)
    Gi = einstein_mixed(giso, X)
    lap = lambda f: sp.diff(f, r, 2) + 2 * sp.diff(f, r) / r
    tri = Gi[1, 1] + Gi[2, 2] + Gi[3, 3]
    okB2 = sp.simplify(Gi[0, 0] - 4 * lap(psi) / psi**5) == 0
    okB2 &= sp.simplify(lap(chi) - chi * psi**4 * (-Gi[0, 0] + 2 * tri) / 4) == 0
    # P in this chart is the swap (psi, chi) -> (chi, psi): N -> 1/N and psi^4 -> N^4 psi^4 = chi^4
    okB2 &= sp.simplify((psi / chi) - 1 / Niso) == 0 and sp.simplify(chi**4 - Niso**4 * psi**4) == 0
    print("B2 isotropic chart: Lap(psi), Lap(chi) equations; P = swap(psi, chi):", bool(okB2))

    # B3: Schwarzschild in isotropic coordinates
    M = sp.symbols("M", positive=True)
    u = M / (2 * r)
    Ns, qs = (1 - u) / (1 + u), (1 + u)**4
    okB3 = sp.simplify(1 / Ns - Ns.subs(M, -M)) == 0 and sp.simplify(Ns**4 * qs - qs.subs(M, -M)) == 0
    ghat = sp.simplify(Ns**2 * qs)                      # conformal 3-metric factor
    okB3 &= sp.simplify(ghat - (1 - u**2)**2) == 0      # = repo soldering s_ij (2026-09-10)
    print("B3 P: Schwarzschild(M) -> Schwarzschild(-M); soldering s_ij = ghat_ij = (1-u^2)^2 delta_ij:", bool(okB3))

    # B4: constant-density (interior Schwarzschild) star, areal gauge, G = c = 1
    R0 = sp.symbols("R", positive=True)
    Bs = 1 - 2 * M * r**2 / R0**3
    Nst = sp.Rational(3, 2) * sp.sqrt(1 - 2 * M / R0) - sp.sqrt(Bs) / 2
    rho = 3 * M / (4 * sp.pi * R0**3)
    p = rho * (sp.sqrt(Bs) - sp.sqrt(1 - 2 * M / R0)) / (3 * sp.sqrt(1 - 2 * M / R0) - sp.sqrt(Bs))
    gst = sp.diag(-Nst**2, 1 / Bs, r**2, r**2 * sp.sin(th)**2)
    gstP = sp.diag(-1 / Nst**2, Nst**4 / Bs, Nst**4 * r**2, Nst**4 * r**2 * sp.sin(th)**2)
    num = {M: sp.Rational(1, 5), R0: 1}
    Gs, GsP = einstein_mixed(gst.subs(num), X), einstein_mixed(gstP.subs(num), X)
    e8 = 8 * sp.pi
    rr = sp.Rational(3, 7)
    val = lambda e: sp.N(e.subs(num).subs(r, rr), 30)
    c1 = abs(val(Gs[0, 0] + e8 * rho)) < 1e-20 and abs(val(Gs[1, 1] - e8 * p)) < 1e-20
    c2 = abs(val(GsP[0, 0] - e8 * (rho + 6 * p) / Nst**4)) < 1e-20
    c3 = all(abs(val(GsP[i, i] - e8 * p / Nst**4)) < 1e-20 for i in (1, 2, 3))
    print("B4 star: G = 8 pi T on the plus sheet                         :", bool(c1))
    print("   partner: rho_eff = -N^-4 (rho + 6p), p_eff = +N^-4 p (isotropic):", bool(c2 and c3))
    # hydrostatic transfer: p' = -(rho+p) psi'  <=>  (e^{-4psi} p)' = (rho_eff + p_eff) psi'
    rs, ps, psis = sp.Function("rho")(r), sp.Function("p")(r), sp.Function("psi")(r)
    lhs = sp.diff(sp.exp(-4 * psis) * ps, r) - (-sp.exp(-4 * psis) * (rs + 6 * ps) + sp.exp(-4 * psis) * ps) * sp.diff(psis, r)
    lhs = lhs.subs(sp.diff(ps, r), -(rs + ps) * sp.diff(psis, r))
    print("   exact hydrostatic transfer with (rho+6p, +p)                 :", sp.simplify(lhs) == 0)
    lhs24 = sp.diff(ps, r) - (-rs + ps) * sp.diff(psis, r)       # published (rho, +p), unit determinant factor
    lhs24 = lhs24.subs(sp.diff(ps, r), -(rs + ps) * sp.diff(psis, r))
    print("   residual of the published (rho, +p) law at leading order     :", sp.simplify(lhs24), " (= -2 p psi')")

    # B5: Kerr, Boyer-Lindquist; Ernst potential and conformal 3-metric
    a = sp.symbols("a", real=True)
    Er = lambda rr_, MM: 1 - 2 * MM / (rr_ - sp.I * a * sp.cos(th))
    okB5 = sp.simplify(1 / Er(r, M) - Er(r - 2 * M, -M)) == 0
    Delta = lambda rr_, MM: rr_**2 - 2 * MM * rr_ + a**2
    okB5 &= sp.simplify(Delta(r, M) - Delta(r - 2 * M, -M)) == 0
    print("B5 Kerr: 1/E(M; r) = E(-M; r-2M) and Delta invariant (ghat fixed):", bool(okB5))


def check_B6():
    """Locality test in the spherical isotropic chart.  Two decks send Schwarzschild(M) to
    Schwarzschild(-M):  P = swap (psi, chi) -> (chi, psi)  (energy odd / stress even), and
    R = reflection (psi, chi) -> (2-psi, 2-chi)  (strictly odd tangent, the covariant sign).
    Move along the 1-parameter family of 2-jets that keeps the whole Einstein tensor of the
    plus sheet fixed: the partner's Einstein tensor must not move if its source is local."""
    t, r, th, ph = sp.symbols("t r theta phi", positive=True)
    X = [t, r, th, ph]
    psi = sp.Function("psi", positive=True)(r)
    chi = sp.Function("chi", positive=True)(r)
    giso = sp.diag(-(chi / psi)**2, psi**4, psi**4 * r**2, psi**4 * r**2 * sp.sin(th)**2)
    Gi = einstein_mixed(giso, X)
    p0, p1, p2, c0, c1, c2 = sp.symbols("p0 p1 p2 c0 c1 c2")
    jet = {sp.diff(psi, r, 2): p2, sp.diff(chi, r, 2): c2, sp.diff(psi, r): p1, sp.diff(chi, r): c1, psi: p0, chi: c0}
    comps = [sp.simplify(Gi[i, i].subs(jet)) for i in (0, 1, 2)]
    pt = {p0: sp.Rational(6, 5), p1: sp.Rational(-1, 7), p2: sp.Rational(2, 9),
          c0: sp.Rational(4, 5), c1: sp.Rational(1, 6), c2: sp.Rational(-1, 4), r: sp.Rational(3, 2)}
    Jac = sp.Matrix([[sp.diff(c, v) for v in (p1, p2, c1, c2)] for c in comps]).subs(pt)
    ker = Jac.nullspace()
    assert len(ker) == 1
    n = ker[0]

    def moved(mapping):
        out = []
        for c in comps:
            cm = c.subs(mapping, simultaneous=True)
            grad = sp.Matrix([sp.diff(cm, v) for v in (p1, p2, c1, c2)]).subs(pt)
            out.append(sp.nsimplify((grad.T * n)[0]))
        return out

    swap = {p0: c0, p1: c1, p2: c2, c0: p0, c1: p1, c2: p2}
    refl = {p0: 2 - p0, p1: -p1, p2: -p2, c0: 2 - c0, c1: -c1, c2: -c2}
    dP, dR = moved(swap), moved(refl)
    print("B6 partner Einstein tensor moves along the source-preserving jet direction (tt, rr, thth):")
    print("   P (swap)      :", dP, "-> local source")
    print("   R (reflection):", [sp.N(v, 6) for v in dR], "-> source not a function of the plus-sheet matter")
    # closed form of the non-local piece: with psi_- = 2 - psi, chi_- = 2 - chi,
    #   G[R g]^r_r = (psi^5 chi / (psi_-^5 chi_-)) G[g]^r_r - 4 (psi + chi)' / (r psi_-^5 chi_-)
    pm, cm = 2 - psi, 2 - chi
    gR = sp.diag(-(cm / pm)**2, pm**4, pm**4 * r**2, pm**4 * r**2 * sp.sin(th)**2)
    GR = einstein_mixed(gR, X)
    closed = psi**5 * chi / (pm**5 * cm) * Gi[1, 1] - 4 * sp.diff(psi + chi, r) / (r * pm**5 * cm)
    print("   closed form of G[R g]^r_r with the (psi+chi)' term:", sp.simplify(GR[1, 1] - closed) == 0)


if __name__ == "__main__":
    check_A()
    check_A3()
    check_B()
    check_B6()
