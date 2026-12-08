"""Independent spot-checks of a few concrete Born-Janus claims.

BJ-C124 / NG-046 : exact Eq.(14) + two vacuum scalar constraints at 2PM,
                   residual R1[h^2] + R2[h,h] = -2 H H'' - (5/2) H'^2 ?
BJ-C128          : H = A cos(kz), c_ij = f delta_ij, time-symmetric,
                   2k-mode f_2k = (7 A^2 / 32) cos(2kz) ?
STATUS sec. 12   : radiation quadrature a^2 = tau^2 + K, b^2 = (tau+delta)^2 - K
                   solve  a'^2 = 1 - K/a^2 ,  b'^2 = 1 + K/b^2 ; delta conserved.
Audit B          : exact Schwarzschild pair vs Eq.(14) on g^tt.
"""
import sympy as sp

x, y, z = sp.symbols("x y z", real=True)
eps = sp.symbols("epsilon")
X = [x, y, z]


def ricci_scalar(g):
    ginv = sp.simplify(g.inv())
    n = 3
    Gam = [[[sum(ginv[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b])
                                - sp.diff(g[b, c], X[d])) for d in range(n)) / 2
             for c in range(n)] for b in range(n)] for a in range(n)]
    R = 0
    for b in range(n):
        for c in range(n):
            Ric = 0
            for a in range(n):
                Ric += sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
                for d in range(n):
                    Ric += Gam[a][a][d] * Gam[d][b][c] - Gam[a][c][d] * Gam[d][b][a]
            R += ginv[b, c] * Ric
    return R


def second_order(g):
    R = ricci_scalar(g)
    return sp.simplify(sp.series(R, eps, 0, 3).removeO().coeff(eps, 2))


# ---------- BJ-C124 ----------
H = sp.Function("H")(z)
h = sp.diag(H, -H, 0)
I3 = sp.eye(3)
# exact Eq.(14) forces the common second-order part C^(2) = h h
g_common_test = I3 + eps * h + eps**2 * (h * h)
res = second_order(g_common_test)  # = R1[h^2] + R2[h,h]
target = -2 * H * sp.diff(H, z, 2) - sp.Rational(5, 2) * sp.diff(H, z) ** 2
print("BJ-C124 residual       :", sp.simplify(res))
print("BJ-C124 matches claim  :", sp.simplify(res - target) == 0)

# ---------- BJ-C128 ----------
A, k = sp.symbols("A k", positive=True)
f = sp.Function("f")(z)
g128 = I3 + eps * h.subs(H, A * sp.cos(k * z)) + eps**2 * f * I3
eq = sp.expand(sp.simplify(second_order(g128)).rewrite(sp.exp))
eq = sp.simplify(sp.expand(sp.trigsimp(eq.rewrite(sp.cos))))
print("BJ-C128 2nd-order R    :", eq)
# try the claimed 2k mode plus an unknown DC piece handled separately
cand = sp.Rational(7, 32) * A**2 * sp.cos(2 * k * z)
lhs = sp.simplify(eq.subs(f, cand).doit())
lhs = sp.simplify(sp.expand(sp.expand_trig(lhs)))
# remove the cos(2kz) component: project
L = 2 * sp.pi / k
c2 = sp.simplify(sp.integrate(lhs * sp.cos(2 * k * z), (z, 0, L)) * 2 / L)
c0 = sp.simplify(sp.integrate(lhs, (z, 0, L)) / L)
print("BJ-C128 cos(2kz) coeff of residual with claimed f :", c2)
print("BJ-C128 DC part of residual (needs global datum)  :", c0)

# ---------- radiation quadrature ----------
tau, K, d = sp.symbols("tau K delta", positive=True)
a = sp.sqrt(tau**2 + K)
b = sp.sqrt((tau + d) ** 2 - K)
print("quadrature a :", sp.simplify(sp.diff(a, tau) ** 2 - (1 - K / a**2)) == 0)
print("quadrature b :", sp.simplify(sp.diff(b, tau) ** 2 - (1 + K / b**2)) == 0)
print("delta const  :", sp.simplify(sp.sqrt(b**2 + K) - sp.sqrt(a**2 - K) - d) == 0)

# ---------- Schwarzschild vs Eq.(14) ----------
M, r, G, c = sp.symbols("M r G c", positive=True)
xx = 2 * G * M / (c**2 * r)
gp = 1 / (c**2 * (1 - xx))
gm = 1 / (c**2 * (1 + xx))
diff = sp.simplify(sp.diff(gp, M) + sp.diff(gm, M))
print("Eq.(14) defect d/dM(g+^tt + g-^tt):", sp.factor(diff))
print("defect at first order in M:", sp.series(diff, M, 0, 1).removeO())
