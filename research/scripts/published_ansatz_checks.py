"""Checks against the published record (pass of 2026-12-09, third part).

Published ansatz (J. Mod. Phys. 17 (2026) 1530, as read): in a static star the interaction
tensor is diag(rho, q, q, q) with q(r) "to be determined", and the two metrics are written
with the same areal radius.

A1  It closes exactly: with no determinant factor the other sheet is the interior
    Schwarzschild solution of density -rho0, and q(r) is its pressure.
A2  q and the true pressure p agree at Newtonian order only; q stays below rho0/3 while p
    diverges at the Buchdahl limit.
A3  Reciprocal image of the same star: mass -M, surface areal radius R(1 - C).
    The two images are different geometries (different compactness).
A4  Determinant factor: (1 + z)^4 on the reciprocal closure; if the factor of the general
    published equations is kept with the published entries, the image mass is
    -M (1 - 3C/5 + O(C^2)).
F1  Free fall of dust: no sign assignment of an algebraic matter-located cross source
    satisfies continuity and momentum balance in the other sheet; the missing stress has
    divergence -2 rho grad(Phi), i.e. flux 2F around each body.
H1  Hohmann-Wohlfarth bookkeeping: the target mixing matrix and the published linear source
    matrix are singular; N-metric determinant (2 - N) 2^(N-1).
"""
import sympy as sp

Rat = sp.Rational


def einstein_mixed_diag(gdiag, X):
    n = len(X)
    g = sp.diag(*gdiag)
    ginv = sp.diag(*[1 / e for e in gdiag])
    Gam = [[[sum(ginv[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                 for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.zeros(n, n)
    for b in range(n):
        for d in range(n):
            Ric[b, d] = sum(sp.diff(Gam[a][d][b], X[a]) - sp.diff(Gam[a][a][b], X[d])
                            + sum(Gam[a][a][e] * Gam[e][d][b] - Gam[a][d][e] * Gam[e][a][b] for e in range(n))
                            for a in range(n))
    Rs = sum(ginv[a, a] * Ric[a, a] for a in range(n))
    return [sp.simplify(ginv[a, a] * Ric[a, a] - Rs / 2) for a in range(n)]


t, r, th, ph = sp.symbols("t r theta phi", positive=True)
X = [t, r, th, ph]


def check_A1_A2():
    C = Rat(2, 5)                                   # compactness 2M/R, units R = 1
    rho0 = 3 * C / (8 * sp.pi)
    s = lambda x: sp.sqrt(1 + C * x**2)
    fb = (3 * s(1) - s(r)) / 2
    G = einstein_mixed_diag([-fb**2, 1 / (1 + C * r**2), r**2, r**2 * sp.sin(th)**2], X)
    q = rho0 * (s(1) - s(r)) / (3 * s(1) - s(r))
    ok = (sp.simplify(G[0] - 8 * sp.pi * rho0) == 0 and sp.simplify(G[1] - 8 * sp.pi * q) == 0
          and sp.simplify(G[2] - 8 * sp.pi * q) == 0)
    match = sp.simplify(fb.subs(r, 1)**2 - (1 + C)) == 0     # exterior: g_tt = -(1 + 2M/r)
    print("A1 published ansatz, C = 2/5: other sheet = interior Schwarzschild of density -rho0,"
          " G^t_t = +8 pi rho0, G^r_r = G^th_th = 8 pi q :", bool(ok), "; matches Schwarzschild(-M) at r = R:", match)
    Cs = sp.symbols("C", positive=True)
    pc = (1 - sp.sqrt(1 - Cs)) / (3 * sp.sqrt(1 - Cs) - 1)
    qc = (sp.sqrt(1 + Cs) - 1) / (3 * sp.sqrt(1 + Cs) - 1)
    print("A2 central values / rho0: p_c =", sp.series(pc, Cs, 0, 3).removeO(), "; q_c =",
          sp.series(qc, Cs, 0, 3).removeO())
    for name, val in [("Sun", 4.2e-6), ("C = 0.4", 0.4), ("C = 0.88", 0.88)]:
        print(f"   {name:9s}: p_c/rho0 = {float(pc.subs(Cs, val)):.6g}, q_c/rho0 = {float(qc.subs(Cs, val)):.6g}")
    print("   Buchdahl limit C = 8/9: p_c diverges, q_c/rho0 =", sp.nsimplify(qc.subs(Cs, Rat(8, 9))),
          "=", float(qc.subs(Cs, Rat(8, 9))), "; bound q < rho0/3 for all C:",
          sp.limit(qc, Cs, sp.oo) == Rat(1, 3))


def check_A3():
    C = sp.symbols("C", positive=True)
    f = (3 * sp.sqrt(1 - C) - sp.sqrt(1 - C * r**2)) / 2      # plus star, units R = 1
    rb = f**2 * r                                             # areal radius on the reciprocal sheet
    grr = f**4 / (1 - C * r**2)
    two_m_over_rb = 1 - sp.diff(rb, r)**2 / grr
    mbar = sp.simplify((two_m_over_rb * rb / 2).subs(r, 1))
    print("A3 reciprocal image: surface areal radius =", sp.simplify(rb.subs(r, 1)), "; mass =", mbar,
          " (M = C/2)")
    print("   compactness 2|M|/R of the image: published ansatz C ; reciprocal",
          sp.simplify(2 * sp.Abs(mbar) / rb.subs(r, 1)), " -> different geometries unless C = 0")
    Cn = Rat(2, 5)
    rho0 = 3 * Cn / (8 * sp.pi)
    fn = f.subs(C, Cn)
    p = rho0 * (sp.sqrt(1 - Cn * r**2) - sp.sqrt(1 - Cn)) / (3 * sp.sqrt(1 - Cn) - sp.sqrt(1 - Cn * r**2))
    G = einstein_mixed_diag([-1 / fn**2, fn**4 / (1 - Cn * r**2), fn**4 * r**2, fn**4 * r**2 * sp.sin(th)**2], X)
    pt = sp.Rational(1, 3)
    vals = [sp.N((G[0] - 8 * sp.pi * fn**-4 * (rho0 + 6 * p)).subs(r, pt), 30),
            sp.N((G[1] - 8 * sp.pi * fn**-4 * p).subs(r, pt), 30),
            sp.N((G[2] - 8 * sp.pi * fn**-4 * p).subs(r, pt), 30)]
    print("   reciprocal interior, C = 2/5, r = 1/3: residuals of G^t_t = 8 pi f^-4 (rho0 + 6p),"
          " G^i_i = 8 pi f^-4 p :", [sp.nsimplify(v, tolerance=1e-25) for v in vals])


def check_A4():
    C = sp.symbols("C", positive=True)
    print("A4 determinant factor on the reciprocal closure = f^-4 = (1 + z)^4 ; at 1 + z = 3 :", 3**4,
          "; at the surface of a star: (1 - C)^-2 ; C = 8/9 ->", (1 - Rat(8, 9))**-2)
    f = (3 * sp.sqrt(1 - C) - sp.sqrt(1 - C * r**2)) / 2
    fb = (3 * sp.sqrt(1 + C) - sp.sqrt(1 + C * r**2)) / 2
    ratio = f * sp.sqrt(1 + C * r**2) / (fb * sp.sqrt(1 - C * r**2))     # sqrt(|g|/|gbar|), equal areal radius
    ser = sp.series(ratio, C, 0, 2).removeO()
    mass = sp.integrate(sp.expand(3 * r**2 * ser), (r, 0, 1))
    print("   published entries with the factor kept: image mass / (-M) =", sp.simplify(mass), "+ O(C^2)",
          " (Sun: deficit", float(Rat(3, 5) * 4.2e-6), ")")


def check_F1():
    x, tt, a, b = sp.symbols("x t a b", real=True)
    rho = sp.Function("rho")(tt, x)
    v = sp.Function("v")(tt, x)
    Phi = sp.Function("Phi")(tt, x)
    rules = {sp.Derivative(rho, tt): -sp.diff(rho * v, x),
             sp.Derivative(v, tt): -v * sp.diff(v, x) - sp.diff(Phi, x)}
    cont = sp.expand((sp.diff(-rho, tt) + sp.diff(a * rho * v, x)).subs(rules).doit())
    mom = sp.expand((sp.diff(a * rho * v, tt) + sp.diff(b * rho * v**2, x) + rho * sp.diff(Phi, x)).subs(rules).doit())
    cont_form = sp.simplify(cont - (1 + a) * sp.diff(rho * v, x)) == 0
    mom_form = sp.simplify(mom - ((b - a) * sp.diff(rho * v**2, x) + (1 - a) * rho * sp.diff(Phi, x))) == 0
    print("F1 free-falling dust, cross source (-rho, a rho v, b rho v^2):")
    print("   continuity residual = (1 + a) d_x(rho v):", cont_form,
          "; momentum residual = (b - a) d_x(rho v^2) + (1 - a) rho d_x Phi:", mom_form)
    print("   continuity needs a = -1, momentum needs a = +1: no assignment. With a = b = -1 the missing"
          " stress W obeys d_x W =", sp.simplify(-mom.subs({a: -1, b: -1})))


def check_H1():
    target = sp.Matrix([[1, -1], [-1, 1]]) / 2
    J = sp.Matrix([[1, 1], [-1, -1]])
    dets = [sp.Matrix(n, n, lambda i, j: 1 if i == j else -1).det() for n in range(2, 6)]
    print("H1 target mixing matrix: det", target.det(), ", rank", target.rank(), "; published linear source matrix"
          " [[1,1],[-1,-1]]: det", J.det(), ", rank", J.rank(), "; N-metric determinants N = 2..5:", dets,
          "= (2-N) 2^(N-1):", dets == [(2 - n) * 2**(n - 1) for n in range(2, 6)])


if __name__ == "__main__":
    check_A1_A2()
    check_A3()
    check_A4()
    check_F1()
    check_H1()
