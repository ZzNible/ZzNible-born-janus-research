"""Toy-model test of the Sectorial-GR-Recovery (SGR) selector.

Idea (BJ-C313..): in the one-parent graph action
    S_BJ[phi, psi_+, psi_-] = S[phi] + S_m^+[phi, psi_+] + S_m^-[J(phi), psi_-]
the plus sector is exactly the base theory (here: phi plays g_+).
Requiring that a pure-minus configuration also obeys the base theory in the
variable phi_- = J(phi) (Janus 2007/2024 field equations with T_+ = 0) for every
minus source forces, off shell,

    S[J(phi)] = S[phi] + const.                                   (SGR)

With DJ|_0 = -I (Janus linear sign), SGR fixes the second jet:

    J(phi) = -phi + J2(phi,phi) + ...,   <K phi, J2(phi,phi)> = -2 S3(phi)
    => J2 = -(2/3) G V(phi,phi) + ker,   V = dS3/dphi,  G = K^{-1}.

Toy base theory (Euclidean lattice, no gauge):
    S[phi] = 1/2 <phi, K phi> + (g/3) sum phi^3,  K = -Laplacian + m^2.
Here V(phi,phi) = g phi^2 and J2 = -(2g/3) G phi^2.

Tests (Delta S(eps) := S[J(eps phi)] - S[eps phi]):
  A. bare antipode J = -phi                  -> Delta S ~ eps^3  (kills cubic vertex)
  B. SGR jet  J0 = -phi - (2g/3) G phi^2      -> Delta S ~ eps^4
  C. J0 + lambda (G E)^2  (handoff mu-shift)  -> Delta S ~ eps^3  (SGR fixes lambda=0)
  D. J0 o (1 + Omega(phi) E), Omega antisym.  -> Delta S ~ eps^4  (trivial residual)
     E(phi) = dS/dphi is the equation of motion.
"""
import numpy as np

rng = np.random.default_rng(7)
n, m2, g = 64, 1.0, 1.0
L = np.diag(-2.0 * np.ones(n)) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
L[0, -1] = L[-1, 0] = 1.0                      # periodic lattice Laplacian
K = -L + m2 * np.eye(n)
G = np.linalg.inv(K)

# smooth random test configuration
k = np.fft.rfftfreq(n) * n
phi0 = np.fft.irfft((rng.normal(size=k.size) + 1j * rng.normal(size=k.size)) * np.exp(-k**2 / 20), n)
phi0 /= np.max(np.abs(phi0))

D = rng.normal(size=(n, n))


def S(p):
    return 0.5 * p @ K @ p + (g / 3.0) * np.sum(p**3)


def E(p):                                       # equation of motion dS/dphi
    return K @ p + g * p**2


def J_bare(p):
    return -p


def J0(p):
    return -p - (2.0 * g / 3.0) * (G @ (p**2))


def J_lambda(p, lam=0.7):
    return J0(p) + lam * (G @ E(p))**2


def J_trivial(p):
    Om = D @ np.diag(p) - np.diag(p) @ D.T      # antisymmetric, linear in phi
    return J0(p + Om @ E(p))


def slope(J):
    eps = np.array([2e-2, 1e-2, 5e-3, 2.5e-3])
    dS = np.array([abs(S(J(e * phi0)) - S(e * phi0)) for e in eps])
    p = np.polyfit(np.log(eps), np.log(dS), 1)[0]
    return p, dS


for name, J in [("A bare antipode      ", J_bare), ("B SGR second jet     ", J0),
                ("C mu-shift lambda=0.7", J_lambda), ("D trivial EOM term   ", J_trivial)]:
    p, dS = slope(J)
    print(f"{name}: Delta S ~ eps^{p:.2f}   (|Delta S| at eps=1e-2: {dS[1]:.2e})")

# E. all-orders construction via a Morse chart: find F with Q(F(phi)) = S(phi),
#    then J = F^{-1} o (-I) o F gives S(J(phi)) = Q(-F) = Q(F) = S(phi).
#    Truncating F at cubic order should give Delta S ~ eps^5.
def F(p):
    F2 = (g / 3.0) * (G @ (p**2))
    F3 = -(g**2 / 18.0) * (G @ (p * (G @ (p**2))))
    return p + F2 + F3


def F_inv(y, iters=60):
    x = y.copy()
    for _ in range(iters):                      # fixed-point / Newton-free iteration
        x = x - (F(x) - y)
    return x


def J_morse(p):
    return F_inv(-F(p))


p5, dS5 = slope(J_morse)
print(f"E Morse-chart J (F to O3): Delta S ~ eps^{p5:.2f}   (|Delta S| at eps=1e-2: {dS5[1]:.2e})")
# its second jet equals the SGR jet J0 (difference is O(eps^3))
e = 1e-2
diff = np.max(np.abs(J_morse(e * phi0) - J0(e * phi0)))
print(f"   |J_morse - J0| at eps=1e-2: {diff:.2e}  (O(eps^3) expected ~1e-6)")

# F. Physical meaning: a pure-minus source t couples as <t, J(phi)>. Solve the
#    parent equation E(phi) + DJ(phi)^T t = 0, then test whether the minus field
#    phi_- = J(phi) obeys the base theory with that source: E(phi_-) + t = 0.
def jac(J, p, h=1e-7):
    return np.array([(J(p + h * e) - J(p - h * e)) / (2 * h) for e in np.eye(n)]).T


def solve_parent(J, t, iters=30):
    p = G @ t                                    # linear order: K phi = -DJ^T t = +t (Janus sign)
    for _ in range(iters):
        Jm = jac(J, p)
        f = E(p) + Jm.T @ t
        # Newton with approximate Hessian K + 2g diag(p)
        Hm = K + 2 * g * np.diag(p)
        p = p - np.linalg.solve(Hm, f)
    return p


src = np.exp(-((np.arange(n) - n / 2) ** 2) / 30.0)
for name, J in [("SGR jet J0          ", J0), ("mu-shift lambda=0.7 ", J_lambda),
                ("bare antipode       ", J_bare)]:
    res = []
    for e in [4e-2, 2e-2, 1e-2]:
        t = e * src
        p = solve_parent(J, t)
        res.append(np.max(np.abs(E(J(p)) + t)))
    order = np.polyfit(np.log([4e-2, 2e-2, 1e-2]), np.log(res), 1)[0]
    print(f"F {name}: minus-sector residual ~ src^{order:.2f}  (at 1e-2: {res[-1]:.1e})")

# G. What the PLUS field (phi itself) looks like around a pure-minus source.
#    Published exact Janus exterior pair: plus metric of a minus mass = GR
#    solution with negated mass, i.e. here E(phi_P) - t = 0.
#    Under SGR the plus field instead obeys E(phi) - t = -(DJ^T + I) t = -DJ2^T t.
#    Measure the mismatch and whether it survives OUTSIDE the source support.
src_c = np.where(np.abs(np.arange(n) - n / 2) < 6, 1.0, 0.0)       # compact source
outside = np.abs(np.arange(n) - n / 2) >= 10
for e in [4e-2, 2e-2, 1e-2]:
    t = e * src_c
    p_sgr = solve_parent(J0, t)
    p_P = G @ t
    for _ in range(30):                          # solve E(p_P) = t
        p_P = p_P - np.linalg.solve(K + 2 * g * np.diag(p_P), E(p_P) - t)
    d = p_sgr - p_P
    print(f"G src={e:.0e}: max|phi_SGR - phi_PetitExterior| = {np.max(np.abs(d)):.2e}, "
          f"outside source = {np.max(np.abs(d[outside])):.2e}")

# H. (2026-12-09 correction to BJ-C317) A local second-jet shift IS allowed by SGR when it
#    comes with its source-supported compensator:  Y = lam*[phi^2 - G(phi * K phi)]
#    = 2*Omega(phi) K phi with Omega = (lam/2)(phi G - G phi) antisymmetric ("hook class").
def J_hook(p, lam=0.7):
    return J0(p) + lam * (p**2 - G @ (p * (K @ p)))


pH, dSH = slope(J_hook)
print(f"H compensated local shift : Delta S ~ eps^{pH:.2f}   (hook class; bare shift C is ~eps^3)")

# I. Universal second-order cross source under SGR (canonical J0): for a pure-plus source t
#    (E(phi) = -t, phi_1 = -G t) the other sheet obeys  E(J0 phi) = +t + (4/3) V(phi_1, phi_1) + O(t^3),
#    i.e. it is sourced by the field stress V, not only by the matter t.
res_I = []
for e in [4e-2, 2e-2, 1e-2]:
    t = e * src
    p = -G @ t
    for _ in range(30):
        p = p - np.linalg.solve(K + 2 * g * np.diag(p), E(p) + t)
    p1 = -G @ t
    res_I.append(np.max(np.abs(E(J0(p)) - t - (4.0 / 3.0) * g * p1**2)))
print(f"I cross-source formula    : residual ~ src^{np.polyfit(np.log([4e-2, 2e-2, 1e-2]), np.log(res_I), 1)[0]:.2f}"
      f"  (at 1e-2: {res_I[-1]:.1e})")

# sanity: the SGR map also maps solutions of the sourced base theory to solutions
# with the expected Janus linear sign: DJ0 at 0 is -I
h = 1e-6
DJ = np.array([(J0(h * e) - J0(-h * e)) / (2 * h) for e in np.eye(n)]).T
print("DJ0 at phi=0 equals -I:", np.allclose(DJ, -np.eye(n), atol=1e-6))
