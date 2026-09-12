# Exact finite-amplitude homogeneous projective completion for dust and radiation

**Date:** 2026-09-12

## Executive result

The weak anchored FLRW PASS can be upgraded to an exact finite-amplitude homogeneous result once three logically distinct objects are kept separate:

1. the one-parent homogeneous scalar dynamics for the plus readout;
2. the physical on-shell endpoint/deck readout relating `a` and `b` with one fixed synchronization phase;
3. the off-slice projective normal extension whose canonical transvection generates the Janus source factor.

The old local `(a,K)` no-go assumed that the same instantaneous endpoint readout Jacobian had to generate the dust/radiation source weights directly. The projective architecture does not make that identification: the endpoint map fixes the physical metric pair on the constraint surface, while the clock-normal projective extension fixes the constraint-normal source representative.

This separation yields an exact one-gravitational-pair minisuperspace completion of the audited 2021 dust and radiation branches, with no second gravitational canonical pair.
## 1. Exact radiation branch

Use the audited radiation equations with one positive charge parameter `D`:

\[
\dot a^2=1-D/a^2,\qquad \dot b^2=1+D/b^2.
\]

The normalized future phases are

\[
\Theta_+(a;D)=\sqrt{a^2-D},\qquad
\Theta_-(b;D)=\sqrt{b^2+D}.
\]

Choose one charge-independent common boundary phase `Delta=0`. Then

\[
\boxed{\Theta_-(b;D)=\Theta_+(a;D)}
\]

implies exactly

\[
\boxed{b^2=a^2-2D.}
\]

Status: `PROVED_HERE`, using the already-audited `SOURCE_JANUS` radiation equations.On the synchronized branch define the common phase `t` by

\[
t=\Theta_+(a;D)=\Theta_-(b;D).
\]

Then the physical readouts are explicit:

\[
\boxed{a(t;D)=\sqrt{t^2+D},\qquad b(t;D)=\sqrt{t^2-D}},
\]

on `t^2>D`. Differentiation gives

\[
\dot a=t/a,\qquad \dot b=t/b,
\]

hence exactly

\[
\dot a^2=1-D/a^2,\qquad
\dot b^2=1+D/b^2,
\]

and

\[
\ddot a=D/a^3,\qquad \ddot b=-D/b^3.
\]

Status: `PROVED_HERE`. No second scale-factor momentum has been introduced: `b` is a readout of the same charge/clock data.The exact relational observables are therefore

\[
\boxed{R(t)=\frac14\log\frac{t^2+D}{t^2-D}},
\]

\[
\boxed{C(t)=\frac14\log\left(1-\frac{D^2}{t^4}\right)}.
\]

Their weak-charge expansion reproduces the previously proved `O(D^2)` odd/common coefficients. This is an exact finite-amplitude continuation of the anchored weak PASS on the common future domain.

Status: `PROVED_HERE`.

## 2. Exact dust branch

Use the corrected audited accelerated dust branch with `A>0`:

\[
\dot a^2=1-A/a,\qquad \dot b^2=1+A/b.
\]

Choose the exact phase primitives

\[
\Theta_+^M(a;A)=\sqrt{a(a-A)}+A\operatorname{arcosh}\sqrt{a/A},
\]

\[
\Theta_-^M(b;A)=\sqrt{b(b+A)}-A\operatorname{arsinh}\sqrt{b/A}.
\]They satisfy

\[
\frac{d\Theta_+^M}{da}=\frac1{\sqrt{1-A/a}},\qquad
\frac{d\Theta_-^M}{db}=\frac1{\sqrt{1+A/b}}.
\]

Impose the same fixed synchronized phase condition

\[
\boxed{\Theta_-^M(b;A)=\Theta_+^M(a;A)}.
\]

This defines a unique local monotone readout `b=B_A(a)` on every regular branch. Differentiating the implicit relation gives

\[
\frac{db}{da}=\frac{\sqrt{1+A/b}}{\sqrt{1-A/a}}.
\]

Therefore, along the plus orbit `dot a=sqrt(1-A/a)`, one obtains identically

\[
\boxed{\dot b=\sqrt{1+A/b}},
\]

and hence the exact audited minus dust equation.

Status: `PROVED_HERE`. The dust map is implicit rather than algebraic, but it is exact.
## 3. General autonomous cross-phase theorem

Let

\[
\dot a=F_+(a;\lambda),\qquad \dot b=F_-(b;\lambda)
\]

be two monotone autonomous branches with nonzero `F_pm`, and define

\[
\Theta_+'=1/F_+,\qquad \Theta_-'=1/F_-.
\]

For any fixed theory-level synchronization constant `Delta_0`, the implicit graph

\[
\boxed{\Theta_-(b;\lambda)-\Theta_+(a;\lambda)=\Delta_0}
\]

obeys

\[
\frac{db}{da}=\frac{F_-}{F_+}.
\]

Consequently, if `a(t)` is the plus solution, the induced readout `b(t)` satisfies the minus equation exactly.

Status: `PROVED_HERE` by the implicit-function theorem and chain rule. This theorem is kinematic and does not assert that the autonomous target flows themselves have been derived from a full 3+1 parent.
## 4. Why `Delta=0` is the minimal charge-independent selector

At zero signed source the two audited branches reduce to the same Milne history. For a synchronization prescription in which `Delta_0` is a fixed theory-level constant independent of the source charge, the zero-source limit of the cross-phase equation is simply

\[
\boxed{b-a=\Delta_0}.
\]

Requiring continuity to the common symmetric branch `a=b` therefore fixes uniquely

\[
\boxed{\Delta_0=0.}
\]

Status: `PROVED_HERE` **within the charge-independent synchronization class**.

This does not exclude a fitted or independently postulated charge-dependent phase `Delta(lambda)` with `Delta(0)=0`. Such a function adds selection freedom and is not fixed by the present theorem.

Status: `OPEN` / nonpredictivity warning.

For radiation the same zero phase is also the unique future-Milne matching with no relative finite translation: an arbitrary constant `Delta_0` gives `b-a -> Delta_0` at infinity. For dust the ordinary Milne intercept is logarithmically divergent, but the same statement holds after the already-required Dollard subtraction.

Status: `PROVED_HERE` for the asymptotic statements in the declared phases.
## 5. Exact source layer from the projective normal extension

The physical endpoint pair `(a,b)` does not by itself need to carry the Janus source Jacobian. Once the endpoints are fixed, choose the already-derived off-slice projective interpolation

\[
\boxed{b(v)=\frac{a}{1-yv},\qquad y=1-a/b,\qquad v=\dot T/N.}
\]

At `v=1` this returns the physical minus scale `b`. Its exact adapted-clock reduction gives

\[
\boxed{\Pi+h-h_v=0},
\]

with

\[
\boxed{h-h_v=b^3[\rho+(b/a-1)S]}.
\]

For dust `S=0`, the extra factor is exactly `1`. For radiation `S=\rho`, it is exactly `b/a` after separating the determinant factor.

Status: previous/current `PROVED_HERE`.

Thus the exact endpoint dynamics and the exact source transport are simultaneously realized without requiring the physical endpoint map `b=B(a,K)` itself to satisfy the old direct-source Jacobian conditions.
## 6. Scope correction of the old local `(a,K)` no-go

The theorem `2026-09-09_local_K_readout_linear_milne_no_go.md` remains correct in its declared class: it assumed one and the same local readout `(M,b)=(Nm(a,K),B(a,K))` had to reproduce simultaneously the physical endpoint tangent and the dust/radiation source weights by its own lapse/normal derivative.

The present construction relaxes exactly that identification while keeping the same physical endpoints. The endpoint map is selected on the constraint surface by the synchronized one-pair deck; the source-normal extension is the projective path in `v`, implemented canonically by the transvection.

Therefore

\[
\boxed{\texttt{REFUTED as a broader inference: failure of direct-source }B(a,K)\texttt{ rules out every one-pair physical endpoint map.}}
\]

Status: `REFUTED` as an overextension of the old theorem, not a retraction of that theorem.

This distinction is essential: endpoint reconstruction and constraint-normal extension are different jets of the source-target map.

Status: `PROVED_HERE`.
## 7. Explicit one-pair endpoint reconstruction

On the plus radiation shell the conserved charge is

\[
D=a^2(1-\dot a^2).
\]

Therefore the exact synchronized minus endpoint can be written directly as a function of the one parent homogeneous state:

\[
\boxed{b=a\sqrt{2\dot a^2-1}}
\]

on the common future domain. Equivalently `b=B(a,p_a)` on any regular Legendre chart.

For dust,

\[
A=a(1-\dot a^2)
\]

and the implicit synchronized equation `Theta_-^M(b;A)=Theta_+^M(a;A)` similarly defines `b=B(a,\dot a)` and hence `B(a,p_a)` locally.

Status: `PROVED_HERE`.

These endpoint maps use no second gravitational canonical pair. Their role is physical readout reconstruction on the constrained homogeneous state, not direct generation of the source-normal Jacobian.
## 8. Finite-amplitude homogeneous completion theorem

Under the following assumptions:

1. the audited 2021 dust or radiation plus first integral is generated by the one-parent homogeneous scalar;
2. one charge-independent synchronized boundary phase is selected, with `Delta=0` fixed by continuity to the common zero-source branch;
3. the minus endpoint is the corresponding cross-phase readout of the same parent state;
4. the off-slice normal extension is the projective interpolation and its full canonical transvection is retained;
5. the two matter sectors remain independent and minimally coupled to their own physical endpoint metrics;

then the homogeneous model has one gravitational canonical pair, two physical metric histories, exact audited dust/radiation source weights, and exact audited plus/minus FLRW histories on every regular monotone branch.

\[
\boxed{\texttt{PROVED_HERE: exact finite-amplitude homogeneous one-parent Janus completion for the audited dust and radiation branches, in the stated projective/synchronized class.}}
\]

This is a minisuperspace theorem. It is not yet a 3+1 completion and does not prove uniqueness of the synchronization principle beyond the charge-independent class.