"""Checks for the covariant (dynamical) side of the Sectorial-GR-Recovery analysis.

F  The reciprocal static deck P_xi is not the restriction of a Diff-equivariant map:
   on a static metric that is also boost invariant, P_xi(g) is not boost invariant,
   and the linearized deck DP_xi is not Lorentz covariant.
G  With a Poincare-covariant linear cross-source (strict Janus sign, L_0 = a*1),
   no algebraic covariant second-order completion L_1(h) T of the source of g_- is
   conserved: witness = static dust ball with a Gaussian profile.
H  The on-shell three-graviton vertex of GR at complex momenta, computed from the
   second-order Ricci tensor: Ward identity, permutation symmetry, non-vanishing,
   and the double-copy relation with the Yang-Mills three-point structure.
"""
import itertools
import numpy as np
import sympy as sp

# ------------------------------------------------------------------------------ F
def check_F():
    t, x, y, z, eps, v = sp.symbols("t x y z epsilon v", real=True)
    al = sp.Function("alpha")(y, z)
    # static AND boost invariant in the (t,x) plane: g = (1+eps*al)(-dt^2+dx^2) + dy^2 + dz^2
    A = 1 + eps * al
    g = sp.diag(-A, A, 1, 1)
    Pg = sp.diag(1 / g[0, 0], g[0, 0]**2 * g[1, 1], g[0, 0]**2 * g[2, 2], g[0, 0]**2 * g[3, 3])
    gam = 1 / sp.sqrt(1 - v**2)
    L = sp.Matrix([[gam, gam * v, 0, 0], [gam * v, gam, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    print("F  seed metric boost invariant           :", sp.simplify(L.T * g * L - g) == sp.zeros(4, 4))
    print("   P_xi(seed) boost invariant            :", sp.simplify(L.T * Pg * L - Pg) == sp.zeros(4, 4))
    lin = sp.diff(Pg, eps).subs(eps, 0)                       # DP_xi acting on h = al*(-tt+xx)
    print("   DP_xi h, (t,x) block                  :", lin[0, 0], ",", lin[1, 1],
          " (boost invariant only if equal and opposite)")


# ------------------------------------------------------------------------------ G
def check_G():
    x, y, z = sp.symbols("x y z", real=True)
    X = [sp.Symbol("t"), x, y, z]
    Phi = sp.Function("Phi")(x, y, z)
    rho = sp.Function("rho")(x, y, z)
    eta = sp.diag(-1, 1, 1, 1)
    h = sp.diag(-2 * Phi, -2 * Phi, -2 * Phi, -2 * Phi)        # Newtonian gauge, covariant components
    T1 = sp.zeros(4, 4)
    T1[0, 0] = rho                                             # dust at rest, T_tt = rho
    up = lambda M: eta * M * eta                                # raise both indices (eta is its own inverse)
    Gam = lambda l, m, n: sum(eta[l, r] * (sp.diff(h[r, n], X[m]) + sp.diff(h[r, m], X[n]) - sp.diff(h[m, n], X[r]))
                              for r in range(4)) / 2
    hu = up(h)
    # C_nu : second-order part of the plus conservation law,  eta^{mu al} d_al T2_{mu nu} = C_nu
    C = [sum(hu[m, a] * sp.diff(T1[m, n], X[a]) for m in range(4) for a in range(4))
         + sum(eta[m, m] * (sum(Gam(l, m, m) * T1[l, n] for l in range(4)) + sum(Gam(l, m, n) * T1[m, l] for l in range(4)))
               for m in range(4)) for n in range(4)]
    C = [sp.simplify(c) for c in C]
    print("G  C_nu (static dust)                    :", C)
    c1, c2, c3, c4, c5, a = sp.symbols("c1:6 a")
    trh = sum(eta[m, m] * h[m, m] for m in range(4))
    trT = sum(eta[m, m] * T1[m, m] for m in range(4))
    hT = sum(hu[m, n] * T1[m, n] for m in range(4) for n in range(4))
    mix = h * eta * T1 + T1 * eta * h
    L1 = c1 * trh * T1 + c2 * mix + c3 * h * trT + c4 * eta * hT + c5 * eta * trh * trT
    div = [sp.simplify(sum(eta[m, m] * sp.diff(L1[m, n], X[m]) for m in range(4))) for n in range(4)]
    # conservation with respect to g_- = eta - eps*h at order eps^2:  div(L1 T1)_nu + 2 a C_nu = 0
    resid = [sp.expand(div[n] + 2 * a * C[n]) for n in range(4)]
    print("   residual_x                            :", sp.collect(resid[1], [sp.diff(Phi, x), sp.diff(rho, x)]))
    # explicit non-polytropic witness: Gaussian dust ball, Phi from Poisson (4 pi G = 1)
    r = sp.symbols("r", positive=True)
    rho_g = sp.exp(-r**2)
    Phi_g = -sp.sqrt(sp.pi) * sp.erf(r) / (4 * r)               # Lap Phi = rho
    assert sp.simplify(sp.diff(r**2 * sp.diff(Phi_g, r), r) / r**2 - rho_g) == 0
    c = sp.Symbol("c")                                          # c = 2 c3 - 2 c4 + 4 c5
    radial = c * sp.diff(Phi_g * rho_g, r) - 2 * a * rho_g * sp.diff(Phi_g, r)
    eqs = [sp.simplify(radial.subs(r, sp.Rational(1, 2))), sp.simplify(radial.subs(r, 2))]
    Mlin = sp.Matrix([[sp.diff(e, c), sp.diff(e, a)] for e in eqs])
    print("   Gaussian ball: det of the 2x2 system  :", sp.N(Mlin.det(), 8), " (non-zero -> only c = a = 0)")
    print("   solutions (c, a)                      :", sp.solve(eqs, [c, a], dict=True))


# ------------------------------------------------------------------------------ H
ETA = np.diag([-1.0, 1.0, 1.0, 1.0]).astype(complex)


def dot(a, b):
    return a @ ETA @ b


def gamma1(eps, k):
    """Linearized Christoffel Gam^l_{mn} of h = eps e^{ikx}; eps, k with lower indices."""
    d = 1j * k
    low = 0.5 * (np.einsum("m,rn->rmn", d, eps) + np.einsum("n,rm->rmn", d, eps) - np.einsum("r,mn->rmn", d, eps))
    return np.einsum("lr,rmn->lmn", ETA, low)


def ricci2(epsA, kA, epsB, kB):
    """Q(A,B)_{mn}: part of the second-order Ricci tensor bilinear in A (first slot) and B."""
    dB, dAB = 1j * kB, 1j * (kA + kB)
    lowB = 0.5 * (np.einsum("m,rn->rmn", dB, epsB) + np.einsum("n,rm->rmn", dB, epsB) - np.einsum("r,mn->rmn", dB, epsB))
    Aup = ETA @ epsA @ ETA
    G2 = -np.einsum("lr,rmn->lmn", Aup, lowB)
    GA, GB = gamma1(epsA, kA), gamma1(epsB, kB)
    return (np.einsum("l,lmn->mn", dAB, G2) - np.einsum("n,lml->mn", dAB, G2)
            + np.einsum("llr,rmn->mn", GA, GB) - np.einsum("lnr,rml->mn", GA, GB))


def vertex(e, k):
    """eps_3^{mn} R2_{mn}[h_1, h_2] for polarization tensors e[a] (lower) and momenta k[a] (lower)."""
    R2 = ricci2(e[0], k[0], e[1], k[1]) + ricci2(e[1], k[1], e[0], k[0])
    return np.einsum("mn,mn->", ETA @ e[2] @ ETA, R2)


def lower(v):
    return ETA @ v


def check_H():
    n1, n2 = np.array([1, 0, 0, 1], complex), np.array([0, 1, 1j, 0], complex)
    m1, m2 = np.array([1, 0, 0, -1], complex), np.array([0, 1, -1j, 0], complex)
    K = [n1, n2, -n1 - n2]
    assert all(abs(dot(q, q)) < 1e-12 for q in K)
    pols = [[n2, m2], [n1, m1], [n1, m1 + m2]]                  # [in-plane, out-of-plane] null transverse vectors
    for a in range(3):
        for p in pols[a]:
            assert abs(dot(p, p)) < 1e-12 and abs(dot(p, K[a])) < 1e-12
    kl = [lower(q) for q in K]
    print("H  complex on-shell kinematics; amplitudes eps3.R2[h1,h2] by polarization choice (0=in,1=out):")
    best = None
    for choice in itertools.product([0, 1], repeat=3):
        ev = [pols[a][choice[a]] for a in range(3)]
        e = [np.outer(lower(p), lower(p)) for p in ev]
        M = vertex(e, kl)
        ym = (dot(ev[0], ev[1]) * dot(ev[2], K[0]) + dot(ev[1], ev[2]) * dot(ev[0], K[1])
              + dot(ev[2], ev[0]) * dot(ev[1], K[2]))
        print(f"   {choice}: M = {M:.4f}   YM^2 = {ym**2:.4f}")
        if abs(M) > 1e-9:
            best = (choice, ev, e, M, ym)
    assert best is not None, "amplitude vanished for all polarizations"
    choice, ev, e, M, ym = best
    print(f"   non-vanishing configuration {choice}; ratio M / YM^2 = {M / ym**2:.6f}")
    # permutation symmetry of the on-shell cubic vertex
    perms = []
    for perm in itertools.permutations(range(3)):
        perms.append(vertex([e[i] for i in perm], [kl[i] for i in perm]))
    print("   permutation spread                    :", f"{max(abs(pv - M) for pv in perms):.2e}")
    # Ward identity: pure-gauge leg 1
    zeta = np.array([0.3, -1.1, 0.7, 0.2], complex)
    egauge = np.outer(kl[0], lower(zeta)) + np.outer(lower(zeta), kl[0])
    print("   Ward identity (leg 1 pure gauge)      :", f"{abs(vertex([egauge, e[1], e[2]], kl)):.2e}")
    # real collinear on-shell kinematics: the amplitude vanishes
    kc = [np.array([1, 0, 0, 1], complex), np.array([2, 0, 0, 2], complex), np.array([-3, 0, 0, -3], complex)]
    pc = [np.array([0, 1, 1j, 0], complex), np.array([0, 1, 1j, 0], complex), np.array([0, 1, -1j, 0], complex)]
    Mc = vertex([np.outer(lower(p), lower(p)) for p in pc], [lower(q) for q in kc])
    print("   real collinear kinematics             :", f"{abs(Mc):.2e}")


if __name__ == "__main__":
    check_F()
    check_G()
    check_H()
