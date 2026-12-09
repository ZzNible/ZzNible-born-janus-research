"""Exact static solutions of the reciprocal Janus system with both kinds of mass.

System (main note of 2026-12-09, BJ-C326): one potential psi and one conformal 3-metric ghat,
    g_+ = -e^{2 psi} dt^2 + e^{-2 psi} ghat ,   g_- = -e^{-2 psi} dt^2 + e^{2 psi} ghat ,
    Lap psi = 4 pi [ e^{-2 psi}(rho_+ + sigma_+) - e^{2 psi}(rho_- + sigma_-) ] ,
    Ghat_ij = 2 tau_ij + 8 pi (T^+_ij + T^-_ij) .
Outside sources this is the static vacuum system, so axisymmetric solutions are Weyl solutions
    psi = U(rho, z) harmonic ,  ghat = e^{2k}(d rho^2 + dz^2) + rho^2 d phi^2 ,
    k_rho = rho (U_rho^2 - U_z^2) ,  k_z = 2 rho U_rho U_z .
A point body of own mass m contributes -m/r to U if it lives on the plus sheet and +m/r if it
lives on the minus sheet ("charge" q = +m or -m).

E1  Generic proof: the Weyl equations imply Ricci = 0 for g_+ and for g_- (U -> -U, same k).
E2  N-body closed form of k for arbitrary signed charges; quadrature checked numerically.
E3  On the axis, k on a segment = -4 * sum over pairs straddling it of q_i q_j / d_ij^2:
    the axis is regular exactly when the signed Newtonian forces balance across every cut.
    Like charges need a strut, unlike charges a string: the Janus force law, exactly.
E4  Two bodies can never be in equilibrium; three collinear bodies can, with signs (+,-,+)
    or (-,+,-). Symmetric case: masses (m, m/4, m). Regular axis verified.
E5  What each sheet sees at infinity.
"""
import sympy as sp
import mpmath as mp

Rat = sp.Rational
t, rho, z, ph = sp.symbols("t rho z phi", positive=True)
X = [t, rho, z, ph]


def ricci_diag(gdiag, X):
    n = len(X)
    g = sp.diag(*gdiag)
    ginv = sp.diag(*[1 / e for e in gdiag])
    Gam = [[[sum(ginv[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                 for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.zeros(n, n)
    for b in range(n):
        for d in range(b, n):
            Ric[b, d] = sum(sp.diff(Gam[a][d][b], X[a]) - sp.diff(Gam[a][a][b], X[d])
                            + sum(Gam[a][a][e] * Gam[e][d][b] - Gam[a][d][e] * Gam[e][a][b] for e in range(n))
                            for a in range(n))
    return Ric


def check_E1():
    U = sp.Function("U")(rho, z)
    k = sp.Function("k")(rho, z)
    Ur, Uz = sp.diff(U, rho), sp.diff(U, z)
    A, B = rho * (Ur**2 - Uz**2), 2 * rho * Ur * Uz
    rules_k = [(sp.diff(k, rho, 2), sp.diff(A, rho)), (sp.diff(k, rho, z), sp.diff(A, z)),
               (sp.diff(k, z, 2), sp.diff(B, z)), (sp.diff(k, rho), A), (sp.diff(k, z), B)]
    lap = (sp.diff(U, rho, 2), -Ur / rho - sp.diff(U, z, 2))
    out = []
    for sign in (+1, -1):
        V = sign * U
        Ric = ricci_diag([-sp.exp(2 * V), sp.exp(2 * k - 2 * V), sp.exp(2 * k - 2 * V), rho**2 * sp.exp(-2 * V)], X)
        ok = True
        for b in range(4):
            for d in range(b, 4):
                e = Ric[b, d]
                for old, new in rules_k:
                    e = e.subs(old, new)
                e = sp.simplify(sp.expand(e.subs(*lap).doit()).subs(*lap))
                ok &= (e == 0)
        out.append(bool(ok))
    print("E1 Weyl equations => Ricci = 0 for g_+ :", out[0], "; for g_- (U -> -U, same k) :", out[1])


def curzon(qs, zs):
    r = [sp.sqrt(rho**2 + (z - zi)**2) for zi in zs]
    U = -sum(q / ri for q, ri in zip(qs, r))
    k = -sum(q**2 * rho**2 / (2 * ri**4) for q, ri in zip(qs, r))
    for i in range(len(qs)):
        for j in range(i + 1, len(qs)):
            d = zs[j] - zs[i]
            k += 2 * qs[i] * qs[j] / d**2 * ((rho**2 + (z - zs[i]) * (z - zs[j])) / (r[i] * r[j]) - 1)
    return U, k


def quadrature_residual(U, k, pts):
    e1 = sp.lambdify((rho, z), sp.diff(k, rho) - rho * (sp.diff(U, rho)**2 - sp.diff(U, z)**2), "mpmath")
    e2 = sp.lambdify((rho, z), sp.diff(k, z) - 2 * rho * sp.diff(U, rho) * sp.diff(U, z), "mpmath")
    return max(abs(f(*p)) for f in (e1, e2) for p in pts)


def check_E2_E3():
    mp.mp.dps = 30
    q1, q2, q3 = sp.symbols("q1 q2 q3", real=True)
    zs = [Rat(-1), Rat(0), Rat(2)]
    U, k = curzon([q1, q2, q3], zs)
    pts = [(mp.mpf("0.7"), mp.mpf("0.3")), (mp.mpf("1.3"), mp.mpf("-1.6")), (mp.mpf("0.4"), mp.mpf("2.7"))]
    worst = 0
    for vals in [(Rat(3, 10), Rat(1, 2), Rat(1, 5)), (Rat(3, 10), -Rat(1, 2), Rat(1, 5)), (-Rat(3, 10), Rat(1, 2), -Rat(1, 5))]:
        sub = dict(zip((q1, q2, q3), vals))
        worst = max(worst, quadrature_residual(U.subs(sub), k.subs(sub), pts))
    print("E2 three Curzon bodies, mixed signs: Weyl quadrature residual <", mp.nstr(worst + mp.mpf(10)**-28, 3))
    ax = lambda zz: sp.simplify(sp.limit(k.subs(z, zz), rho, 0))
    k12, k23, kout = ax(-Rat(1, 2)), ax(Rat(1)), ax(Rat(5))
    f12 = -4 * (q1 * q2 / 1**2 + q1 * q3 / 3**2)
    f23 = -4 * (q2 * q3 / 2**2 + q1 * q3 / 3**2)
    print("E3 axis values: k(segment 1-2) + 4[q1 q2/d12^2 + q1 q3/d13^2] =", sp.simplify(k12 - f12),
          "; k(segment 2-3) + 4[q2 q3/d23^2 + q1 q3/d13^2] =", sp.simplify(k23 - f23), "; outer axis:", kout)
    print("   two bodies: k = -4 q1 q2/d^2, never zero; same sign -> k < 0 (strut: they attract),"
          " opposite signs -> k > 0 (string: they repel)")
    return q1, q2, q3, k12, k23


def check_E4(q1, q2, q3, k12, k23):
    sol = sp.solve([k12, k23], [q1, q2], dict=True)
    sol = [s for s in sol if s[q1] != 0]
    print("E4 regular axis (positions -1, 0, 2):", sol, " -> signs (+,-,+) or (-,+,-)")
    m, L = sp.symbols("m L", positive=True)
    Us, ks = curzon([m, -m / 4, m], [-L / 2, 0, L / 2])
    vals = [sp.simplify(sp.limit(ks.subs(z, zz), rho, 0)) for zz in (-L, -L / 4, L / 4, L)]
    print("   symmetric case: plus masses m at -L/2 and L/2, minus mass m/4 at 0; k on the four axis pieces:", vals)
    mp.mp.dps = 30
    num = {m: Rat(3, 10), L: 2}
    pts = [(mp.mpf("0.6"), mp.mpf("0.2")), (mp.mpf("1.1"), mp.mpf("-1.4")), (mp.mpf("0.3"), mp.mpf("0.9"))]
    print("   quadrature residual of that solution <", mp.nstr(quadrature_residual(Us.subs(num), ks.subs(num), pts)
                                                               + mp.mpf(10)**-28, 3))
    # Newtonian forces on each body along z (like attract, unlike repel)
    FA = m * m / L**2 - m * (m / 4) / (L / 2)**2
    print("   Newtonian force on an outer body: attraction m^2/L^2 minus repulsion (m)(m/4)/(L/2)^2 =", sp.simplify(FA))
    far = sp.series(Us.subs(rho, 0).subs(z, 1 / sp.Symbol("e", positive=True)), sp.Symbol("e", positive=True), 0, 2)
    print("E5 far field of U on the axis:", far, " -> plus sheet sees mass 7m/4, minus sheet sees -7m/4")


if __name__ == "__main__":
    check_E1()
    q1, q2, q3, k12, k23 = check_E2_E3()
    check_E4(q1, q2, q3, k12, k23)
