"""Gauge check for comparing the cosmological common-Hessian coefficient mu
(spatially-flat scalar gauge, h_ij = 0) with the Schwarzschild/Solar-System
calibration (isotropic gauge).

Convention (repo, 2026-09-04): g_pm = gbar +/- h + c,  c = mu * h gbar^{-1} h.
Single-direction Hessian convention (repo, 2026-09-10): g = G + eps H + eps^2/2 B,
so the family means B = 2 mu H G^{-1} H, i.e. mu_comp = B_comp / (2 (H G^{-1} H)_comp).

Checks
1. Same Schwarzschild solution, two radial gauges -> different mu_tt.
2. Isotropic gauge reproduces the repo numbers mu_tt = 1/2, mu_s = 3/8.
3. PPN beta for the mu-family in isotropic gauge: beta = 2 mu_tt.
4. A static point mass cannot be put in the spatially-flat gauge h_ij = 0
   on a Minkowski background (the conformal-Killing obstruction).
"""
import sympy as sp

M, r, eps = sp.symbols("M r epsilon", positive=True)


def mu_component(g_exact, gbar_comp, order_param):
    """Return mu for one diagonal component given exact g(M) along M -> eps*M."""
    ser = sp.series(g_exact.subs(M, eps * M), eps, 0, 3).removeO()
    H = ser.coeff(eps, 1)
    B = 2 * ser.coeff(eps, 2)
    HGH = H * H / gbar_comp
    return sp.simplify(B / (2 * HGH)), sp.simplify(H)


# 1. Schwarzschild (areal) coordinates: g_tt = -(1 - 2M/r)
mu_tt_areal, _ = mu_component(-(1 - 2 * M / r), -1, eps)
# isotropic coordinates: g_tt = -((1-u)/(1+u))^2, q = (1+u)^4, u = M/(2r)
u = M / (2 * r)
mu_tt_iso, H_tt = mu_component(-((1 - u) / (1 + u)) ** 2, -1, eps)
mu_s_iso, H_s = mu_component((1 + u) ** 4, 1, eps)
# harmonic coordinates: g_tt = -(r - M)/(r + M)
mu_tt_harm, _ = mu_component(-(r - M) / (r + M), -1, eps)

print("mu_tt, areal (Schwarzschild) coords :", mu_tt_areal)
print("mu_tt, harmonic coords             :", mu_tt_harm)
print("mu_tt, isotropic coords            :", mu_tt_iso)
print("mu_s , isotropic coords            :", mu_s_iso)

# 3. PPN: g_tt = -1 + 2U - 2 beta U^2 with U = M/r. In the mu family the eps^2
# part of g_tt is (1/2) * 2 mu * H_tt^2 / gbar_tt = -mu * H_tt^2.
U = M / r
mu = sp.symbols("mu")
second_order_tt = -mu * (2 * U) ** 2
beta = sp.solve(sp.Eq(second_order_tt, -2 * sp.Symbol("beta") * U**2), sp.Symbol("beta"))[0]
print("PPN beta in the mu-family (isotropic gauge):", beta)

# 4. Spatially-flat gauge obstruction: need d_i xi_j + d_j xi_i = -2 Phi delta_ij.
# Trace-free part => xi is a conformal Killing field of flat R^3, whose divergence
# is at most affine in x. Then Phi = -(1/3) div xi must be affine. Check M/r is not.
x, y, z = sp.symbols("x y z", real=True)
Phi = M / sp.sqrt(x**2 + y**2 + z**2)
hess = sp.hessian(Phi, (x, y, z))
print("Hessian of M/r vanishes identically? ", sp.simplify(hess) == sp.zeros(3, 3))
