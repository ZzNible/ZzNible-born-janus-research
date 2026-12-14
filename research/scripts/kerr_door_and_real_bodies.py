"""Does the passage through the Kerr disk survive for a real rotating body?
(pass of 2026-12-14, fourth part)

S1  The Ernst potential of Kerr is 1 + 2 Phi_c with Phi_c = -M / sqrt(w^2 + (z - i a)^2), the
    complex-shifted Newtonian potential (Appell): g_tt of Kerr is exactly -(1 + 2 Re Phi_c).
    Coordinates: w = sqrt(r^2 + a^2) sin(theta), z = r cos(theta).
S2  Re Phi_c is harmonic away from the disk; it is double-valued: the other branch of the
    square root is r -> -r, Phi -> -Phi (the sheet of opposite mass).
S3  Closed-door reading (one sheet, the two faces of the disk identified): the jump of the
    normal derivative gives a surface density  sigma = -M a / (2 pi (a^2 - w^2)^(3/2)) < 0.
    On the axis the potential is then -M |z| / (z^2 + a^2): the same on both sides.
S4  Where is the disk for real bodies?  a = J/(M c) <= (I / M R^2) (v_eq / c) R < R:
    the disk of radius a always lies inside a body that rotates slower than light.
"""
import sympy as sp

r, M, a = sp.symbols("r M a", positive=True)
th = sp.symbols("theta", positive=True)
w, z = sp.symbols("w z", real=True)


def check_S1():
    ww, zz = sp.sqrt(r**2 + a**2) * sp.sin(th), r * sp.cos(th)
    rad = sp.expand(ww**2 + (zz - sp.I * a)**2)
    ok_root = sp.simplify(rad - sp.expand((r - sp.I * a * sp.cos(th))**2)) == 0
    ernst = 1 - 2 * M / (r - sp.I * a * sp.cos(th))
    phi_c = -M / (r - sp.I * a * sp.cos(th))                   # branch sqrt(...) = r - i a cos(theta)
    ok_e = sp.simplify(ernst - (1 + 2 * phi_c)) == 0
    gtt = -(1 - 2 * M * r / (r**2 + a**2 * sp.cos(th)**2))
    ok_g = sp.simplify(gtt + 1 + 2 * sp.re(sp.expand_complex(phi_c))) == 0
    print("S1 w^2 + (z - i a)^2 = (r - i a cos)^2 :", ok_root, "; Ernst = 1 + 2 Phi_c :", ok_e,
          "; g_tt = -(1 + 2 Re Phi_c) :", ok_g)


def check_S2():
    wp = sp.symbols("w", positive=True)
    zr = sp.symbols("z", real=True)
    phi = -M / sp.sqrt(wp**2 + (zr - sp.I * a)**2)
    lap = sp.simplify(sp.diff(phi, wp, 2) + sp.diff(phi, wp) / wp + sp.diff(phi, zr, 2))
    re_phi = -M * r / (r**2 + a**2 * sp.cos(th)**2)
    print("S2 flat Laplacian of Phi_c :", lap, "; other branch r -> -r gives Re Phi -> -Re Phi :",
          sp.simplify(re_phi.subs(r, -r) + re_phi) == 0)


def check_S3():
    c = sp.symbols("c", positive=True)                         # c = cos(theta) on the disk, w = a sqrt(1 - c^2)
    re_phi = -M * r / (r**2 + a**2 * c**2)
    dphi_dr = sp.diff(re_phi, r).subs(r, 0)                    # at the upper face
    dz_dr = c                                                  # z = r cos(theta) at fixed theta, to first order in r
    dphi_dz = sp.simplify(dphi_dr / dz_dr)
    sigma = sp.simplify(2 * dphi_dz / (4 * sp.pi))             # jump = 2 * upper value (potential even in z)
    wsym = sp.symbols("w", positive=True)
    sigma_w = sp.simplify(sigma.subs(c, sp.sqrt(1 - wsym**2 / a**2)))
    target = -M * a / (2 * sp.pi * (a**2 - wsym**2)**sp.Rational(3, 2))
    print("S3 closed door: d Phi/dz on the upper face =", dphi_dz, "; surface density =", sigma,
          "; as a function of w:", sp.simplify(sigma_w - target) == 0, "(= -M a / (2 pi (a^2 - w^2)^(3/2)))")
    zr = sp.symbols("z", real=True)
    axis_closed = -M * sp.Abs(zr) / (zr**2 + a**2)
    print("   axis potential: open door -M z/(z^2 + a^2) (odd); closed door", axis_closed, "(even)")


def check_S4():
    G, cl = 6.674e-11, 2.998e8
    bodies = [("Earth", 5.972e24, 6.371e6, 0.3307, 7.292e-5),
              ("Sun", 1.989e30, 6.957e8, 0.070, 2.87e-6),
              ("millisecond pulsar", 1.4 * 1.989e30, 1.2e4, 0.35, 2 * 3.141592653589793 / 1.5e-3)]
    print("S4 a = J/(M c) = k (v_eq/c) R with k = I/(M R^2); values are orders of magnitude:")
    for name, m, R, k, om in bodies:
        a_len = k * om * R**2 / cl
        m_geo = G * m / cl**2
        print(f"   {name:18s}: a = {a_len:10.3g} m, R = {R:9.3g} m, a/R = {a_len / R:8.2g}, a/M = {a_len / m_geo:8.3g},"
              f" v_eq/c = {om * R / cl:7.2g}")
    print("   bound: k <= 1 and v_eq <= c give a <= R, so the disk is inside the body")


if __name__ == "__main__":
    check_S1()
    check_S2()
    check_S3()
    check_S4()
