# Exact 1+1 Legendre toy: normal-velocity readout and HDA mismatch

Date: 2026-08-27

## 1. Purpose

The previous finite-dimensional Legendre toy proved that a shared velocity-dependent readout forces matter dressing of the parent canonical momentum and destroys strict Hamiltonian additivity beyond leading order. The unresolved question was whether the **properly Legendre-completed field theory with lapse and shift** closes its scalar/diffeomorphism algebra.

This note constructs a controlled 1+1 first-class/HDA proxy and computes the normal-normal bracket exactly.

It is a canonical toy, **not** a derivation of the full Cartan/Holst Born-Janus theory.

## 2. Baseline first-class proxy

Take a parent field `q(x)` and two independent matter fields `phi_sigma(x)`, with `sigma=+,-`. Introduce lapse `N` and shift `beta` and the parent normal velocity

\[
u:=\frac{\dot q-\beta q'}{N}.
\]

After Legendre transforming only the matter velocities, use the Routhian

\[
L=\int dx\left\{
N\left(\frac12u^2-\frac12q'^2\right)
+\sum_{\sigma=\pm}
\left[
\pi_\sigma(\dot\phi_\sigma-\beta\phi_\sigma')
-N h_\sigma(Q_\sigma,\phi_\sigma,\pi_\sigma,\phi_\sigma')
\right]
\right\}.
\]

Choose the matter proxy

\[
h_\sigma(Q)
=\frac12\left(e^{-Q}\pi_\sigma^2+e^{Q}\phi_\sigma'^2\right).
\]

For fixed `Q`, each matter sector satisfies the standard 1+1 Virasoro/HDA proxy relation

\[
\{H_\sigma[N],H_\sigma[M]\}
=D_\sigma[NM'-MN'],
\qquad
D_\sigma=\pi_\sigma\phi_\sigma',
\]

because

\[
\frac{\partial h_\sigma}{\partial\pi_\sigma}
\frac{\partial h_\sigma}{\partial\phi_\sigma'}
=\pi_\sigma\phi_\sigma'.
\]

Status: `PROVED_HERE` for this proxy.

## 3. Shared normal-velocity common readout

Take

\[
\boxed{
Q_+=q+\lambda u,
\qquad
Q_-=-q+\lambda u.
}
\]

Define

\[
\tau_\sigma:=\frac{\partial h_\sigma}{\partial Q_\sigma},
\qquad
\Theta:=\tau_++\tau_-.
\]

The parent canonical momentum is

\[
\boxed{
p=\frac{\delta L}{\delta\dot q}=u-\lambda\Theta.
}
\]

This relation is exact (implicit because `Theta` itself is evaluated at `Q_sigma(q,u)`).

Status: `PROVED_HERE`.

Thus

\[
\boxed{u=p+\lambda\Theta.}
\]

The canonical action is

\[
S=\int dt\,dx\left[
p\dot q+\sum_\sigma\pi_\sigma\dot\phi_\sigma
-N\mathcal C-\beta\mathcal D
\right],
\]

with

\[
\boxed{
\mathcal C
=pu-\frac12u^2+\frac12q'^2
+h_+(Q_+)+h_-(Q_-),
}
\]

and

\[
\boxed{
\mathcal D
=pq'+\pi_+\phi_+'+\pi_-\phi_-'.
}
\]

Status: `PROVED_HERE`.

This is the **fully Legendre-completed** Hamiltonian of the toy; no strict-additivity approximation has been made.

## 4. General local scalar-bracket lemma in 1D

For canonical pairs `(Q^I,P_I)` and a local scalar density

\[
\mathcal C=\mathcal C(Q^I,P_I,Q^{I\prime})
\]

with no derivatives of the momenta, direct functional differentiation gives

\[
\boxed{
\{C[N],C[M]\}
=\int dx\,(NM'-MN')
\sum_I
\frac{\partial\mathcal C}{\partial P_I}
\frac{\partial\mathcal C}{\partial Q^{I\prime}}.
}
\]

All ultralocal terms cancel in the antisymmetrization.

Status: `PROVED_HERE`.

For the standard free scalar this reduces to `D[NM'-MN']`.

## 5. Envelope-theorem derivatives of the exact Legendre transform

Because `u` is fixed implicitly by stationarity of the Legendre transform, derivatives of `mathcal C` with respect to canonical variables can be taken at fixed `u` (envelope theorem). Therefore

\[
\boxed{
\frac{\partial\mathcal C}{\partial p}=u,
\qquad
\frac{\partial\mathcal C}{\partial q'}=q',
}
\]

and for each matter sector

\[
\boxed{
\frac{\partial\mathcal C}{\partial\pi_\sigma}
=e^{-Q_\sigma}\pi_\sigma,
\qquad
\frac{\partial\mathcal C}{\partial\phi_\sigma'}
=e^{Q_\sigma}\phi_\sigma'.
}
\]

Status: `PROVED_HERE`.

Hence the exact normal-normal bracket is

\[
\{C[N],C[M]\}
=\int dx\,(NM'-MN')
\left[
 u q'
+\pi_+\phi_+'+\pi_-\phi_-'
\right].
\]

Using `u=p+lambda Theta`,

\[
\boxed{
\{C[N],C[M]\}
=D[NM'-MN']
+\lambda\int dx\,(NM'-MN')\,\Theta q'.
}
\]

Status: `PROVED_HERE` exactly for the toy.

## 6. Exact no-go for the minimal normal-velocity readout + bare diagonal Diff

The shift variation of the starting Routhian gives only

\[
\mathcal D=pq'+\sum_\sigma\pi_\sigma\phi_\sigma'.
\]

But the scalar-scalar bracket closes on

\[
\boxed{
\mathcal D_*=u q'+\sum_\sigma\pi_\sigma\phi_\sigma'
=\mathcal D+\lambda\Theta q'.
}
\]

not on the actual shift constraint `mathcal D`.

For generic independent matter `Theta q'` is not a combination of the existing constraints. In particular, a multiplicative structure function cannot absorb it generically: the coefficient of each matter momentum density already fixes that structure function to unity, leaving `u=p` as the only generic possibility.

Therefore, for `lambda != 0` and generic `Theta q' != 0`,

\[
\boxed{
\{C[N],C[M]\}\not\approx D[NM'-MN'].
}
\]

Status: `REFUTED` for the minimal class

\[
Q_\pm=\pm q+\lambda u
\]

with the bare diagonal spatial-diffeomorphism generator.

This is stronger than the previous reduced strict-additivity warning: **the exact Legendre completion alone does not repair the HDA** in this toy.

## 7. The missing term is precisely a shift/descriptor companion

To identify what is missing, consider the one-parameter readout family

\[
Q_\pm^{(c)}
=\pm q+\lambda\left(u+c\frac{\beta}{N}q'\right).
\]

At `beta=0` the scalar constraint is unchanged, so the normal-normal bracket still closes on

\[
\mathcal D_*=\mathcal D+\lambda\Theta q'.
\]

However the shift variation now gives

\[
\boxed{
\mathcal D_c
=\mathcal D+c\lambda\Theta q'.
}
\]

Status: `PROVED_HERE`.

Therefore the **NN bracket alone** fixes

\[
\boxed{c=1.}
\]

Status: `PROVED_HERE`.

This means that once a common normal-velocity correction dresses the canonical momentum, scalar closure demands a correlated shift/descriptor correction of exactly the same coefficient in this toy.

The `c=1` expression is

\[
Q_\pm^{(1)}
=\pm q+\lambda\frac{\dot q}{N}.
\]

This should **not** be interpreted as a satisfactory covariant physical readout: `dot q/N` is coordinate/folliations dependent. The result only diagnoses the missing canonical ingredient.

## 8. Interpretation for Born-Janus

The toy isolates a structural lesson:

\[
\boxed{
\text{momentum/normal-velocity readout dressing}
\Longrightarrow
\text{paired shift/descriptor dressing is compulsory.}
}
\]

Status: `PROVED_HERE` in the 1+1 toy; extrapolation to Cartan/Holst is `CONJECTURE`.

This mirrors the independently derived Born-Janus clock/frame pull-over, where a normal deformation of the minus readout acquires the state-dependent spatial shift

\[
B_N=N(q_-^{-1}-q_+^{-1})d\widetilde T.
\]

The 1+1 result therefore strengthens the interpretation of the clock/frame term: it is not merely a convenient fix of structure functions but the type of companion required whenever the physical readout depends on a normal/velocity variable.

## 9. What is not proved

The toy does **not** prove that the existing Born-Janus `B_N` has exactly the coefficient/tensor structure needed to cancel all Holst scalar-bracket terms.

It does not test:

- the full `NV` and `VV` brackets for the repaired toy;
- Gauss/Lorentz constraints;
- the hard common TT graph;
- spatially nonlocal clock normalization;
- two different physical metric structure functions.

Therefore full Born-Janus scalar closure remains `CONJECTURE`.

## 10. Next falsifier

The next calculation should no longer ask whether Legendre completion **or** descriptor dressing is sufficient separately. The minimal consistent target must include both simultaneously.

Construct the first-order Cartan/ADM proxy with

1. clock-dressed momentum `Pi_T` / `mathbb K`;
2. the state-dependent shift companion `B_N`;
3. the Legendre-induced matter dressing of the parent momentum;
4. two independent matter sectors;

and compute the `NV` and `NN` brackets in one consistent canonical chart.

A surviving term not proportional to the diagonal Diff/Gauss constraints is the next genuine no-go candidate.
