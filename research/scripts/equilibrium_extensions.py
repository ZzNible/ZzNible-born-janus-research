"""Extensions of the unsupported equilibrium (pass of 2026-12-14).

X1  Rods with signed densities (a Schwarzschild-type body is a rod of half-length m and
    density +1/2 on its own sheet, -1/2 seen from the other sheet).  On the axis, between
    rods, k = sum over separated pairs of 4 s_i s_j ln[(a_j-b_i)(b_j-a_i)/((a_j-a_i)(b_j-b_i))].
    Checked against a numerical integration of the Weyl quadrature.
X2  Exact symmetric balance for three such bodies (m, mu, m), centres at -L/2, 0, L/2:
        mu = [2 m^2 - L^2 + L sqrt(L^2 - 3 m^2)] / (2m) = m/4 - (9/16) m^3/L^2 + ...
X3  Newtonian small oscillations of the point-mass equilibrium (m, m/4, m): one stable
    axial mode, omega^2 = 36 G m/L^3; a doubly degenerate unstable bending mode,
    omega^2 = -18 G m/L^3; a neutral dilation.
X4  Newtonian polygon family: N masses m on a regular N-gon around a central mass of the
    other sheet, mu/m = sum_{k=1}^{N-1} 1/(4 sin(pi k/N)).
"""
import sympy as sp
import mpmath as mp

Rat = sp.Rational
rho, z = sp.symbols("rho z", positive=True)


def rod_U(rods):
    U = 0
    for (c, half, s) in rods:
        a, b = c - half, c + half
        Ra, Rb = sp.sqrt(rho**2 + (z - a)**2), sp.sqrt(rho**2 + (z - b)**2)
        U += s * sp.log((Ra + Rb - 2 * half) / (Ra + Rb + 2 * half))
    return U


def axis_k_numeric(U, z_in, z_out):
    kr = sp.lambdify((rho, z), rho * (sp.diff(U, rho)**2 - sp.diff(U, z)**2), "mpmath")
    kz = sp.lambdify((rho, z), 2 * rho * sp.diff(U, rho) * sp.diff(U, z), "mpmath")
    c, r = (z_out + z_in) / 2, (z_out - z_in) / 2

    def f(th):
        rr, zz = r * mp.sin(th), c + r * mp.cos(th)
        return kr(rr, zz) * r * mp.cos(th) - kz(rr, zz) * r * mp.sin(th)
    eps = mp.mpf("1e-9")
    return mp.quad(f, mp.linspace(eps, mp.pi - eps, 9))


def axis_k_formula(rods, zpt):
    tot = 0
    for i, (ci, hi, si) in enumerate(rods):
        for (cj, hj, sj) in rods[i + 1:]:
            if ci + hi < zpt < cj - hj:
                ai, bi, aj, bj = ci - hi, ci + hi, cj - hj, cj + hj
                tot += 4 * si * sj * mp.log((aj - bi) * (bj - ai) / ((aj - ai) * (bj - bi)))
    return tot


def check_X1():
    mp.mp.dps = 20
    worst = 0
    for signs in [(1, -1, 1), (1, 1, -1), (1, 1, 1)]:
        rods = [(mp.mpf("-1.3"), mp.mpf("0.2"), signs[0] * mp.mpf("0.5")),
                (mp.mpf("0.1"), mp.mpf("0.15"), signs[1] * mp.mpf("0.5")),
                (mp.mpf("1.5"), mp.mpf("0.25"), signs[2] * mp.mpf("0.5"))]
        U = rod_U([(sp.Float(str(c), 25), sp.Float(str(h), 25), sp.Float(str(s), 25)) for c, h, s in rods])
        for zpt in (mp.mpf("-0.6"), mp.mpf("0.8")):
            worst = max(worst, abs(axis_k_numeric(U, zpt, mp.mpf(6)) - axis_k_formula(rods, zpt)))
    print("X1 signed rods: axis value from the quadrature versus pair formula, max difference:", mp.nstr(worst, 3))


def check_X2():
    m, L = sp.symbols("m L", positive=True)
    mu = (2 * m**2 - L**2 + L * sp.sqrt(L**2 - 3 * m**2)) / (2 * m)
    kap12 = sp.log(((L / 2)**2 - (m + mu)**2) / ((L / 2)**2 - (m - mu)**2))
    kap13 = sp.log((L**2 - 4 * m**2) / L**2)
    bal = sp.simplify(sp.exp(kap12) - sp.exp(kap13))
    e = sp.Symbol("e", positive=True)
    ser = sp.series((mu / m).subs(m, e * L), e, 0, 5).removeO()
    print("X2 exact balance for three spherical bodies: residual of kappa(1,2) = kappa(1,3):", bal,
          "; mu/m =", ser, " with e = m/L")
    mp.mp.dps = 20
    mn, Ln = mp.mpf("0.3"), mp.mpf(2)
    mun = (2 * mn**2 - Ln**2 + Ln * mp.sqrt(Ln**2 - 3 * mn**2)) / (2 * mn)
    rods = [(-Ln / 2, mn, mp.mpf("0.5")), (mp.mpf(0), mun, -mp.mpf("0.5")), (Ln / 2, mn, mp.mpf("0.5"))]
    U = rod_U([(sp.Float(str(c), 25), sp.Float(str(h), 25), sp.Float(str(s), 25)) for c, h, s in rods])
    kin = axis_k_numeric(U, mp.mpf("0.45"), mp.mpf(6))
    kbad = axis_k_formula([(-Ln / 2, mn, mp.mpf("0.5")), (mp.mpf(0), mn / 4, -mp.mpf("0.5")),
                           (Ln / 2, mn, mp.mpf("0.5"))], mp.mpf("0.45"))
    print(f"   m = 0.3, L = 2: mu = {mp.nstr(mun, 10)} (Newtonian m/4 = 0.075); k on the inner axis ="
          f" {mp.nstr(kin, 3)} ; with mu = m/4 instead: k = {mp.nstr(kbad, 5)}")


def check_X3():
    m, L = sp.Integer(1), sp.Integer(1)
    mu = Rat(1, 4)
    q = sp.symbols("x1 y1 z1 x2 y2 z2 x3 y3 z3", real=True)
    P = [sp.Matrix(q[0:3]), sp.Matrix(q[3:6]), sp.Matrix(q[6:9])]
    d = lambda i, j: sp.sqrt(((P[i] - P[j]).T * (P[i] - P[j]))[0])
    E = -m * m / d(0, 2) + m * mu / d(0, 1) + m * mu / d(2, 1)
    eq = dict(zip(q, [-L / 2, 0, 0, 0, 0, 0, L / 2, 0, 0]))
    grad = [sp.simplify(sp.diff(E, v).subs(eq)) for v in q]
    H = sp.hessian(E, q).subs(eq)
    M = sp.diag(m, m, m, mu, mu, mu, m, m, m)
    ev = (M.inv() * H).eigenvals()
    print("X3 Newtonian equilibrium (m, m/4, m): gradient zero:", all(g == 0 for g in grad),
          "; omega^2 in units G m/L^3 (value: multiplicity):", {str(k): v for k, v in ev.items()})
    yr = 365.25
    t0 = yr / (2 * mp.pi)                          # sqrt(L^3/(G m)) for 1 AU and one solar mass, in days
    print(f"   one solar mass, L = 1 AU: stable axial period = {float(2 * mp.pi * t0 / 6):.1f} d ;"
          f" e-folding time of the bending mode = {float(t0 / mp.sqrt(18)):.1f} d")


def check_X4():
    out = []
    for N in range(2, 7):
        ratio = sum(1 / (4 * sp.sin(sp.pi * k / N)) for k in range(1, N))
        # verify: net radial force on one outer body vanishes
        pts = [(sp.cos(2 * sp.pi * k / N), sp.sin(2 * sp.pi * k / N)) for k in range(N)]
        fx = -ratio / 1 + 0                                   # repulsion from the centre, outward = +x for body 0
        fx = ratio * 1                                        # outward
        for k in range(1, N):
            dx, dy = pts[k][0] - 1, pts[k][1]
            fx += dx / (dx**2 + dy**2)**Rat(3, 2)             # attraction towards body k
        out.append((N, sp.nsimplify(sp.simplify(ratio)), float(ratio), sp.simplify(fx) == 0))
    print("X4 polygon family, mu/m and radial balance:", out)


if __name__ == "__main__":
    check_X1()
    check_X2()
    check_X3()
    check_X4()
