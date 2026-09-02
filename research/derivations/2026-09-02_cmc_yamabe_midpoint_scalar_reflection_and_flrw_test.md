# CMC-Yamabe midpoint scalar reflection and FLRW test

**Date:** 2026-09-02

This pass constructs a much less arbitrary scalar reflection for the preferred-foliation branch. The midpoint is defined geometrically as the conformal representative satisfying the vacuum CMC Hamiltonian constraint with pure-trace extrinsic curvature. The resulting map is an exact involution, spatial-Diff equivariant, elliptic/nonlocal in space but instantaneous, regular near flat CMC data, and exactly insensitive to TT momentum at fixed metric. Its homogeneous FLRW reduction is unique and simple, but it fails the Janus opposite-acceleration benchmark. This sharply separates a natural field-level completion from phenomenological FLRW conjugacy.

All important claims use the project status vocabulary.

---

## 1. CMC vacuum midpoint

On one preferred CMC leaf write

\[
K_{ij}=A_{ij}+\frac13K q_{ij},
\qquad q^{ij}A_{ij}=0.
\]

The standard Hamiltonian constraint is

\[
\boxed{
R[q]+\frac23K^2-A_{ij}A^{ij}=16\pi G\rho
}
\]

(up to the project's fixed signature convention).

Status: `KNOWN_THEOREM`.

The pure-trace vacuum scalar submanifold is therefore

\[
\boxed{
R[\bar q]+\frac23K^2=0,
\qquad A=0,
\qquad \rho=0.
}
\]

Use this scalar-vacuum condition to define the midpoint of each conformal class at fixed CMC value `K`.

Status: midpoint choice `CONJECTURE`; its mathematical consequences below are `PROVED_HERE`.

---

## 2. Elliptic midpoint equation

For given `(q,K)` seek `u>0` such that

\[
\boxed{\bar q=u^4q}
\]

satisfies

\[
R[\bar q]= -\frac23K^2.
\]

In three dimensions the conformal scalar-curvature formula gives

\[
R[u^4q]
=u^{-5}\left(-8\Delta_q u+R[q]u\right).
\]

Hence `u` solves

\[
\boxed{
\mathcal Y_{q,K}(u)
:=-8\Delta_q u+R[q]u+\frac23K^2u^5=0.
}
\]

Status: `KNOWN_THEOREM` for the conformal transformation formula; `PROVED_HERE` for the midpoint equation.

At flat-slice Minkowski

\[
q=\delta,\qquad K=0,\qquad u=1,
\]

the derivative with respect to `u` is

\[
D_u\mathcal Y=-8\Delta.
\]

On the usual asymptotically-flat weighted spaces with normalization `u->1`, or on a compact negative-Yamabe CMC branch with the corresponding normalization, the relevant elliptic block is locally invertible after removing its standard zero modes.

Status: `KNOWN_THEOREM` + conditional local application `PROVED_HERE`.

Thus an implicit-function theorem gives a unique smooth `u[q,K]` in a neighbourhood where this elliptic inverse exists.

Status: `PROVED_HERE` under the stated function-space hypothesis.

---

## 3. Exact scalar reflection

Define

\[
\boxed{
\mathscr R_K(q):=u[q,K]^8q.
}
\]

The midpoint is

\[
\bar q=u^4q.
\]

For

\[
q_-:=u^8q,
\]

the conformal factor which maps `q_-` back to the same midpoint is `u^{-1}`, because

\[
(u^{-1})^4q_-=u^4q=\bar q.
\]

Therefore

\[
\boxed{
\mathscr R_K^2=I.
}
\]

Status: `PROVED_HERE`.

Because the midpoint equation is geometrically natural, for every spatial diffeomorphism preserving the boundary/end structure,

\[
\boxed{
\mathscr R_K(\varphi^*q)=\varphi^*\mathscr R_K(q)
}
\]

when `K` is transformed as the corresponding CMC scalar.

Status: `PROVED_HERE`.

Thus this construction does not require a separately chosen Fourier projector or Green function once the boundary/normalization class is fixed.

Status: `PROVED_HERE`.

---

## 4. Linear grading around a constant-curvature midpoint

Let `q_0` satisfy

\[
R[q_0]=-\frac23K^2
\]

and set `u=1+\alpha`.

At fixed `K`, the linearized midpoint equation is

\[
\boxed{
\left(-8\Delta_{q_0}+\frac83K^2\right)\alpha
+\delta R[h]=0
}
\]

when `q_0` is the constant-curvature CMC midpoint.

Status: `PROVED_HERE`.

The reflected metric varies as

\[
\boxed{
D\mathscr R_K[h]=h+8\alpha q_0.
}
\]

For a TT perturbation on a constant-curvature background,

\[
\delta R[h^{TT}]=0,
\]

hence

\[
\boxed{D\mathscr R_K[h^{TT}]=h^{TT}.}
\]

Status: `PROVED_HERE`.

For a pure spatial gauge perturbation, `delta R=L_xi R=0` because the midpoint scalar curvature is constant, so the gauge direction is even modulo the ordinary pullback.

Status: `PROVED_HERE`.

For the physical scalar/conformal direction, the conformal logarithm changes sign around the midpoint, so the constrained scalar is odd modulo spatial gauge.

Status: `PROVED_HERE` locally.

At flat `K=0`, with `q=delta+h`,

\[
-8\Delta\alpha+R^{(1)}[h]=0,
\]

and

\[
D\mathscr R_0[h]
=h+\Delta^{-1}R^{(1)}[h]\,\delta.
\]

For `h_ij=2psi delta_ij`, this gives

\[
\boxed{h^-_{ij}=-2\psi\delta_{ij}},
\]

while TT and gauge perturbations are even. In the flat scalar projector language this agrees with `Gamma_J` on the spatial-Diff quotient; the difference in a generic scalar representative is pure longitudinal gauge.

Status: `PROVED_HERE`.

---

## 5. Safe momentum dependence

The midpoint depends on the momentum only through the CMC trace `K`.

For a TT momentum variation at fixed `q`,

\[
D_\pi K[\delta\pi^{TT}]=0.
\]

Therefore

\[
\boxed{
D_\pi\mathscr R_K[\delta\pi^{TT}]=0
}
\]

exactly.

Status: `PROVED_HERE`.

Thus this readout avoids the direct TT kinetic-pressure instability previously proved for generic explicit `pi_TT` dependence.

Status: `PROVED_HERE` under the same stability assumptions as the prior no-go.

At flat Minkowski, the dependence of the midpoint equation on `K` begins as `K^2`, so

\[
\boxed{D_K\mathscr R_K|_{K=0}=0.}
\]

Status: `PROVED_HERE`.

Hence the healthy linear/quadratic vacuum TT spectrum obtained earlier is not modified by a linear momentum readout term.

---

## 6. Forced TT-energy scalar response

Define the scalar Hamiltonian combination

\[
\Xi[q,K]:=R[q]+\frac23K^2.
\]

The midpoint obeys

\[
\Xi[\bar q,K]=0.
\]

The parent constraint is

\[
\Xi[q,K]=A^2+16\pi G\rho.
\]

Status: `KNOWN_THEOREM`.

Because the reflection reverses the conformal displacement from the `Xi=0` midpoint while leaving the free TT datum common, its tangent action reverses the scalar response generated by `A^2` and matter while leaving the homogeneous TT mode untouched.

Status: `PROVED_HERE` at tangent/leading forced order; full nonlinear source sign is not exact.

Writing `q=e^{4s}\bar q`, one has

\[
R[q]
=e^{-4s}\left(\bar R-8\bar\Delta s-8|\bar\nabla s|^2\right),
\]

whereas for the reflected metric `q_-=e^{-4s}\bar q`,

\[
R[q_-]
=e^{4s}\left(\bar R+8\bar\Delta s-8|\bar\nabla s|^2\right).
\]

Hence

\[
\Xi_-=-\Xi_++O(s^2, s\nabla^2s,|\nabla s|^2)
\]

around the midpoint, but not as an exact nonlinear identity.

Status: `PROVED_HERE`.

This is sufficient to realize the desired linear constrained-scalar sign and the leading common-TT forced scalar correction without adding a second TT pair.

Status: `PROVED_HERE` at the stated perturbative order.

---

## 7. Exact FLRW reduction of the natural midpoint

Take hyperbolic FLRW data

\[
q_{ij}=a^2\gamma^{(-1)}_{ij},
\qquad
K=-3H=-3\frac{\dot a}{a}.
\]

For a homogeneous `u`,

\[
R[u^4q]= -\frac{6}{u^4a^2}.
\]

The midpoint condition

\[
R[\bar q]= -\frac23K^2
=-6\frac{\dot a^2}{a^2}
\]

therefore gives

\[
\boxed{u^4=\frac1{\dot a^2}}.
\]

The reflected metric has

\[
q_-=u^8q=b^2\gamma^{(-1)},
\]

so

\[
\boxed{
b=\frac{a}{\dot a^2}
}
\]

on the expanding branch.

Status: `PROVED_HERE`.

This relation is universal: it does not use an EOS label or a matter-dependent compensator.

---

## 8. FLRW falsification against exact Janus opposite acceleration

Let the plus branch be

\[
\dot a^2=1-s,
\qquad
s=\lambda a^{-n},
\qquad
n=1+3w>0.
\]

Then the natural CMC-Yamabe reflection gives

\[
\boxed{b=\frac{a}{1-s}.}
\]

Using `ds/da=-ns/a`,

\[
\boxed{
\dot b
=\frac{1-(n+1)s}{(1-s)^{3/2}}
}
\]

and therefore

\[
\boxed{
\dot b^2
=\frac{[1-(n+1)s]^2}{(1-s)^3}.
}
\]

Status: `PROVED_HERE`.

Differentiating once more,

\[
\boxed{
\ddot b
=
\frac{n s}{2a}
\frac{(2n-1)+(n+1)s}{(1-s)^2}.
}
\]

Status: `PROVED_HERE`.

For dust (`n=1`) and radiation (`n=2`) in the physical plus branch `0<s<1`, this is positive:

\[
\boxed{\ddot b>0.}
\]

But the published Janus minus branches have opposite acceleration, `ddot b<0`, in those eras.

Therefore the canonical CMC-vacuum-Yamabe midpoint reflection is

\[
\boxed{\texttt{REFUTED}}
\]

as an exact reproduction of the published FLRW Janus dynamics with the same chronological parameter.

This does **not** refute it as a field-level scalar readout candidate for a corrected completion.

---

## 9. Uniqueness of the midpoint coefficient on Milne

One might try to replace the target by

\[
R[\bar q]=-cK^2.
\]

For hyperbolic FLRW this gives

\[
u^4=\frac{2}{3c\dot a^2}.
\]

Demanding that the common Milne vacuum `dot a=1` be a fixed point (`u=1`) forces

\[
\boxed{c=\frac23.}
\]

Status: `PROVED_HERE`.

Thus within the simple local target family `Rbar=-cK^2`, the vacuum Hamiltonian coefficient `2/3` is not tunable if Milne is to be fixed. The FLRW failure cannot be repaired by changing this one coefficient without moving the vacuum midpoint.

Status: `PROVED_HERE`.

---

## 10. Schwarzschild / global-charge limitation

For time-symmetric vacuum data,

\[
K=0,
\qquad R[q]=0.
\]

If the normalized scalar-flat representative is already `q` (for example on a complete regular scalar-flat component with the chosen end conditions), the midpoint equation gives `u=1` and hence

\[
\boxed{\mathscr R_0(q)=q.}
\]

Status: `PROVED_HERE` under the uniqueness/boundary assumptions.

Therefore this local scalar reflection does not by itself implement the JSG asymptotic mass rule

\[
M\mapsto-M
\]

for Schwarzschild-like vacuum data.

Status: `PROVED_HERE`.

A separate finite-dimensional/global charge reconstruction remains necessary if the JSG charge grading is retained.

Status: prior/current `CONJECTURE` as part of the full completion.

---

## 11. Architectural conclusion

The CMC-Yamabe midpoint removes a major ambiguity:

\[
\boxed{
q\xrightarrow{\text{unique elliptic midpoint}}\bar q
\xrightarrow{s\to-s}q_-
}
\]

is a concrete, Diff-equivariant, exact involution which realizes the mixed linear grading without arbitrary local projectors and without dangerous TT momentum dependence.

Status: `PROVED_HERE` locally where the elliptic problem is unique.

But it also gives a decisive negative benchmark:

\[
\boxed{
\text{natural local field reflection}
\not\Rightarrow
\text{published Janus FLRW opposite acceleration}.
}
\]

Status: `REFUTED` for exact published FLRW reproduction.

Thus the project now has a genuine fork:

1. keep this natural field-level scalar reflection and accept a modified cosmology;
2. demand the exact published FLRW dust/radiation behavior, which requires additional nonlocal/global synchronization data and is already subject to the two-era universality no-go.

Status: logical fork `PROVED_HERE`.

The next high-value test is to complete the spacetime readout by deriving the lapse reconstruction from CMC preservation and checking whether a natural minus lapse can change the physical/geodesic acceleration sign without reintroducing an arbitrary extra field or violating the quadratic Dirac count.

Status: `CONJECTURE` / next task.
