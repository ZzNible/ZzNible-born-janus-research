"""Two-sheet cover in the Kerr family (pass of 2026-12-14, second part).

Following the "two-fold cover" intuition of the Janus programme.

K1  Kerr Ernst potential: E = (xi - 1)/(xi + 1), xi = (r - M - i a cos(theta))/M.
K2  The Janus deck of BJ-C341 (Ernst inversion E -> 1/E) is xi -> -xi, i.e. the point
    reflection (r - M, cos theta) -> -(r - M, cos theta):  r -> 2M - r, theta -> pi - theta.
K3  Weyl coordinates rho_W = sqrt(Delta) sin(theta), z = (r - M) cos(theta) are invariant:
    the Weyl half-plane is covered twice, and the two pre-images are Janus partners.
K4  Metric identity: Kerr(-M, a) at (r - 2M, theta) = Kerr(M, a) at (2M - r, pi - theta),
    component by component.  The partner metric is the same Kerr metric read at the
    mirror point; the mirror of r > 2M is the sheet r < 0, where the mass appears negative.
K5  Schwarzschild in isotropic radius: reflection R: rho -> -rho (mass sign) and inversion
    I: rho -> M^2/(4 rho) (sign of the lapse) commute; four regions (+-M, +-lapse).
"""
import sympy as sp

r, th, M, a = sp.symbols("r theta M a", positive=True)
rho = sp.symbols("rho", real=True, nonzero=True)


def ernst(MM, rr, tt):
    return 1 - 2 * MM / (rr - sp.I * a * sp.cos(tt))


def kerr_components(MM, rr, tt):
    Sig = rr**2 + a**2 * sp.cos(tt)**2
    Del = rr**2 - 2 * MM * rr + a**2
    return {"tt": -(1 - 2 * MM * rr / Sig),
            "tphi": -2 * MM * a * rr * sp.sin(tt)**2 / Sig,
            "rr": Sig / Del,
            "thth": Sig,
            "phiphi": (rr**2 + a**2 + 2 * MM * a**2 * rr * sp.sin(tt)**2 / Sig) * sp.sin(tt)**2}


def check_K1_K2_K3():
    xi = (r - M - sp.I * a * sp.cos(th)) / M
    k1 = sp.simplify((xi - 1) / (xi + 1) - ernst(M, r, th)) == 0
    k2 = sp.simplify(ernst(M, 2 * M - r, sp.pi - th) * ernst(M, r, th) - 1) == 0
    xi_m = xi.subs({r: 2 * M - r, th: sp.pi - th}, simultaneous=True)
    k2b = sp.simplify(xi_m + xi) == 0
    Del = lambda rr: rr**2 - 2 * M * rr + a**2
    k3 = (sp.simplify(Del(2 * M - r) - Del(r)) == 0
          and sp.simplify((2 * M - r - M) * sp.cos(sp.pi - th) - (r - M) * sp.cos(th)) == 0
          and sp.simplify(sp.sin(sp.pi - th) - sp.sin(th)) == 0)
    print("K1 Ernst potential of Kerr = (xi - 1)/(xi + 1), xi = (r - M - i a cos)/M :", k1)
    print("K2 E at the mirror point (2M - r, pi - theta) = 1/E :", k2, "; xi -> -xi :", k2b)
    print("K3 Weyl coordinates (sqrt(Delta) sin, (r - M) cos) unchanged at the mirror point :", k3)


def check_K4():
    partner = kerr_components(-M, r - 2 * M, th)          # Janus partner of BJ-C341
    mirror = kerr_components(M, 2 * M - r, sp.pi - th)    # same Kerr metric at the mirror point
    ok = {k: sp.simplify(partner[k] - mirror[k]) == 0 for k in partner}
    print("K4 Kerr(-M,a)(r - 2M, theta) = Kerr(M,a)(2M - r, pi - theta), by component :", ok)
    x = sp.symbols("x", positive=True)
    far = sp.series(kerr_components(M, -1 / x, th)["tt"], x, 0, 2)
    print("   far region of the sheet r < 0 (r = -1/x): g_tt =", far, " -> mass -M")
    rp, rm = M + sp.sqrt(M**2 - a**2), M - sp.sqrt(M**2 - a**2)
    print("   the reflection exchanges the horizons: 2M - r_+ - r_- =", sp.simplify(2 * M - rp - rm),
          "; fixed surface r = M")


def check_K5():
    psi = lambda x_: 1 + M / (2 * x_)
    chi = lambda x_: 1 - M / (2 * x_)
    R = lambda x_: -x_
    Iv = lambda x_: M**2 / (4 * x_)
    refl = sp.simplify(psi(R(rho)) - chi(rho)) == 0 and sp.simplify(chi(R(rho)) - psi(rho)) == 0
    lapse = sp.simplify(chi(Iv(rho)) / psi(Iv(rho)) + chi(rho) / psi(rho)) == 0
    space = sp.simplify(psi(Iv(rho))**4 * sp.diff(Iv(rho), rho)**2 - psi(rho)**4) == 0 and \
        sp.simplify(psi(Iv(rho))**4 * Iv(rho)**2 - psi(rho)**4 * rho**2) == 0
    comm = sp.simplify(R(Iv(rho)) - Iv(R(rho))) == 0
    print("K5 isotropic Schwarzschild: R (rho -> -rho) swaps (psi, chi), i.e. M -> -M :", refl,
          "; I (rho -> M^2/4rho) is an isometry of space :", space, "and flips the lapse :", lapse,
          "; R and I commute :", comm)
    Mv = sp.Integer(1)
    rows = []
    for name, val in [("rho > M/2", sp.Integer(2)), ("0 < rho < M/2", sp.Rational(1, 8)),
                      ("-M/2 < rho < 0", -sp.Rational(1, 8)), ("rho < -M/2", -sp.Integer(2))]:
        p_, c_ = psi(val).subs(M, Mv), chi(val).subs(M, Mv)
        # a region is isometric to mass +M if it is the exterior or its inversion image, to -M otherwise
        mass = "+M" if val > 0 else "-M"
        rows.append((name, mass, "lapse > 0" if c_ / p_ > 0 else "lapse < 0"))
    print("   four regions of the isotropic line:", rows)


if __name__ == "__main__":
    check_K1_K2_K3()
    check_K4()
    check_K5()
