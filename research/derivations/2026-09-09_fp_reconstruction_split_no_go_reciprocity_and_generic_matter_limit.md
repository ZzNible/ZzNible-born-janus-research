# FP reconstruction of the projective normal variable, split-independence no-go, reciprocity, and generic-matter limit

**Date:** 2026-09-09

## Executive result

The previous pass found a homogeneous projective normal-velocity representation

\[
 b=\frac{a}{1-aD_n\chi}
\]

that reproduces the source-audited Janus dust/radiation factors and remains lapse-affine for those two effective fluids.  The remaining question was whether `chi` can be reconstructed from the already-existing one-parent state without introducing a new canonical pair.

This note resolves that question in two stages.

1. A **pure-gravity** reconstruction `chi=chi(a,p)` that must work for arbitrary independent dust/radiation splits at the same gravitational point is impossible.  The split-independence condition forces `partial_p chi=0`; the common Milne branch then forces `partial_a chi=0` on the whole branch, killing the required odd first tangent.

2. The project already possesses the minimal escape: the normalized **full coupled FP clock** `T`, which is matter-dressed off shell but carries no independent Cauchy datum.  If the physical slice readouts `a[z],b[z]` are fixed first, define

\[
 f_S[z]:=\frac1a-\frac1b
\]

and on the fixed reference-FP patch

\[
 \boxed{\chi:=T\,\mathfrak s_0(f_S).}
\]

Since `T|_S=0` and `X_NT|_S=N`, one obtains exactly

\[
 \boxed{D_n\chi|_S=f_S=\frac1a-\frac1b.}
\]

Therefore

\[
 \boxed{b=\frac{a}{1-aD_n\chi}}
\]

holds identically on the physical slice for **any preselected pair of scale readouts** `a,b`.  This solves the local reconstruction problem on every regular coupled FP patch without adding a canonical pair.

The construction is also exactly reciprocal.  Under the reduced sheet deck `a<->b`, `f_S` is odd, while the reference gauge coordinate `T` is even in the established anti-symplectic lift.  Hence `chi` is odd.  In the common-marker/same-vector-magnitude convention, the inverse projective relation is then

\[
 a=\frac{b}{1-bD_n\chi_-},\qquad \chi_-=-\chi_+.
\]

A third result sharply limits the scope.  For a nontrivial normal-velocity spatial readout `b=B(y)` with `y=z/N`, lapse affinity of

\[
N\,h(B(y))
\]
for an **open class of independent matter Hamiltonians** forces `B_y=0`.  Thus the projective mechanism can work only for special matter sectors whose metric dependence makes `h(B(y))` affine in `y`.  Dust and radiation do; generic canonical KG matter does not.  In particular, independent homogeneous KG kinetic and potential terms proportional to `b^{-3}` and `b^{3}` cannot both remain lapse-affine for any nontrivial `B(y)`.

Thus the new status is:

- local reconstruction of `chi` with no new DOF: **PASS**, but only using the already-allowed matter-dressed FP normal extension;
- pure-gravity `chi[z]` universal across independent dust/radiation splits: **REFUTED**;
- exact reciprocity of the projective representation: **PASS** in the common-marker deck convention;
- universality for arbitrary minimally coupled matter: **REFUTED** for this single normal-velocity spatial-readout mechanism.

The next decisive question is therefore no longer the existence of `chi` in FLRW.  It is whether the matter-dressed FP/projective normal extension can be embedded in a 3+1 first-class scalar without generating forbidden matter-dependent constraint-normal interactions, and whether a more general normal/lapse completion can cover canonical KG matter.

---

## 1. Homogeneous target after the radiation canonical shift

For the homogeneous oriented dust+radiation sector, after the radiation one-form shift derived in the previous pass, the target parent scalar has the schematic form

\[
\boxed{
C(a,p;D,R)
=C_G(a,p)+D+\frac{R}{a},
}
\]

where `D` and `R` are the independently variable **oriented net** dust and radiation charge coefficients.

Status: `PROVED_HERE` in the stated homogeneous Routh/canonical reduction.

For the Milne `k=-1` gravitational block,

\[
\boxed{
C_G(a,p)=-\frac{p^2}{12a}+3a.
}
\]

Status: prior `PROVED_HERE` / standard FLRW ADM normalization used in the project.

The common vacuum Milne branch is

\[
\boxed{p_0=-6a.}
\]

Status: prior `PROVED_HERE`.

---

## 2. Pure-gravity reconstruction hypothesis

Assume the projective variable is a pure-gravity phase-space functional

\[
\boxed{\chi=\chi(a,p)}
\]

with no explicit dependence on the independent matter charges `D,R`.

Status: candidate under test.

Assume also that the physical scale ratio is a matter-independent gravitational readout

\[
\boxed{\Omega=\Omega(a,p)}
\]

as required by the strict `g_\pm[z]` architecture.

Status: project assumption under test.

The projective reconstruction condition is

\[
\boxed{
a\{\chi,C\}=Y(a,p),
\qquad
Y:=1-\Omega^{-1}.
}
\]

Status: `PROVED_HERE` rewriting of `aD_n chi=1-Omega^{-1}` in the unit homogeneous normal normalization.

---

## 3. Independent dust/radiation split witness

At a fixed gravitational point `(a,p)` on the scalar constraint surface,

\[
C_G(a,p)+D+\frac Ra=0.
\]

If both dust and radiation populations are independently admissible, then on a mixed branch `R` can be varied locally while compensating with

\[
\boxed{\delta D=-\frac{\delta R}{a}}
\]

so that the same gravitational point remains on the scalar constraint surface.

Status: `PROVED_HERE`.

Because the physical metrics are assumed to depend only on `(a,p)`, the target `Y(a,p)` is unchanged by this split variation.

Status: `PROVED_HERE` under the strict readout assumption.

Now

\[
\begin{aligned}
 a\{\chi,C\}
 &=a\{\chi,C_G\}+a\left\{\chi,\frac Ra\right\}\\
 &=a\{\chi,C_G\}+\frac{R}{a}\,\partial_p\chi.
\end{aligned}
\]

Status: `PROVED_HERE` using `{a,p}=1`.

Since the right-hand side must be independent of the freely variable split parameter `R`,

\[
\boxed{\partial_p\chi=0.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Thus any strict universal pure-gravity reconstruction is forced to be configuration-only:

\[
\boxed{\chi=\chi(a).}
\]

Status: `PROVED_HERE` locally on the mixed branch.

---

## 4. Common Milne branch kills the configuration-only clock

With `chi=chi(a)`,

\[
\{\chi,C_G\}
=\chi_a\,\partial_pC_G
=-\chi_a\frac{p}{6a}.
\]

Therefore

\[
\boxed{
a\{\chi,C_G\}=-\frac p6\chi_a.}
\]

Status: `PROVED_HERE`.

On the common Milne branch,

\[
p=-6a,
\qquad
\Omega=1,
\qquad
Y=0.
\]

Hence

\[
\boxed{a\chi_a=0.}
\]

For the open Milne interval `a>0`,

\[
\boxed{\chi_a=0}
\]

all along the branch.

Status: `PROVED_HERE`.

Because this holds for a continuous interval of `a`, `chi` is constant there and all first derivatives of the projective quantity vanish along the common branch.

Status: `PROVED_HERE`.

But the Janus physical weak tangent requires

\[
\Omega=1-2\varepsilon r+O(\varepsilon^2),
\]

so

\[
\boxed{Y=-2\varepsilon r+O(\varepsilon^2)}
\]

for a generic nonzero physical relative perturbation.

Status: prior/current `PROVED_HERE`.

Contradiction.

Therefore

\[
\boxed{
\texttt{REFUTED: a pure-gravity homogeneous }\chi(a,p)\texttt{ reconstructs the projective normal-velocity readout for arbitrary independent dust/radiation splits while preserving a matter-independent }\Omega(a,p)\texttt{ and the odd Janus tangent.}
}
\]

Scope: one homogeneous gravitational canonical pair, independently variable dust/radiation charges, common Milne branch, and strict matter-independent physical readout.

---

## 5. Interpretation of the split no-go

The obstruction is the homogeneous analogue of the earlier stress-polarization result for the York clock.

Two matter states can source the same scalar constraint value at the same gravitational point while having different normal responses because the radiation coefficient depends on `a` whereas dust does not.

Status: `PROVED_HERE`.

Thus the normal reconstruction cannot be a universal function of the gravitational point alone if it is required to encode the different matter normal response.

Status: `PROVED_HERE`.

This does **not** yet refute a matter-dressed constraint-normal/FP extension whose physical slice metric remains matter-independent.

Status: scope statement.

---

## 6. Existing full coupled FP clock supplies the minimal escape

The project already constructed a normalized full coupled FP/York normal coordinate `T` on a regular reference patch such that

\[
\boxed{T|_{\mathcal S}=0}
\]

and for a pure normal descriptor

\[
\boxed{X_NT|_{\mathcal S}=N.}
\]

Status: prior `PROVED_HERE` on the regular full-FP patch.

Crucially, `T` may depend on the complete coupled matter state through the FP operator while carrying **no independent canonical pair**.

Status: prior `PROVED_HERE` / architecture statement.

Let the physical slice scale readouts be fixed first:

\[
\boxed{a_S[z],\qquad b_S[z].}
\]

Status: candidate physical readout data.

Define the sheet-odd slice scalar

\[
\boxed{
f_S[z]:=\frac1{a_S[z]}-\frac1{b_S[z]}.}
\]

Status: definition.

Extend it using the already-fixed reference-leaf section,

\[
\boxed{\widetilde f:=\mathfrak s_0(f_S).}
\]

Status: prior construction applied here.

Now define

\[
\boxed{\chi:=T\,\widetilde f.}
\]

Status: invented reconstructed normal potential; not `SOURCE_JANUS`.

---

## 7. Exact local reconstruction theorem

On the physical slice `T=0`,

\[
\begin{aligned}
X_N\chi
&=(X_NT)\widetilde f+T\,X_N\widetilde f\\
&=Nf_S.
\end{aligned}
\]

Therefore

\[
\boxed{D_n\chi|_{\mathcal S}=f_S.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

But

\[
f_S=\frac1a-\frac1b,
\]

so

\[
1-aD_n\chi
=1-a\left(\frac1a-\frac1b\right)
=\frac ab.
\]

Hence

\[
\boxed{
\frac{a}{1-aD_n\chi}=b.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Thus **every preselected regular pair of homogeneous physical scale readouts `a,b` admits a projective normal-velocity representation on a regular normalized full-FP patch**.

Status: `PROVED_HERE`.

This is a representation theorem, not a dynamics selector: it does not determine `b` from `a`; it provides a fixed variational normal extension of an already-selected physical slice pair.

Status: `PROVED_HERE` scope statement.

---

## 8. No new gravitational degree of freedom

`T` is a reconstructed gauge coordinate on the existing coupled phase space and `f_S` is fixed by the physical slice readouts.

Therefore `chi=T f_tilde` has no independent initial datum.

Status: `PROVED_HERE`.

No momentum `pi_chi` is introduced.

Thus

\[
\boxed{\text{the FP-reconstructed projective variable adds zero canonical pairs}.}
\]

Status: `PROVED_HERE`.

The price is that the **constraint-normal extension** is matter-dressed through the full FP clock.  If the architecture demands a pure-gravity readout off the physical constraint/gauge slice as well as on it, this construction lies outside that stricter class.

Status: scope statement.

---

## 9. Relation to the earlier constraint-normal ambiguity

The project proved that on-shell FLRW charge families do not determine the ambient constraint-normal first readout jet: one may add `C A` without changing on-shell values/tangential first jets.

Status: prior `PROVED_HERE`.

The present formula

\[
\chi=T\widetilde f
\]

supplies an explicit off-shell principle for that missing normal direction: use the already-fixed full coupled FP coordinate and the preselected physical slice source ratio.

Status: `PROVED_HERE` as a construction.

It is not inferred from on-shell FLRW histories alone.

Status: `PROVED_HERE`.

Whether this principle is selected by a deeper Cartan/Born geometry remains

\[
\boxed{\texttt{CONJECTURE}.}
\]

---

## 10. Sheet parity of the reconstructed normal potential

Under the reduced Janus sheet deck,

\[
\boxed{a\longleftrightarrow b.}
\]

Status: definition of the homogeneous sheet exchange.

Therefore

\[
\boxed{f_S\longmapsto-f_S.}
\]

Status: `PROVED_HERE`.

In the established local anti-symplectic lift,

\[
(T,\Pi;Q,P)\mapsto(T,-\Pi;-Q,+P),
\]

so the reference gauge coordinate `T` is even.

Status: prior `PROVED_HERE`.

Hence

\[
\boxed{\chi\longmapsto-\chi.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Thus the reconstructed projective normal potential is naturally **sheet-odd**, while the gauge clock itself remains sheet-even.

---

## 11. Exact reciprocal projective relation

Use the common-marker/same-vector-magnitude convention of the source-audited FLRW benchmark, with the orientation sign of the antichronous minus block handled separately.

Status: convention.

The plus-to-minus relation is

\[
\boxed{
b=\frac{a}{1-aD_n\chi_+}.}
\]

Under sheet exchange,

\[
\chi_-=-\chi_+.
\]

Therefore the inverse candidate is

\[
\boxed{
a=\frac{b}{1-bD_n\chi_-}
=\frac{b}{1+bD_n\chi_+}.}
\]

Status: candidate inverse formula.

Since

\[
D_n\chi_+=\frac1a-\frac1b,
\]

one has

\[
1+bD_n\chi_+
=1+b\left(\frac1a-\frac1b\right)
=\frac ba.
\]

Hence

\[
\boxed{
\frac{b}{1+bD_n\chi_+}=a.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Thus the projective representation is exactly reciprocal under the sheet-odd `chi` deck.

This is a kinematic/minisuperspace reciprocity PASS, not yet a full 3+1 inverse-soldering theorem.

---

## 12. Radiation action remains an exact canonical one-form shift

For homogeneous radiation,

\[
H_r^-[N]=\frac{NQ_r}{b}.
\]

Using the projective representation,

\[
\boxed{
H_r^-[N]
=\frac{NQ_r}{a}-Q_r\dot\chi
}
\]

in zero shift.

Status: previous/current `PROVED_HERE`.

Therefore

\[
L_r^-
=Q_r\dot\theta-H_r^-
=Q_r(\dot\theta+\dot\chi)-\frac{NQ_r}{a}.
\]

Status: `PROVED_HERE`.

Define

\[
\boxed{\theta'=\theta+\chi.}
\]

Then

\[
\boxed{L_r^-=Q_r\dot\theta'-\frac{NQ_r}{a}.}
\]

Status: `PROVED_HERE` locally in the cyclic-charge fluid chart.

If `chi` depends on gravitational momenta, `Q_r d chi` is not a boundary term before fixing `Q_r`, but it is still exactly absorbed into the mixed canonical coordinate `theta'` and adds no phase-space dimension.

Status: `PROVED_HERE`.

This is why the reconstruction may be momentum/nonlocal without introducing higher physical Cauchy data at the homogeneous first-order level.

---

## 13. Why the pure-gravity no-go and FP PASS do not contradict each other

The split no-go assumed

\[
\chi=\chi(a,p)
\]

with no matter dependence in the constraint-normal extension.

The FP construction uses

\[
\chi=T_{full}[z,\psi_+,\psi_-]\,\widetilde f[z].
\]

The physical slice value is

\[
\chi|_S=0
\]

and the physical spatial metric remains the preselected `b_S[z]`, but the normal jet is dressed by the full coupled state through the normalization of `T_full`.

Status: `PROVED_HERE`.

Thus the minimal assumption changed is:

\[
\boxed{
\text{pure-gravity ambient normal extension}
\longrightarrow
\text{matter-dressed FP ambient normal extension, with matter-independent reduced physical metric}.
}
\]

Status: `PROVED_HERE` characterization.

Whether this is acceptable in a final fundamental Janus completion remains

\[
\boxed{\texttt{OPEN}.}
\]

---

## 14. Generic matter projectability theorem for a single normal-velocity spatial readout

Now test universality beyond dust/radiation.

Let

\[
\boxed{y:=\frac zN}
\]

with `z` independent of the lapse in the Legendre partial derivative, and let

\[
\boxed{b=B(y)}
\]

suppressing spectator gravitational variables.

Status: local homogeneous setup.

For an arbitrary own-sheet matter Hamiltonian coefficient

\[
\boxed{H_m[N]=N\,h(B(y);\xi),}
\]

where `xi` denotes independent matter canonical data, define

\[
G(y;\xi):=h(B(y);\xi).
\]

Then

\[
F(N):=NG(z/N).
\]

Direct differentiation gives

\[
\boxed{
\frac{d^2F}{dN^2}
=\frac{y^2}{N}\,G''(y).
}
\]

Status: `PROVED_HERE`.

Moreover

\[
\boxed{
G''
=h_{bb}B_y^2+h_bB_{yy}.
}
\]

Status: `PROVED_HERE`.

If lapse affinity is required for an **open class of independently variable matter Hamiltonians** for which `h_b` and `h_bb` can vary independently at the same gravitational state, then

\[
G''=0
\]

for all such matter data forces

\[
\boxed{B_y=0.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Therefore:

\[
\boxed{
\texttt{REFUTED: a nontrivial single normal-velocity spatial metric readout is universally lapse-projectable for an open class of arbitrary minimally coupled matter Hamiltonians.}
}
\]

Scope: fixed physical lapse magnitude, one homogeneous normal-velocity argument, no additional compensating normal/lapse jet.

---

## 15. Why dust and radiation are exceptional

Dust has

\[
h_d=Q_d,
\]

so

\[
G_d''=0
\]

for every `B(y)`.

Status: `PROVED_HERE`.

Radiation has

\[
h_r=Q_r/B.
\]

For the projective readout

\[
B(y)=\frac{a}{1-y},
\]

one gets

\[
G_r(y)=\frac{Q_r}{a}(1-y),
\]

which is exactly affine in `y`.

Status: `PROVED_HERE`.

Hence `d^2(NG_r(z/N))/dN^2=0`.

Status: `PROVED_HERE`.

The dust/radiation PASS is therefore a genuine special homogeneity property, not evidence of universal matter projectability.

---

## 16. Explicit canonical KG obstruction

For a homogeneous canonical KG field on the minus sheet, suppressing gradients for the sharpest two-term witness,

\[
\boxed{
h_{KG}(b)
=A\,b^{-3}+C\,b^3,
}
\]

where

\[
A=\frac{\pi_\phi^2}{2},
\qquad
C=V(\phi)
\]

up to the fixed coordinate-volume convention.

Status: `KNOWN_THEOREM` / standard homogeneous KG Hamiltonian scaling.

The amplitudes `A,C` are independently variable on an open set of KG initial data/potential values.

Status: `PROVED_HERE` as a local matter-data statement.

Suppose a nontrivial `B(y)` made both the kinetic and potential contributions lapse-affine.  Then both

\[
B(y)^{-3}
\]

and

\[
B(y)^3
\]

would have to be affine functions of `y`:

\[
B^{-3}=u_0+u_1y,
\qquad
B^3=v_0+v_1y.
\]

Status: `PROVED_HERE` from the previous second-derivative criterion.

Multiplying,

\[
1=(u_0+u_1y)(v_0+v_1y).
\]

The quadratic and linear coefficients vanish only with

\[
\boxed{u_1=v_1=0}
\]

on a regular open interval.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{B_y=0.}
\]

Status: `PROVED_HERE`.

Hence

\[
\boxed{
\texttt{REFUTED: the single projective/normal-velocity spatial readout that repairs radiation also supplies a nontrivial lapse-projectable homogeneous canonical KG coupling with independently variable kinetic and potential energies.}
}
\]

This is consistent with the earlier, more detailed mixed-KG Legendre/projectability no-go results.

---

## 17. Consequence for the fundamental completion program

The FP reconstruction solves the **kinematic/normal-extension existence** problem locally for the source-audited dust/radiation cosmological sector.

Status: `PROVED_HERE`.

It does **not** solve the fundamental arbitrary-matter problem.

Status: `PROVED_HERE`.

If the final Janus completion is required to couple arbitrary canonical matter minimally to `g_-` while using the same velocity-dependent spatial readout mechanism to generate the radiation factor, then at least one further structure is necessary:

- a compensating lapse/normal readout jet that vanishes in physical common-time value but acts off shell;
- a more general first-order normal/frame completion;
- a matter-dependent constrained normal extension;
- or abandonment of exact universal Janus radiation source matching as a fundamental off-shell law.

Status: logical alternatives `PROVED_HERE`; viability `OPEN`.

The first option is the least destructive to the current architecture and is the next natural target.

---

## 18. Revised P0 frontier

The previous `OPEN` question

> does a no-new-DOF `chi` reconstruction exist locally?

is now answered:

\[
\boxed{\texttt{PASS on a regular full coupled FP patch}.}
\]

But the strict pure-gravity version is

\[
\boxed{\texttt{REFUTED}.}
\]

The next decisive calculation is therefore:

construct the smallest **off-shell normal/lapse compensator** built from the same full FP/reference structure such that

1. `M=N` and the published common-time physical metric are unchanged on the physical slice;
2. the projective radiation source factor remains `Omega=b/a`;
3. homogeneous KG kinetic and potential blocks are both lapse-affine after Legendre reduction;
4. no direct cross-matter Hamiltonian is introduced;
5. no extra canonical pair appears;
6. the local scalar/HDA algebra remains first class.

Status: `OPEN`.

If no such compensator exists, then the accumulated dust/radiation/KG evidence becomes a strong no-go against a universal matter-minimal one-phase-space completion with the exact published nonlinear source factors.

---

## Claim-status summary

- `PROVED_HERE`: at fixed homogeneous gravitational data, independent dust/radiation split variation forces `partial_p chi=0` for a strict matter-independent pure-gravity projective reconstruction.
- `REFUTED`: such a pure-gravity `chi(a,p)` can also satisfy the common Milne branch and nonzero odd Janus tangent.
- `PROVED_HERE`: the existing normalized full coupled FP clock gives the explicit local reconstruction `chi=T s_0(1/a-1/b)` with `D_n chi=1/a-1/b` on the physical slice.
- `PROVED_HERE`: this reconstruction adds zero canonical pairs.
- `PROVED_HERE`: `chi` is sheet-odd because `T` is deck-even and `1/a-1/b` is deck-odd.
- `PROVED_HERE`: the projective relation is exactly reciprocal under the common-marker sheet exchange.
- `PROVED_HERE`: the homogeneous radiation correction remains an exact mixed canonical one-form shift.
- `PROVED_HERE`: universal lapse affinity for an open class of matter Hamiltonians forces a single normal-velocity spatial readout to be velocity independent.
- `REFUTED`: the minimal projective readout is a universal minimally coupled matter completion.
- `REFUTED`: it accommodates homogeneous canonical KG with independently variable kinetic and potential energies while remaining nontrivial and lapse-affine.
- `OPEN`: an off-shell normal/lapse compensator, fixed by the full FP/reference geometry and carrying no new DOF, that preserves common-time physical lapse while restoring arbitrary-matter projectability and 3+1 HDA closure.
