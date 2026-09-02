# Regular exact dust readout requires a scale and predicts a modified radiation jet

**Date:** 2026-09-02

This pass asks what a regular `F[q,K]` class predicts in FLRW if the physical dust branch is imposed exactly. The result is a sharp trilemma:

\[
\boxed{\text{exact dust Janus} + \text{Milne regularity} + \text{scale-free readout}}
\]

cannot all hold simultaneously. A regular exact dust intertwiner necessarily contains a logarithm of the FLRW curvature scale and therefore introduces a reference length (or an equivalent global synchronization datum). The same forced first jet predicts a definite leading modification of the 2021 radiation branch.

All important statements use the project status vocabulary.

---

## 1. Dust flow as one vector field on two invariant-sign regions

For the physical `E<0`, `k=-1` dust branch, write

\[
v=\dot a,
\qquad
C=a(1-v^2)>0.
\]

Then

\[
\boxed{
X
=v\,\partial_a
+\frac{1-v^2}{2a}\,\partial_v
}
\]

and `C` is conserved:

\[
XC=0.
\]

Status: `PROVED_HERE`.

The desired minus branch satisfies

\[
u=\dot b,
\qquad
u^2=1+\frac{C}{b},
\]

so its signed invariant is

\[
\boxed{b(1-u^2)=-C.}
\]

The same vector-field formula

\[
X=v\partial_x+\frac{1-v^2}{2x}\partial_v
\]

therefore describes both branches on the regions `C>0` and `C<0`; the Janus dust deck reflects the first integral

\[
\boxed{C\mapsto-C.}
\]

Status: `PROVED_HERE`.

---

## 2. Scale-free exact dust readout no-go

Assume a regular scale-free instantaneous spatial readout

\[
\boxed{b=F(a,v)=a f(v)}
\]

with identity on the common Milne orbit,

\[
f(1)=1.
\]

Scale-free means

\[
F(\lambda a,v)=\lambda F(a,v)
\]

for positive constants `lambda`.

Status: theorem hypothesis.

The output velocity is

\[
u=XF=vf+\frac{1-v^2}{2}f'(v).
\]

Exact dust reflection requires

\[
\boxed{
u^2=1+\frac{1-v^2}{f(v)}}.
\]

Let

\[
s=1-v^2
\]

and assume `f` is `C^1` at `v=1`, so

\[
f=1+\alpha s+o(s).
\]

Then

\[
u=1-\frac{s}{2}+o(s),
\]

independently of `alpha`, hence

\[
u^2=1-s+o(s).
\]

But the required right-hand side is

\[
1+\frac{s}{f}=1+s+o(s).
\]

The coefficients of `s` have opposite signs.

Therefore no `C^1` scale-homogeneous `F=a f(v)` can intertwine the exact physical dust branches in a neighbourhood of Milne.

\[
\boxed{\text{scale-free regular exact dust readout} = \texttt{REFUTED}.}
\]

Status: `PROVED_HERE` / `REFUTED` under the stated hypotheses.

---

## 3. First jet of every regular exact dust intertwiner

Drop scale homogeneity but keep regularity. Write the most general `C^2` readout with identity on the Milne orbit as

\[
\boxed{F(a,v)=a+f_1(a)s+O(s^2)},
\qquad
s=1-v^2.
\]

The exact dust intertwining equation

\[
XF=\sqrt{1+\frac{a(1-v^2)}{F}}
\]

expanded to first order gives

\[
\boxed{f_1'-\frac{f_1}{a}=1.}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{f_1(a)=a\ln\frac{a}{L_*}}
\]

for some positive reference length `L_*`; an additive constant multiplying `a` is exactly equivalent to rescaling `L_*`.

Status: `PROVED_HERE`.

Thus every regular exact dust readout with `F(a,1)=a` has the universal first jet

\[
\boxed{
F(a,v)
=a+a(1-v^2)\ln\frac{a}{L_*}
+O\!\left((1-v^2)^2\right).
}
\]

Status: `PROVED_HERE`.

The appearance of `L_*` is not an artefact of the time-of-flight parametrization; it follows directly from the local intertwining PDE.

---

## 4. Relation to the synchronization function

In flow-box coordinates `(tau,C)`, the most general dust map commuting with the flow and reflecting the invariant has the form

\[
\boxed{(\tau,C)\mapsto(\tau+\Delta(C),-C).}
\]

Status: `PROVED_HERE` locally away from critical points of the flow.

It is an involution iff

\[
\boxed{\Delta(-C)=-\Delta(C).}
\]

Status: `PROVED_HERE`.

The fixed-offset exact dust deck previously analyzed is non-`C^1` at `C=0`. Regularity requires the odd synchronization law to contain

\[
\boxed{\Delta(C)=C\ln\frac{|C|}{L_*}+O(C)}
\]

(up to convention-dependent linear terms).

Status: `PROVED_HERE` at leading order.

This is exactly the nonanalytic synchronization needed to generate the regular local jet of Section 3. The physical readout can be regular even though the auxiliary flow-box synchronization function is nonanalytic in the signed conserved charge.

Status: `PROVED_HERE`.

---

## 5. Geometric meaning of the scale

On the `k=-1` FLRW leaves,

\[
{}^{(3)}R=-\frac{6}{a^2}.
\]

Hence

\[
\ln\frac{a}{L_*}
=-\frac12\ln\!\left(\frac{-L_*^2{}^{(3)}R}{6}\right).
\]

Status: `PROVED_HERE`.

Thus the forced dust jet can be represented as a preferred-foliation scalar functional of the intrinsic curvature, but only after introducing the reference length `L_*`.

A purely scale-free local construction cannot provide this length.

Status: `PROVED_HERE`.

Possible sources of `L_*` include a fixed coupling/primeval scale or an additional global datum. No such identification is currently derived from the Janus primary equations.

Status: `CONJECTURE`.

---

## 6. Radiation prediction forced by the dust-calibrated regular jet

Now feed the same universal readout into the internally consistent 2021 positive radiation flow

\[
X_R
=v\partial_a+\frac{1-v^2}{a}\partial_v.
\]

Let

\[
L(a):=\ln\frac{a}{L_*},
\]

so the dust-calibrated readout is

\[
F=a+aL(a)s+O(s^2).
\]

Status: `PROVED_HERE` from Section 3.

The output minus velocity generated by the same readout is

\[
\boxed{
\dot b
=1+s\left(\frac12-L(a)\right)+O(s^2).
}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\dot b^2
=1+s\left(1-2L(a)\right)+O(s^2).
}
\]

For the 2021 radiation positive branch

\[
s=1-v^2=\frac{\kappa}{a^2},
\]

so

\[
\boxed{
\dot b^2
=1+\frac{\kappa}{a^2}
\left[1-2\ln\frac{a}{L_*}\right]
+O(\kappa^2/a^4).
}
\]

Status: `PROVED_HERE`.

The output acceleration is

\[
\boxed{
\ddot b
=\frac{2s}{a}\left(L(a)-1\right)+O(s^2)
}
\]

or equivalently

\[
\boxed{
\ddot b
=\frac{2\kappa}{a^3}
\left[\ln\frac{a}{L_*}-1\right]
+O(\kappa^2/a^5).
}
\]

Status: `PROVED_HERE`.

This is the leading radiation law predicted by **one regular readout calibrated to exact dust**. It is not the published Janus radiation law

\[
\ddot b_{Janus}=-\frac{\kappa}{b^3}.
\]

Status: difference from the published radiation branch `PROVED_HERE`.

The two accelerations coincide at leading order only on the single slice

\[
\ln\frac{a}{L_*}=\frac12,
\]

not on an open interval.

Status: `PROVED_HERE`.

---

## 7. Qualitative prediction of the modified radiation sector

At leading order the output remains on the `dot b^2>1` side of Milne only while

\[
\boxed{\ln(a/L_*)<\frac12.}
\]

The output acceleration is negative only while

\[
\boxed{\ln(a/L_*)<1.}
\]

Status: `PROVED_HERE` at leading order.

Thus the regular exact-dust completion predicts logarithmic running of the minus radiative response and a scale-dependent sign transition unless the entire relevant radiation era lies below the corresponding threshold.

Status: `PROVED_HERE` at the perturbative FLRW level.

Whether a physically motivated `L_*` can place the transition outside the observed/required epoch is `CONJECTURE`.

---

## 8. Stronger architectural conclusion

The preferred-foliation completion now faces a more precise choice:

### Route A: exact dust

Keep the published dust branch exactly. Then a regular readout requires a reference scale `L_*` (or equivalent global synchronization law), and it predicts a modified pressure/radiation sector such as Section 6.

### Route B: scale-free/analytic fundamental readout

Forbid such an additional classical length and demand scale-free regularity. Then the exact published dust deck itself must be relaxed; only the weak-field/source-sign benchmark need survive.

Status: logical fork `PROVED_HERE`.

Therefore the minimal assumption that may have to be changed is now sharper than simply “modify radiation”:

\[
\boxed{
\text{either add one physical/global length scale, or stop demanding exact FLRW dust conjugacy.}
}
\]

Status: `PROVED_HERE` under the regularity/locality assumptions above.

The next 3+1 test should determine whether a reference scale can enter a spatial-Diff-covariant `F[q,K]` without spoiling regularity at the standard flat-slice Minkowski vacuum, or whether field-level regularity forces Route B.