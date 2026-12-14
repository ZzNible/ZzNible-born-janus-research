"""A test particle through the Kerr disk, read with the Janus deck (pass of 2026-12-14, third part).

D1  Axial geodesics of Kerr: rdot^2 = E^2 - Delta/Sigma = E^2 - 1 - 2 V(r),
    V(r) = -M r / (r^2 + a^2).  V is odd in r: a well of depth M/(2a) at r = +a,
    a hill of height M/(2a) at r = -a, and V(0) = 0 on the disk.
D2  Crossing: the particle reaches the far infinity iff E^2 >= 1 + M/a, i.e. iff its speed at
    infinity is at least sqrt(M/(M + a)).  It arrives there with the speed it started with.
    Dropped from rest it just reaches the disk.  Below threshold it turns back at r_t < 0.
D3  Janus reading (deck of BJ-C362): the continued worldline at r~ < 0 is the worldline of a
    particle of the other sheet at r = 2M - r~.  Its potential there is
    V_-(r) = M (r - 2M) / ((r - 2M)^2 + a^2) = M/r + 2 M^2/r^2 + ...  (repulsive).
    For a = 0 this is the reciprocity g_tt -> 1/g_tt.
D4  Horizons on the way: none if a > M; two (one-way passage) if a < M.
D5  One worked case: a = 2M, E = 1.3, proper time from r = 10M to r = -10M.
"""
import sympy as sp
import mpmath as mp

r, M, a, E = sp.symbols("r M a E", positive=True)
rr = sp.symbols("r", real=True)


def check_D1():
    Sig, Del = rr**2 + a**2, rr**2 - 2 * M * rr + a**2
    gtt, grr = -(1 - 2 * M * rr / Sig), Sig / Del            # Kerr on the axis theta = 0 (g_tphi = 0 there)
    rdot2 = sp.simplify((-1 - E**2 / gtt) / grr)              # g^tt E^2 + g_rr rdot^2 = -1
    V = -M * rr / (rr**2 + a**2)
    ok = sp.simplify(rdot2 - (E**2 - 1 - 2 * V)) == 0
    odd = sp.simplify(V.subs(rr, -rr) + V) == 0
    crit = sp.solve(sp.diff(V, rr), rr)
    print("D1 axial motion: rdot^2 = E^2 - 1 - 2V with V = -M r/(r^2 + a^2):", ok, "; V odd:", odd,
          "; extrema at r =", crit, "with V =", [sp.simplify(V.subs(rr, c)) for c in crit], "; V(0) =", V.subs(rr, 0))
    return V


def check_D2(V):
    top = sp.simplify(V.subs(rr, -a))
    Emin2 = sp.simplify(1 + 2 * top)
    vinf = sp.simplify(sp.sqrt(1 - 1 / Emin2))
    print("D2 crossing threshold: E^2 >=", Emin2, "; minimal speed at infinity (units of c):", vinf,
          "= sqrt(M/(M + a)):", sp.simplify(vinf**2 - M / (M + a)) == 0)
    for name, av in [("a = M/2", sp.Rational(1, 2)), ("a = M", 1), ("a = 2M", 2), ("a = 10M", 10)]:
        print(f"   {name:8s}: E_min = {float(sp.sqrt(Emin2.subs({a: av, M: 1}))):.4f}, v_min = {float(vinf.subs({a: av, M: 1})):.4f} c")
    rest = sp.simplify((E**2 - 1 - 2 * V).subs(E, 1))
    print("   dropped from rest (E = 1): rdot^2 =", rest, " -> zero exactly on the disk r = 0, negative beyond")
    rt = sp.solve(sp.Eq(E**2 - 1 - 2 * V, 0), rr)
    print("   turning points below threshold:", [sp.simplify(x) for x in rt])


def check_D3(V):
    Vm = V.subs(rr, 2 * M - r)
    form = M * (r - 2 * M) / ((r - 2 * M)**2 + a**2)
    x = sp.symbols("x", positive=True)
    ser = sp.series(Vm.subs(r, 1 / x), x, 0, 4).removeO().subs(x, 1 / r)
    recip = sp.simplify((1 + 2 * Vm.subs(a, 0)) * (1 - 2 * M / r) - 1) == 0
    print("D3 Janus reading: V at the mirror point =", sp.simplify(Vm), "; equals M(r-2M)/((r-2M)^2+a^2):",
          sp.simplify(Vm - form) == 0)
    print("   far field:", sp.expand(ser), "; for a = 0: (1 + 2V_-)(1 - 2M/r) = 1 (reciprocity):", recip)


def check_D4_D5(V):
    print("D4 horizons Delta = 0 on the way: r = M +- sqrt(M^2 - a^2); none if a > M, two if a < M")
    mp.mp.dps = 20
    Vn = sp.lambdify(rr, V.subs({M: 1, a: 2}), "mpmath")
    En = mp.mpf("1.3")
    f = lambda x_: 1 / mp.sqrt(En**2 - 1 - 2 * Vn(x_))
    tau = mp.quad(f, [-10, -2, 0, 2, 10])
    vdisk = mp.sqrt(En**2 - 1)
    vtop = mp.sqrt(En**2 - 1 - 2 * Vn(-2))
    vwell = mp.sqrt(En**2 - 1 - 2 * Vn(2))
    print(f"D5 a = 2M, E = 1.3 (threshold {float(mp.sqrt(1.5)):.4f}): dr/dtau at r = +2M: {float(vwell):.4f},"
          f" on the disk: {float(vdisk):.4f}, at r = -2M: {float(vtop):.4f};"
          f" proper time from +10M to -10M: {float(tau):.3f} M")


if __name__ == "__main__":
    V = check_D1()
    check_D2(V)
    check_D3(V)
    check_D4_D5(V)
