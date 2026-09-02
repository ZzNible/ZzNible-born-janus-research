# Reciprocal lapse Born involution and pressure-sector consequence

**Date:** 2026-09-02

This pass tests the simplest lapse reflection compatible with the static Newtonian Janus sign while remaining regular at `K=0`. Combined with the CMC-Yamabe spatial reflection, it yields a clean foliation-adapted spacetime involution of Born/exponential type.

The construction succeeds kinematically and at weak field, avoids the maximal-slice obstruction caused by imposing exact `K_- = -K`, and automatically gives the desired linear TT momentum parity. It does **not** reproduce the published radiation Janus branch; instead it predicts a modified pressure-sector evolution. Therefore it is a candidate corrected completion, not a derivation of the published full cosmology.

All important statements use the project status vocabulary.

---

## 1. Spatial midpoint recap

Let `u[q,K]>0` solve

\[
-8\Delta_q u+R[q]u+\frac23K^2u^5=0
\]

with the chosen boundary/normalization conditions, and define

\[
\bar q=u^4q,
\qquad
q_-=u^8q_+.
\]

Where the elliptic problem is unique,

\[
\boxed{\mathscr R_K^2=I}
\]

and the inverse midpoint factor for `q_-` is `u^{-1}`.

Status: prior/current `PROVED_HERE` under elliptic uniqueness.

---

## 2. Static Newtonian lapse fixes the reciprocal exponent

In the static weak-field maximal branch used previously,

\[
q_+\simeq(1-2n)\delta,
\qquad
q_-\simeq(1+2n)\delta,
\qquad
N_+\simeq1+n,
\]

with the established scalar relation `psi=-n`.

From `q_-=u^8q_+`,

\[
u^8\simeq\frac{1+2n}{1-2n}=1+4n,
\]

so

\[
\boxed{u^4\simeq1+2n.}
\]

Status: `PROVED_HERE`.

Consider the simple power-law lapse readout

\[
|N_-|=u^{-m}N_+.
\]

Then

\[
|N_-|\simeq1+\left(1-\frac m2\right)n.
\]

Demanding the Janus weak-field lapse sign

\[
|N_-|\simeq1-n
\]

forces

\[
\boxed{m=4.}
\]

Status: `PROVED_HERE`.

Thus within the natural monomial family the static benchmark uniquely selects

\[
\boxed{|N_-|=u^{-4}N_+.}
\]

---

## 3. Signed antichronous lapse rule

Adopt the JSG-oriented signed lapse

\[
\boxed{N_-=-u^{-4}N_+.}
\]

The minus sign is an orientation choice for the unit normal; the metric depends on `N_-^2`, while the sign matters for extrinsic-curvature/momentum grading.

Status: `CONJECTURE` as the completion rule; its consequences below are `PROVED_HERE`.

Keep one common spatial shift `beta^i`.

The full ADM readout is therefore

\[
\boxed{
q^-_{ij}=u^8q^+_{ij},
\qquad
N_-=-u^{-4}N_+,
\qquad
\beta_-^i=\beta_+^i.
}
\]

---

## 4. Exact spacetime involution

Apply the same rule a second time. The spatial midpoint factor for the minus metric is `u^{-1}`. Hence

\[
q_{++}=(u^{-1})^8q_-=q_+.
\]

For the signed lapse,

\[
N_{++}
=-\,(u^{-1})^{-4}N_-
=-u^4(-u^{-4}N_+)
=N_+.
\]

The common shift is unchanged.

Therefore

\[
\boxed{\mathscr J^2=I}
\]

for the full foliation-adapted ADM readout wherever the spatial midpoint is unique.

Status: `PROVED_HERE`.

No extra local field or multiplier is introduced.

Status: `PROVED_HERE`.

---

## 5. Born/exponential midpoint form

Define a midpoint lapse magnitude

\[
\boxed{\bar N=u^{-2}N_+.}
\]

Then

\[
N_+=u^2\bar N,
\qquad
|N_-|=u^{-2}\bar N,
\]

while

\[
q_+=u^{-4}\bar q,
\qquad
q_-=u^{4}\bar q.
\]

Status: `PROVED_HERE`.

Thus relative to the midpoint spacetime splitting,

\[
\boxed{
\begin{aligned}
 g_+ &: \quad \text{temporal metric factor }u^{4},\quad
                \text{spatial metric factor }u^{-4},\\
 g_- &: \quad \text{temporal metric factor }u^{-4},\quad
                \text{spatial metric factor }u^{4}.
\end{aligned}
}
\]

This is exactly an exponential conjugation in the two eigenspaces selected by the physical foliation: temporal and spatial logarithmic deviations reverse sign around one midpoint.

Status: `PROVED_HERE`.

It is therefore a concrete realization of the project's schematic Born language

\[
\boxed{g_\pm=\bar g\,\exp(\pm X)}
\]

with a foliation-selected scalar endomorphism `X` whose temporal and spatial eigenvalues have opposite signs.

Status: `PROVED_HERE` as an algebraic rewriting; identification with a published Born/Janus structure is `CONJECTURE`.

---

## 6. Determinant ratio

Since in three dimensions

\[
\sqrt{q_-}=u^{12}\sqrt{q_+}
\]

and

\[
\frac{|N_-|}{N_+}=u^{-4},
\]

the spacetime volume ratio is

\[
\boxed{
J:=\sqrt{\frac{|g_-|}{|g_+|}}=u^8.
}
\]

Status: `PROVED_HERE`.

This gives a particularly simple determinant/Jacobian factor tied directly to the spatial midpoint field.

---

## 7. Weak-field scalar grading

At linear scalar order,

\[
u=1+\alpha,
\]

and the spatial reflection gives

\[
q_-^{(1)}=-q_+^{(1)}
\]

on the physical scalar quotient while TT and spatial gauge are even.

For the lapse,

\[
N_-=-u^{-4}N_+.
\]

In the static weak-field branch with `u^4=1+2n+O(n^2)` and `N_+=1+n+O(n^2)`, the magnitude is

\[
\boxed{|N_-|=1-n+O(n^2).}
\]

Status: `PROVED_HERE`.

Therefore the reciprocal lapse rule reproduces the established Newtonian Janus sign without requiring exact `K` parity or a second lapse equation.

Status: `PROVED_HERE`.

---

## 8. TT momentum parity without exact `K_-=-K`

For the general conformal spatial readout, the exact tracefree extrinsic-curvature relation is

\[
A^-_{ij}=u^8\frac{N_+}{N_-}A^+_{ij}.
\]

With

\[
N_-=-u^{-4}N_+,
\]

this becomes

\[
\boxed{A^-_{ij}=-u^{12}A^+_{ij}.}
\]

The tracefree canonical momentum consequently obeys

\[
\boxed{
\pi^{ij}_{-,TT}=-u^8\pi^{ij}_{+,TT}
}
\]

up to the fixed ADM normalization.

Status: `PROVED_HERE`.

At the weak-field midpoint `u->1`,

\[
\boxed{q^{TT}_-=q^{TT}_+,\qquad \pi^{TT}_-=-\pi^{TT}_+.}
\]

Status: `PROVED_HERE`.

Thus the desired linear anti-symplectic TT grading is obtained **without** imposing the nonlinear condition `K_-=-K`.

This removes the maximal-slice obstruction associated specifically with exact `K` parity.

Status: `PROVED_HERE`.

---

## 9. Induced nonlinear trace relation

The trace identity

\[
(q_-)^{ij}\mathcal D_tq^-_{ij}
=-2N_+K+24\mathcal D_t\ln u
\]

combined with `N_-=-u^{-4}N_+` gives

\[
\boxed{
K_-
=u^4\left(
-K+\frac{12}{N_+}\mathcal D_t\ln u
\right).
}
\]

Status: `PROVED_HERE`.

Therefore `K_-=-K` holds only at leading order when `u->1` and `D_tu` is higher order/vanishing. Exact local `K` parity is not part of this candidate.

Status: `PROVED_HERE`.

This is compatible with the project discipline because JSG fixes global charge grading and the linear PT/time-orientation pattern, not an exact published nonlinear law for the local mean curvature.

Status: `PROVED_HERE` as a scope statement; full JSG completion remains `CONJECTURE`.

---

## 10. Resolution of the `K=0` lapse problems

At a static maximal slice, `u` may be nontrivial while `K=0`. The reciprocal lapse remains perfectly defined:

\[
N_-=-u^{-4}N_+.
\]

Hence the previous underdetermination of the static minus lapse from `K_-=0` disappears.

Status: `PROVED_HERE`.

For radiative maximal data, `D_tu` may be nonzero. The induced `K_-` is then simply

\[
K_-=rac{12u^4}{N_+}\mathcal D_t\ln u
\]

rather than being artificially constrained to zero. Therefore no lapse divergence is required.

Status: `PROVED_HERE`.

Thus the earlier maximal-slice obstruction is a no-go against **exact nonlinear `K_- = \pm K`**, not against the reciprocal-lapse spacetime involution.

Status: previous obstruction retained with corrected scope.

---

## 11. FLRW reduction

For the hyperbolic FLRW plus branch

\[
\dot a^2=1-s,
\qquad
s=\lambda a^{-n},
\qquad
n=1+3w,
\]

the Yamabe midpoint gives

\[
\boxed{u^4=\frac1{1-s},\qquad b=\frac{a}{1-s}.}
\]

The reciprocal lapse is

\[
\boxed{N_-=-(1-s)N_+.}
\]

With `N_+=1`, the minus proper-time magnitude satisfies

\[
\frac{d\tau_-}{dt}=1-s.
\]

Status: `PROVED_HERE`.

The minus physical expansion speed is

\[
\boxed{
\frac{db}{d\tau_-}
=\frac{1-(n+1)s}{(1-s)^{5/2}}.
}
\]

Status: `PROVED_HERE`.

The proper-time acceleration is

\[
\boxed{
\frac{d^2b}{d\tau_-^2}
=
\frac{n s}{2a(1-s)^4}
\left[(2n-3)+3(n+1)s\right].
}
\]

Status: `PROVED_HERE`.

---

## 12. Dust and radiation consequences

### Dust (`n=1`)

\[
\boxed{
\frac{d^2b}{d\tau_-^2}
=
\frac{s}{2a(1-s)^4}(-1+6s).
}
\]

Hence the minus sector has the desired opposite (negative) acceleration for

\[
\boxed{0<s<\frac16.}
\]

Status: `PROVED_HERE`.

Thus the reciprocal Born lapse reproduces the Janus **sign** in the late-time/weak-curvature dust regime, though not the exact published dust equation at finite `s`.

Status: `PROVED_HERE` for sign; exact published dust reproduction `REFUTED`.

### Radiation (`n=2`)

\[
\boxed{
\frac{d^2b}{d\tau_-^2}
=
\frac{s}{a(1-s)^4}(1+9s)>0
}
\]

for every `0<s<1`.

Status: `PROVED_HERE`.

Therefore this universal reciprocal-lapse completion does **not** reproduce the published Janus radiative deceleration of the minus sector.

\[
\boxed{\text{published 2021 radiation benchmark} = \texttt{REFUTED}}
\]

for this candidate.

The pressure/radiation sector must be modified if the candidate is retained.

Status: `PROVED_HERE`.

---

## 13. Universality of the leading radiation mismatch in lapse-midpoint rules

More generally let

\[
|N_-|=f(u)N_+
\]

with `f` smooth near `u=1` and normalized by `f(1)=1`.

The static Newtonian requirement derived in Section 2 fixes

\[
\boxed{f'(1)=-4.}
\]

Status: `PROVED_HERE`.

In the hyperbolic FLRW weak-curvature regime,

\[
u=1+\frac s4+O(s^2),
\]

so every such smooth static-calibrated lapse rule has

\[
\boxed{f(u)=1-s+O(s^2).}
\]

Status: `PROVED_HERE`.

Combined with the fixed Yamabe spatial readout `b=a/(1-s)`, the leading proper-time minus acceleration is therefore

\[
\boxed{
\frac{d^2b}{d\tau_-^2}
=
\frac{n(2n-3)}{2a}s+O(s^2).
}
\]

Status: `PROVED_HERE`.

For dust (`n=1`) this is negative; for radiation (`n=2`) it is positive.

Therefore **any smooth lapse reflection depending only on the same midpoint scalar `u` and calibrated to the static Newtonian sign fails the published radiation sign already at first order around Milne**.

\[
\boxed{
\text{Yamabe spatial midpoint}
+\text{smooth }N_-/N_+=f(u)
+\text{static Newtonian sign}
+\text{published radiation sign}
}
\]

is

\[
\boxed{\texttt{REFUTED}}.
\]

Status: `PROVED_HERE` / `REFUTED` under the stated class.

This is stronger than the special reciprocal-power calculation.

---

## 14. Relation to the earlier composite CMC lapse

If one insists instead on exact nonlinear `K_-=-K`, the required FLRW lapse magnitude is

\[
\boxed{
\frac{|N_-|}{N_+}
=(n+1)-nu^4
}
\]

before its zero, because `u^4=(1-s)^{-1}`.

Status: `PROVED_HERE`.

This depends explicitly on the barotropic index `n=1+3w` when expressed as a function of the instantaneous midpoint scalar `u`.

Hence no single EOS-independent algebraic function `f(u)` can realize exact `K` parity for both dust and radiation on an open interval.

Status: `PROVED_HERE`.

The full differentiated-Yamabe composite lapse can nevertheless infer this dependence dynamically through `D_tu`; this is why it does not require an explicit EOS label on `K != 0` branches. But it is singular/underdetermined at `K=0` as proved previously.

Status: `PROVED_HERE`.

---

## 15. Current candidate and status

The cleanest regular spacetime readout found so far is

\[
\boxed{
\begin{aligned}
&-8\Delta_q u+R[q]u+\frac23K^2u^5=0,\\
&q_- =u^8q_+,\\
&N_-=-u^{-4}N_+,\\
&\beta_-^i=\beta_+^i.
\end{aligned}
}
\]

Status: `CONJECTURE` as the candidate completion.

Its established properties are:

- exact involution: `PROVED_HERE`;
- spatial-Diff natural: `PROVED_HERE`;
- regular near the elliptically regular flat branch: `PROVED_HERE` conditionally;
- scalar odd / TT even at linear order: `PROVED_HERE`;
- TT momentum odd at linear order: `PROVED_HERE`;
- static Newtonian lapse sign: `PROVED_HERE`;
- no explicit TT-momentum readout channel: `PROVED_HERE`;
- no `K=0` lapse singularity: `PROVED_HERE`;
- exact published dust cosmology: `REFUTED`;
- exact published radiation cosmology: `REFUTED`;
- late-time dust acceleration sign: `PROVED_HERE` on `s<1/6`;
- radiation minus acceleration sign: opposite to published Janus, `PROVED_HERE`.

The decisive next task is to derive the parent Hamiltonian/Dirac equations generated when **both matter sectors are minimally coupled to these two composite ADM readouts**. The question is whether the induced `D_Ku`/lapse reactions preserve the two-DOF constraint structure and yield a stable universal pressure sector. That, rather than further FLRW matching, is now the main test.