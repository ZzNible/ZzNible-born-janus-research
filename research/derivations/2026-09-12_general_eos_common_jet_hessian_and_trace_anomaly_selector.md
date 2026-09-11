# General-EOS common-jet Hessian and trace-anomaly selector

**Date:** 2026-09-12

## Executive result

The constant-`w` formula can be generalized exactly to an arbitrary isentropic homogeneous equation of state `rho=rho(n)` with conserved particle number. This isolates the precise constitutive combination that can enter a zero-new-DOF freezeout through the already-existing matter action.

Let the physical volume and lapse readouts be
\[
V_\pm=V\exp\!\left(\pm3q+\frac32 s_2q^2+O(q^3)\right),
\qquad
N_\pm=N\exp\!\left(\frac12 n_2q^2+O(q^3)\right).
\]
With fixed particle number `mathcal N`, `n_\pm=mathcal N/V_\pm`.
For one sheet the matter Hamiltonian is
\[
H_m(q)=N(q)E(V(q)),\qquad E(V):=V\rho(\mathcal N/V).
\]
Writing `ell=log(V/V_0)`, thermodynamics gives
\[
\frac{dE}{d\ell}=-Vp,
\]
where `p=n rho_n-rho`, and
\[
\frac{d^2E}{d\ell^2}=V\left[n\frac{dp}{dn}-p\right]
=V\left[(\rho+p)c_s^2-p\right],
\]
with `c_s^2=dp/d rho` whenever `d rho/dn !=0`.

**Status:** `PROVED_HERE` by direct differentiation.
At `q=0`, `ell'=+/-3` and `ell''=3s_2`, while `(log N)''=n_2`. Summing the two sheets therefore gives the exact relative quadratic curvature
\[
\boxed{
B_m^{bare}
=2NV\left[
9\bigl((\rho+p)c_s^2-p\bigr)
+n_2\rho-3s_2p
\right].
}

**Status:** `PROVED_HERE`.

For `p=w rho` with constant `w`, `c_s^2=w`, so this reduces to
\[
2NV\rho[9w^2+n_2-3ws_2],
\]
recovering the previous constant-`w` result exactly.
If the common second jet is four-dimensionally conformal, `n_2=s_2=c_2`, then
\[
\boxed{
B_m^{bare}
=2NV\left[
9\mathcal C_s+c_2(\rho-3p)
\right],
\qquad
\mathcal C_s:=(\rho+p)c_s^2-p.
}
\]
Thus the common-jet term couples exactly to the trace anomaly `rho-3p`, while the ordinary own-sheet curvature is controlled by `mathcal C_s`.

**Status:** `PROVED_HERE`.

For exact radiation, `p=rho/3`, `c_s^2=1/3`, hence `mathcal C_s=rho/9` and `B_m^{bare}=2NV rho>0`, independent of `c_2`.
Define the dimensionless constitutive selector
\[
\Xi_m:=\frac{\mathcal C_s}{\rho}
=\left(1+\frac p\rho\right)c_s^2-\frac p\rho.
\]
Then for a conformal common jet
\[
\frac{B_m^{bare}}{2NV\rho}
=9\Xi_m+c_2\left(1-3\frac p\rho\right).
\]
This is the coefficient that must be inserted into the full bordered Hessian; by itself it is not yet the physical stability eigenvalue.

**Status:** `PROVED_HERE` for the bare matter contribution; its Born--Janus role after constraint reduction remains `OPEN`.

A QCD crossover can therefore affect the reduced problem through two independent measured functions: `p/rho` (trace anomaly) and `c_s^2` (compressibility). It is not captured by a single effective `w(T)` unless `c_s^2=w` happens to hold.
## Thermal/QCD interpretation at vanishing chemical potential

The conserved scalar `n` need not be literal particle number. For an adiabatic zero-chemical-potential perfect fluid one may use the conserved entropy current, with `n=s` the entropy density and `rho=rho(s)`. Then `d rho=T ds` and `p=sT-rho=s rho_s-rho`, so the same derivation applies without assuming conservation of quark/gluon particle number.

Moreover
\[
c_s^2=\frac{dp}{d\rho}=\frac{s}{T\,ds/dT},
\]
and therefore
\[
\boxed{\mathcal C_s=(\rho+p)c_s^2-p
=\frac{s^2}{ds/dT}-p.}
\]

**Status:** `KNOWN_THEOREM` thermodynamics plus `PROVED_HERE` substitution. This makes lattice-QCD `p(T),rho(T),c_s^2(T)` directly usable in the Born--Janus Hessian test, but no QCD-driven crossing is claimed yet.
