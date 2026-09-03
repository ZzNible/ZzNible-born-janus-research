# Weyl weight of a barotrope normalization exactly matches the missing Janus factor

**Date:** 2026-09-03

**Context.** The preceding pass isolated, for the global reciprocal candidate

\[
g_- = \Omega^2 g_+,
\qquad \Omega:=b/a,
\]

the additional matter/pull-over factor required to recover the published/common-marker Janus FLRW transport:

\[
Z_w=\Omega^{3w-1}.
\]

This note asks whether that factor has a non-ad-hoc geometric meaning.

---

## 1. Perfect-fluid current formulation

Use a metric-independent conserved particle-number current density `J^mu` (equivalently a conserved 3-form). Define the scalar number density

\[
n[g,J]
=
\frac{\sqrt{-g_{\mu\nu}J^\mu J^\nu}}{\sqrt{-g}}
\]

for signature `(-,+,+,+)` and a future timelike current.

Under a Weyl rescaling in four spacetime dimensions,

\[
g_{\mu\nu}\mapsto \Omega^2 g_{\mu\nu},
\]

with `J^mu` held fixed as a density,

\[
\sqrt{-g}\mapsto \Omega^4\sqrt{-g},
\]

while

\[
\sqrt{-g_{\mu\nu}J^\mu J^\nu}
\mapsto
\Omega\sqrt{-g_{\mu\nu}J^\mu J^\nu}.
\]

Therefore

\[
\boxed{n\mapsto\Omega^{-3}n.}
\]

Status: `PROVED_HERE`.

This is the standard geometric scaling of a conserved number density and does not use the field equations.

---

## 2. Constant-w barotrope

For an isentropic constant-`w` perfect fluid, write

\[
\boxed{\rho(n)=\kappa_w n^{1+w}.}
\]

Then

\[
p=n\frac{d\rho}{dn}-\rho=w\rho.
\]

Status: `PROVED_HERE`.

The matter action may be written schematically as

\[
S_m=-\int d^4x\sqrt{-g}\,\rho(n).
\]

If `kappa_w` is held fixed, the Weyl scaling is

\[
\sqrt{-g}\,\rho
\mapsto
\Omega^4\sqrt{-g}\,
\kappa_w(\Omega^{-3}n)^{1+w}.
\]

Thus

\[
\boxed{
\sqrt{-g}\,\rho
\mapsto
\Omega^{1-3w}\sqrt{-g}\,\rho.
}
\]

Status: `PROVED_HERE`.

This is exactly the residual factor found independently in the reciprocal metric-only FLRW transport.

---

## 3. The missing factor is the inverse Weyl weight of the fluid normalization

Dimensional analysis of

\[
\rho=\kappa_w n^{1+w}
\]

in units `hbar=c=1` gives

\[
[\rho]=L^{-4},
\qquad
[n]=L^{-3},
\]

hence

\[
\boxed{[\kappa_w]=L^{-1+3w}.}
\]

Status: `PROVED_HERE`.

Therefore the natural Weyl/unit weight of the normalization is

\[
\boxed{
\kappa_w\mapsto
\Omega^{3w-1}\kappa_w.
}
\]

Status: `PROVED_HERE` as a dimensional/Weyl-weight statement.

But the factor on the right is precisely

\[
\boxed{Z_w=\Omega^{3w-1}.}
\]

Hence

\[
\boxed{
Z_w
=\text{Weyl weight of the barotropic microphysical normalization }\kappa_w.
}
\]

Status: `PROVED_HERE` algebraically.

With this transformation,

\[
\sqrt{-g}\rho
\mapsto
\Omega^{1-3w}\Omega^{3w-1}\sqrt{-g}\rho
=\sqrt{-g}\rho,
\]

so the barotropic matter action density becomes Weyl-neutral under the reciprocal sheet scaling.

Status: `PROVED_HERE`.

---

## 4. Two decisive special cases

### Dust

For dust,

\[
w=0,
\qquad
\rho=mn.
\]

Thus

\[
\kappa_0=m,
\]

and

\[
\boxed{m\mapsto\Omega^{-1}m.}
\]

The required repair is therefore exactly

\[
\boxed{Z_{dust}=\Omega^{-1}=a/b.}
\]

Status: `PROVED_HERE` as a Weyl/unit-weight identity.

### Radiation

For radiation,

\[
w=\frac13,
\]

so

\[
[\kappa_{1/3}]=L^0,
\]

and

\[
\boxed{Z_{rad}=1.}
\]

Status: `PROVED_HERE`.

This explains in a single formula why the beta0=4 reciprocal metric readout was already exact for radiation but not for dust: radiation is the conformal/trace-free fixed point, whereas dust carries an explicit inverse-length microphysical scale (the particle mass).

---

## 5. Relation to the stress-tensor trace

For signature `(-,+,+,+)`,

\[
T^\mu{}_{\mu}=-\rho+3p=(-1+3w)\rho.
\]

Therefore

\[
3w-1=\frac{T^\mu{}_{\mu}}{\rho}.
\]

So the logarithmic matter-normalization weight is

\[
\boxed{
d\ln Z_w=(3w-1)d\ln\Omega
=\frac{T^\mu{}_{\mu}}{\rho}\,d\ln\Omega.
}
\]

Status: `PROVED_HERE` for a constant-w perfect fluid.

This makes the radiation fixed point manifest: `T^mu_mu=0` implies `Z=1`.

---

## 6. Why this is potentially the right kind of repair

The factor `Z_w` need not be interpreted as a new scalar field. It can instead be interpreted as a conversion of the dimensional matter normalization between two conformally related readouts.

This is attractive because:

1. it introduces no new canonical pair;
2. it is matter-sector dependent exactly through the equation of state, as the published Janus FLRW factors are;
3. it leaves radiation untouched;
4. for dust it is simply the Weyl weight of mass;
5. it arises from the same reciprocal conformal factor already present in the metric reconstruction.

However, the physical step

\[
\boxed{
\kappa_{w,-}\stackrel{?}{=}
\Omega^{3w-1}\kappa_{w,+}
}
\]

between two **physical** Janus sheets is **not** established by dimensional analysis.

Status: `CONJECTURE`.

A Weyl rescaling can be a change of units/frame, but Janus treats the two metrics as physically distinct readouts. We therefore must not silently turn a unit-weight identity into a spacetime-varying particle mass law.

---

## 7. Precise constructive test

The next calculation must start from a genuine current/3-form matter action on the minus sheet and the parent reconstruction, not insert `Z_w` by hand.

Let

\[
S_{m,-}[g_-,J_-,\kappa_-]
=-\int\sqrt{-g_-}\,
\kappa_-n_-^{1+w}.
\]

The test is whether the full pull-over/reconstruction chain rule naturally contains the combination

\[
\boxed{
\widetilde\kappa_-:=
\Omega^{3w-1}\kappa_-
}
\]

as a **zero-DOF reconstruction/weight**, while simultaneously satisfying:

1. own-sheet conservation `nabla_- T_-=0`;
2. own-sheet geodesic/Euler motion unchanged;
3. diagonal Diff equivariance;
4. no independent canonical momentum for `Omega` beyond the parent gravitational one;
5. correct Janus cross source `V=(b/a)^{3w}` in common-marker FLRW;
6. reciprocity under sheet exchange;
7. compatibility for mixtures of fluids with different `w`.

If these conditions cannot be met, the Weyl-weight observation remains a kinematic coincidence and the reciprocal global branch fails as a Janus completion.

Status of successful realization: `CONJECTURE` pending calculation.

---

## 8. Mixtures are an important falsifier

For

\[
\rho(n)=\sum_i\kappa_i n_i^{1+w_i},
\]

the required factors are species/component dependent:

\[
Z_i=\Omega^{3w_i-1}.
\]

There is no single scalar `Z` multiplying the total stress tensor unless all components have the same `w`.

Status: `PROVED_HERE`.

Therefore a valid completion must transport the **matter action/current variables componentwise** before forming the total stress tensor. A prescription that first forms a total `T_{\mu\nu}` and then multiplies it by one universal scalar is generically insufficient for dust+radiation mixtures.

Status: `PROVED_HERE` under the stated multi-fluid assumptions.

This is a strong discriminator between a genuine chain-rule matter reconstruction and an ad-hoc phenomenological cross-source factor.

---

## 9. Current verdict

The new observation does not rescue the global reciprocal candidate yet, but it sharpens the target substantially:

\[
\boxed{
\text{metric reciprocal factor}
\times
\text{Weyl weight of matter normalization}
\;\Longrightarrow\;
\text{exact Janus FLRW scaling}
}
\]

is `PROVED_HERE` algebraically for each constant-w barotropic component.

The statement

\[
\boxed{
\text{this factorization follows from one Diff-equivariant parent matter action with no new DOF}
}
\]

remains `CONJECTURE` and is now the immediate P0 calculation.
