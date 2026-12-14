"""The "Janus void": a negative mass at the centre of a shell of ordinary matter
(pass of 2026-12-14, fifth part).

Plus sheet = our matter.  A body of the minus sheet sits at the centre; a thin shell of plus
dust (no pressure, no stress) surrounds it.  Everything below is on the plus sheet unless said.

N1  Newtonian balance: a shell element feels its own shell's pull, -m_s/(2R^2), and the push of
    the central minus body, +mu/R^2.  Balance for every R iff m_s = 2 mu (radial mode neutral).
J1  Exact junction (Israel) for a static thin shell between Schwarzschild(m_in) inside and
    Schwarzschild(m_out) outside, areal radius R:
        sigma = (sqrt(f_in) - sqrt(f_out)) / (4 pi R),
        p     = [ (1 - m_out/R)/sqrt(f_out) - (1 - m_in/R)/sqrt(f_in) ] / (8 pi R),   f = 1 - 2m/R.
    The surface stress is derived here from the extrinsic curvature.
J2  Dust (p = 0) with m_in = -mu < 0: (x - y)(x + y - 2xy) = 0, x = m_in/R, y = m_out/R, hence
        m_out = mu R / (R + 2 mu)       (exact),
    shell proper mass M_p = 2 mu sqrt(R/(R + 2 mu)).
J3  Clock normalisation of the closure: the minus body's own geometric mass is
        mu_own = mu R^2 / (R + 2 mu)^2 ,  so  m_out^2 = mu * mu_own.
J4  Radial dynamics of the dust shell (M_p, m_in, m_out fixed):
        Rdot^2 = E + (m_in + m_out)/R + M_p^2/(4 R^2) ;
    the static point is unstable with growth rate M_p/(2 R^2) per unit proper time.
L1  Thin-lens (weak field) map, angles in units of the Einstein angle theta_E of mass mu:
        beta = theta - m(theta)/theta,  m = -1 + 2(1 - sqrt(1 - theta^2/r^2)) (theta < r), 1 (theta > r),
    r = shell angular radius / theta_E.  Umbra: no image for |beta| < beta_u (beta_u -> 2 for r >> 1).
L2  Excess surface density Delta Sigma = Sigma_bar(<xi) - Sigma(xi):
        inside the shell: -mu/(pi xi^2) + (shell term), outside: +mu/(pi xi^2).
L3  Degeneracy: at weak field a minus-sheet density rho_- lenses plus-sheet light exactly like a
    plus-sheet underdensity -rho_-.  For a uniform negative sphere of radius r_c, |Delta Sigma| is
    largest at xi = r_c and vanishes at the centre; for a point it diverges as 1/xi^2.
B1  Order-of-magnitude budget (assumptions stated in the note): negative mass needed to give the
    measured void lensing without dark matter, against the plus mass available for the walls.
"""
import sympy as sp
import mpmath as mp

Rat = sp.Rational
R, mu = sp.symbols("R mu", positive=True)
m = sp.symbols("m", real=True)


def check_N1():
    ms = sp.symbols("m_s", positive=True)
    force = -ms / (2 * R**2) + mu / R**2
    sol = sp.solve(sp.Eq(force, 0), ms)
    print("N1 Newtonian balance: m_s =", sol, "; force for m_s = 2 mu at any R:", sp.simplify(force.subs(ms, 2 * mu)))


def israel(m_in, m_out, RR):
    """Surface energy and pressure of a static shell from the jump of extrinsic curvature."""
    def K(mm):
        f = 1 - 2 * mm / RR
        Ktt = sp.diff(1 - 2 * mm / R, R).subs(R, RR) / (2 * sp.sqrt(f))   # K^tau_tau = f'/(2 sqrt f)
        Kth = sp.sqrt(f) / RR                                               # K^theta_theta = sqrt(f)/R
        return Ktt, Kth
    (a_in, b_in), (a_out, b_out) = K(m_in), K(m_out)
    jt, jth = a_out - a_in, b_out - b_in
    jK = jt + 2 * jth
    S_tt = -(jt - jK) / (8 * sp.pi)
    S_th = -(jth - jK) / (8 * sp.pi)
    return -S_tt, S_th                                                      # sigma = -S^tau_tau, p = S^theta_theta


def check_J1_J2():
    mi, mo = sp.symbols("m_in m_out", real=True)
    sigma, p = israel(mi, mo, R)
    f = lambda mm: 1 - 2 * mm / R
    ok_s = sp.simplify(sigma - (sp.sqrt(f(mi)) - sp.sqrt(f(mo))) / (4 * sp.pi * R)) == 0
    ok_p = sp.simplify(p - ((1 - mo / R) / sp.sqrt(f(mo)) - (1 - mi / R) / sp.sqrt(f(mi))) / (8 * sp.pi * R)) == 0
    print("J1 Israel surface energy and pressure from extrinsic curvature:", ok_s, ok_p)
    x, y = sp.symbols("x y", real=True)
    g = lambda u: (1 - u)**2 * (1 - 2 * (y if u is x else x))
    diff_sq = sp.expand((1 - x)**2 * (1 - 2 * y) - (1 - y)**2 * (1 - 2 * x))
    print("   squared dust condition factorises:", sp.factor(diff_sq), "=",
          sp.simplify(diff_sq - (x - y) * (x + y - 2 * x * y)) == 0)
    mout = mu * R / (R + 2 * mu)
    p0 = sp.simplify(p.subs({mi: -mu, mo: mout}))
    Mp = sp.simplify(4 * sp.pi * R**2 * sigma.subs({mi: -mu, mo: mout}))
    print("J2 m_in = -mu, m_out = mu R/(R + 2 mu): surface pressure =", p0,
          "; proper mass M_p =", Mp, "= 2 mu sqrt(R/(R+2mu)):",
          sp.simplify(Mp - 2 * mu * sp.sqrt(R / (R + 2 * mu))) == 0)
    e = sp.symbols("e", positive=True)
    print("   expansions in e = mu/R: m_out/mu =", sp.series((mout / mu).subs(mu, e * R), e, 0, 3).removeO(),
          "; M_p/mu =", sp.series((Mp / mu).subs(mu, e * R), e, 0, 3).removeO())
    return mout, Mp


def check_J3(mout):
    r, c = sp.symbols("r c", positive=True)
    mm = sp.symbols("m", real=True)
    # inside: psi = c + log sqrt(1 - 2m/r); ghat = e^{2c}(dr^2 + r(r-2m) dOmega^2); g_- = P g_+
    areal = sp.exp(2 * c) * (r - 2 * mm)
    dl_dr = sp.exp(2 * c) * sp.sqrt(1 - 2 * mm / r)
    one_minus = sp.simplify((sp.diff(areal, r) / dl_dr)**2)
    m_minus = sp.simplify((1 - one_minus) * areal / 2)
    print("J3 minus-sheet geometric mass of the inner region =", m_minus, " (= -m e^{2c})")
    e2c = (1 - 2 * mout / R) / (1 + 2 * mu / R)            # continuity of g_tt at the shell
    mu_own = sp.simplify(mu * e2c)
    print("   continuity of the clock at the shell: e^{2c} =", sp.simplify(e2c), "; mu_own =", mu_own,
          "; m_out^2 - mu mu_own =", sp.simplify(mout**2 - mu * mu_own))


def check_J4(mout, Mp):
    RR = sp.symbols("R_t", positive=True)        # running radius of the shell; R is the static radius
    # A - B = M_p/R, A^2 - B^2 = 2 (m_out - m_in)/R  =>  Rdot^2 = A^2 - 1 + 2 m_in/R
    mi, mo, M = sp.symbols("m_in m_out M_p", real=True)
    A = (mo - mi) / M + M / (2 * RR)
    F = sp.expand(A**2 - 1 + 2 * mi / RR)
    form = sp.expand(((mo - mi) / M)**2 - 1 + (mo + mi) / RR + M**2 / (4 * RR**2))
    print("J4 Rdot^2 = E + (m_in + m_out)/R + M_p^2/(4R^2):", sp.simplify(F - form) == 0)
    Fs = form.subs({mi: -mu, mo: mout, M: Mp})
    F0 = sp.simplify(Fs.subs(RR, R))
    F1 = sp.simplify(sp.diff(Fs, RR).subs(RR, R))
    F2 = sp.simplify(sp.diff(Fs, RR, 2).subs(RR, R))
    print("   at the static radius: Rdot^2 =", F0, "; d/dR =", F1, "; d2/dR2 =", F2,
          "= M_p^2/(2R^4):", sp.simplify(F2 - Mp**2 / (2 * R**4)) == 0, "-> growth rate M_p/(2R^2), unstable")
    Eval = sp.simplify(Fs.subs(RR, sp.oo)) if False else sp.simplify(((mout + mu) / Mp)**2 - 1)
    closed = sp.simplify(Fs - Eval * (1 - R / RR)**2)
    print("   exact: Rdot^2 = E (1 - R/R_t)^2 with E =", Eval, ":", closed == 0,
          "-> a displaced shell leaves exponentially, then coasts at speed sqrt(E)")
    G, c, Msun, Mpc = 6.674e-11, 2.998e8, 1.989e30, 3.086e22
    for M15, RMpc in [(1, 10), (10, 20)]:
        g = G * M15 * 1e15 * Msun / (RMpc * Mpc)**2
        t = c / g / 3.156e16
        print(f"   mu = {M15}e15 Msun, R = {RMpc} Mpc: e-folding time ~ c/g = {t:.3g} Gyr")


def lens_map(r):
    def mfun(t):
        return -1 + 2 * (1 - mp.sqrt(1 - t**2 / r**2)) if t < r else mp.mpf(1)
    return lambda t: t - mfun(t) / t


def check_L1():
    mp.mp.dps = 25
    rows = []
    for r in [mp.mpf(3), mp.mpf(10), mp.mpf(30), mp.mpf(100)]:
        b = lens_map(r)
        tmin = mp.findroot(lambda t: mp.diff(b, t), mp.mpf(1))
        rows.append((float(r), float(tmin), float(b(tmin))))
    print("L1 umbra (no image of a source closer than beta_u to the axis), r = shell radius / theta_E:")
    for r, t, bu in rows:
        print(f"   r = {r:5.0f}: caustic ring at theta = {t:.4f}, beta_u = {bu:.5f}")
    G, c, Msun, Gpc = 6.674e-11, 2.998e8, 1.989e30, 3.086e25
    arcmin = 180 * 60 / mp.pi
    for M15, Dd, Ds in [(1, 1, 2), (0.1, 1, 2)]:
        Dds = Ds - Dd                                      # flat-space distances, order of magnitude only
        thE = mp.sqrt(4 * G * M15 * 1e15 * Msun / c**2 * Dds / (Dd * Ds * Gpc))
        print(f"   mu = {M15}e15 Msun, lens at {Dd} Gpc, sources at {Ds} Gpc: theta_E ~ {float(thE * arcmin):.2f} arcmin,"
              f" umbra radius ~ {float(2 * thE * arcmin):.2f} arcmin")


def check_L2():
    xi, Rs = sp.symbols("xi R_s", positive=True)
    Ms = 2 * mu
    Sigma_shell = Ms / (2 * sp.pi * Rs * sp.sqrt(Rs**2 - xi**2))
    Menc_shell = Ms * (1 - sp.sqrt(1 - xi**2 / Rs**2))
    ok = sp.simplify(sp.diff(Menc_shell, xi) - 2 * sp.pi * xi * Sigma_shell) == 0
    DS_in = (-mu + Menc_shell) / (sp.pi * xi**2) - Sigma_shell
    DS_out = mu / (sp.pi * xi**2)
    small = sp.series((DS_in * sp.pi * Rs**2 / mu).subs(xi, sp.Symbol("u", positive=True) * Rs),
                      sp.Symbol("u", positive=True), 0, 2).removeO()
    print("L2 projected shell mass consistent:", ok, "; Delta Sigma inside, units mu/(pi R^2), u = xi/R:", small,
          "; outside: +1/u^2")


def check_L3():
    x = sp.symbols("x", positive=True)                       # x = xi / r_c, units M/(pi r_c^2), M = |negative mass|
    inside = (1 - (1 - x**2)**sp.Rational(3, 2)) / x**2 - sp.Rational(3, 2) * sp.sqrt(1 - x**2)
    d = sp.simplify(sp.diff(inside, x))
    centre = sp.limit(inside, x, 0)
    edge = sp.simplify(inside.subs(x, 1))
    xs = [sp.Rational(k, 10) for k in range(1, 10)]
    vals = [float(inside.subs(x, v)) for v in xs]
    print("L3 uniform sphere of negative mass, |Delta Sigma| in units M/(pi r_c^2): centre", centre, "; edge", edge,
          "; increasing on (0,1):", all(b > a for a, b in zip(vals, vals[1:])), "; outside 1/x^2")


def check_B1():
    rho_c = 2.775e11                      # h^2 Msun / Mpc^3
    Om, Ob = 0.3, 0.05                    # assumed density parameters (LCDM reading of the data)
    for Rv in (20, 30):                   # Mpc/h
        V = 4 / 3 * 3.141592653589793 * Rv**3
        for delta in (-0.5, -0.8):
            need = (abs(delta) * Om - abs(delta) * Ob) * rho_c * V     # baryons trace the void
            need_max_evac = (abs(delta) * Om - Ob) * rho_c * V         # baryons fully evacuated
            walls = Ob * rho_c * V                                     # at most all evacuated baryons
            print(f"B1 R_v = {Rv} Mpc/h, delta = {delta}: negative mass needed {need:.2g} to {max(need_max_evac, 0):.2g} Msun/h ;"
                  f" plus mass in the walls at most {walls:.2g} ; m_s/(2 mu) <= {walls / (2 * max(need_max_evac, 1)):.2f}"
                  f" to {walls / (2 * need):.2f}")


if __name__ == "__main__":
    check_N1()
    mout, Mp = check_J1_J2()
    check_J3(mout)
    check_J4(mout, Mp)
    check_L1()
    check_L2()
    check_L3()
    check_B1()
