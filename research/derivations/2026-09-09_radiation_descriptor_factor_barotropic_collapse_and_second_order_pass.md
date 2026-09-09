# Radiation descriptor factor, barotropic source collapse, and second-order Janus PASS

**Date:** 2026-09-09

## Purpose

The pressureless-dust benchmark passed through `O(E^2)` because the homogeneous comoving dust Hamiltonian is independent of the scale factor.  Radiation is the first genuinely nontrivial volume-sensitive homogeneous test.

The 2021 Janus source gives, in the radiation era,

\[
V=\frac ba,\qquad W=\frac ab,
\]

and a conserved signed radiative charge built from fourth powers of the two scale factors.  This note asks what these factors mean in the strict one-parent Hamiltonian language.

The result is unexpectedly sharp.

For a homogeneous barotropic own-sheet fluid `p=w rho`, let `Q_+` and `Q_-` denote positive own-sheet conserved charge magnitudes, with the minus block inserted with the already selected parent normal orientation.  If the homogeneous minus normal descriptor is

\[
N_- = \lambda N,
\]

then the strict parent matter scalar is

\[
C_m^{hom}[N]
=N\left[Q_+a^{-3w}-\lambda Q_-b^{-3w}\right].
\]

Requiring this to depend only on the signed global Janus charge

\[
E=Q_+-Q_-
\]

for arbitrary independent `Q_+,Q_-` fixes uniquely

\[
\boxed{\lambda=(b/a)^{3w}.}
\]

Thus

\[
\boxed{\lambda_{dust}=1,\qquad \lambda_{rad}=b/a.}
\]

The radiation factor is **exactly the published Janus compatibility factor `V=b/a`**.

Even more strikingly, on conformal FLRW spatial metrics

\[
q_+=a^2\gamma,\qquad q_-=b^2\gamma,
\]

the same radiation choice makes the HDA structure-function mismatch

\[
\mathcal D^{ij}=\lambda^2q_-^{ij}-q_+^{ij}
\]

vanish identically.  Hence the Janus radiative transport factor and the zero-defect conformal HDA normal factor coincide.

With this factor the two own-sheet radiation Hamiltonians collapse exactly to

\[
C_{m,rad}^{hom}[N]=N\frac{E}{a},
\]

and the ordinary one-parent FLRW ADM constraint reproduces the published radiation first integral.  Its second jet gives exactly the independently derived Janus radiation common forcing

\[
\boxed{
(\partial_T+1)S_2
=3r^2-2r\pi-\frac12\pi^2.
}
\]

This is a homogeneous radiation `O(E^2)` PASS **for the conformal structure-function-matched descriptor subclass**.  What remains open is a selector question: whether the already fixed closure-independent full reference-leaf section selects this `lambda=b/a` on the cosmological zero mode without importing the Janus target by hand.  Closure alone cannot select `lambda`, because the full FP lapse/shift reaction closes the descriptor algebra for arbitrary nonzero matter-dressed `lambda`.

---

## 1. Primary-source radiation target

The 2021 Janus cosmology uses two FLRW metrics with a common chronological coordinate and derives the four homogeneous equations from the two coupled field equations.

Status: `SOURCE_JANUS`.

For the radiation dominated era it assumes the generalized radiative conservation law

\[
\boxed{
E
=Q_+^{signed}+Q_-^{signed}
=\rho_+c_+^2a^4+\rho_-c_-^2b^4
=\mathrm{const}.
}
\]

Status: `SOURCE_JANUS`.

Using positive own-sheet magnitudes write

\[
\boxed{
Q_+:=\rho_+c_+^2a^4>0,
\qquad
Q_-:=-\rho_-c_-^2b^4>0,
}
\]

so that

\[
\boxed{E=Q_+-Q_-.}
\]

Status: `PROVED_HERE` as the signed/positive-magnitude dictionary.

The compatibility equations give

\[
\boxed{
V=\frac ba,
\qquad
W=\frac ab.
}
\]

Status: `SOURCE_JANUS`.

The plus radiation Friedmann equation is

\[
\boxed{
-\frac{\chi E}{a^4}
=\frac{3k}{a^2}+3\frac{\dot a^2}{a^2},
}
\]

while the minus equation has the opposite source sign.

Status: `SOURCE_JANUS`.

On the regular expanding branch continuity selects `k=-1` and the plus first integral can be written

\[
\boxed{
\dot a^2
=1-\frac{\chi E}{3a^2}
}
\]

in units of the common chronological speed, with the corresponding sign convention for `chi E`.

Status: `PROVED_HERE` algebraic rewrite of the source equation.

---

## 2. Canonical homogeneous barotropic fluid block

For a homogeneous isentropic barotropic perfect fluid

\[
p=w\rho
\]

with constant `w`, conservation gives

\[
\boxed{
\rho\,a^{3(1+w)}=Q=\mathrm{const}.
}
\]

Status: `KNOWN_THEOREM`.

The homogeneous scalar Hamiltonian is energy density times spatial volume:

\[
H_w[N]=N\rho a^3.
\]

Therefore

\[
\boxed{
H_w[N]=NQ\,a^{-3w}.
}
\]

Status: `PROVED_HERE` from the standard conservation law.

Special cases:

\[
\boxed{w=0:\ H_d=NQ,}
\]

\[
\boxed{w=\frac13:\ H_r=N\frac Qa.}
\]

Status: `PROVED_HERE`.

This is independent of which canonical perfect-fluid representative is used, provided the homogeneous reduced block has the standard barotropic conservation law.

Status: `KNOWN_THEOREM` at the reduced-fluid level; detailed off-homogeneous canonical realization remains model-dependent.

---

## 3. Strict two-own-sheet homogeneous pullback

Use the strict one-parent matter structure

\[
C_m^{hom}[N]
=H_+[N;a]
+\widehat H_-[\Phi(N);b].
\]

Status: specialization of the current completion candidate.

Let the instantaneous homogeneous minus normal descriptor on the normalized slice be

\[
\boxed{N_-=\lambda N.}
\]

Status: definition; the full off-slice FP descriptor contains the already-proved lapse/shift reaction terms.

With positive own-sheet charge magnitudes and the selected minus normal orientation,

\[
\boxed{
C_m^{hom}[N]
=N\left[
Q_+a^{-3w}
-\lambda Q_-b^{-3w}
\right].
}
\]

Status: `PROVED_HERE`.

No direct cross-matter scalar density has been introduced.

---

## 4. Unique normal factor that collapses to the signed global charge

The published homogeneous equations depend on the two radiative populations only through the signed global charge

\[
E=Q_+-Q_-.
\]

Demand the same property of the strict parent scalar for arbitrary independent positive values of `Q_+` and `Q_-`:

\[
\boxed{
Q_+a^{-3w}-\lambda Q_-b^{-3w}
=(Q_+-Q_-)a^{-3w}.
}
\]

Status: target matching condition.

Subtract the `Q_+` term.  Wherever `Q_-\neq0`,

\[
\lambda b^{-3w}=a^{-3w}.
\]

Hence uniquely

\[
\boxed{
\lambda_w
=\left(\frac ba\right)^{3w}.
}
\]

Status: `PROVED_HERE` as a necessary and sufficient algebraic condition for charge-split independence in the strict homogeneous two-own-sheet scalar.

Therefore

\[
\boxed{\lambda_d=1}
\]

and

\[
\boxed{\lambda_r=\frac ba.}
\]

Status: `PROVED_HERE`.

For radiation this is exactly

\[
\boxed{\lambda_r=V_{Janus}.}
\]

Status: `SOURCE_JANUS` for `V=b/a`; equality with the canonical descriptor factor `PROVED_HERE` as the matching dictionary.

This gives a precise canonical meaning to the old heuristic statement that the FLRW `V` factor behaves as a relative normal/clock transport factor.

Status: `PROVED_HERE` at the homogeneous scalar-generator level; not claimed as a full spacetime-tensor identity.

---

## 5. Exact barotropic source collapse

With

\[
\lambda_w=(b/a)^{3w},
\]

the minus block becomes

\[
\lambda_wQ_-b^{-3w}
=Q_-a^{-3w}.
\]

Thus exactly

\[
\boxed{
C_m^{hom}[N]
=N E a^{-3w}.
}
\]

Status: `PROVED_HERE`.

For dust,

\[
C_{m,d}^{hom}=NE,
\]

recovering the preceding dust PASS.

For radiation,

\[
\boxed{
C_{m,r}^{hom}
=N\frac Ea.
}
\]

Status: `PROVED_HERE`.

The dependence on the unobservable charge split `(Q_+,Q_-)` disappears exactly.

Status: `PROVED_HERE`.

---

## 6. Independent HDA geometry: the same radiation factor kills the conformal structure defect

The exact full-FP descriptor calculation established the normal-normal structure-function mismatch

\[
\boxed{
\mathcal D^{ij}
=\lambda^2q_-^{ij}-q_+^{ij}.
}
\]

Status: previous `PROVED_HERE`.

For FLRW spatial metrics

\[
q_+^{ij}=a^{-2}\gamma^{ij},
\qquad
q_-^{ij}=b^{-2}\gamma^{ij}.
\]

Status: `KNOWN_THEOREM` / direct inverse metric.

The unique positive factor that makes the bare conformal structure functions equal is

\[
\lambda^2b^{-2}=a^{-2},
\]

hence

\[
\boxed{
\lambda_{HDA}=\frac ba.
}
\]

Status: `PROVED_HERE`.

Therefore for radiation

\[
\boxed{
\lambda_r
=V_{Janus}
=\lambda_{HDA}
=\frac ba.
}
\]

Status: `PROVED_HERE` equality of three independently defined homogeneous factors, with `V` itself `SOURCE_JANUS`.

For this choice

\[
\boxed{\mathcal D^{ij}=0}
\]

identically on the conformal FLRW sector.

Status: `PROVED_HERE`.

Hence the FP shift-reaction term that is required for generic `lambda,q_\pm` vanishes in this radiation FLRW channel.

Status: `PROVED_HERE`.

This does **not** show that full reference-leaf geometry uniquely selects `lambda=b/a`: the previous exact descriptor theorem closes for arbitrary nonzero matter-dressed `lambda` after including its FP connection reaction.  It shows that the published radiation factor coincides with the unique zero-structure-defect conformal representative.

Status: `PROVED_HERE` / scope correction.

---

## 7. Exact parent plus constraint equals the published radiation first integral

Use the normalized one-parent FLRW gravitational scalar from the dust pass,

\[
\boxed{
\mathfrak C_G
=A-\frac{P^2}{A},
\qquad
A=\frac ax,
\qquad
P=\frac{p_a}{p_0}.
}
\]

Status: previous `PROVED_HERE`.

The radiation matter block is exactly proportional to

\[
\frac Ea.
\]

Status: Section 5 `PROVED_HERE`.

Thus the one-parent scalar has the ordinary GR radiation form with the **signed global Janus charge** as its single source parameter.

Status: `PROVED_HERE` in the homogeneous descriptor subclass.

After restoring the source normalization `chi=-8 pi G/c^4`, its constraint equation is algebraically equivalent to the published plus equation

\[
\boxed{
\dot a^2
=1-\frac{\chi E}{3a^2}
}
\]

on `k=-1`, up to the already-declared sign convention for the signed `E`.

Status: `PROVED_HERE` / comparison to `SOURCE_JANUS`.

No second gravitational Hamiltonian has been used.

---

## 8. Published radiation second-order target around Milne

Let

\[
x=x_*e^T
\]

be the common Milne solution at zero signed radiation charge and write

\[
\boxed{
\log\frac ax
=\epsilon r(T)+\epsilon^2S(T)+O(\epsilon^3).
}
\]

Status: definition.

The source first integral has the generic form

\[
\dot a^2
=1-\epsilon\Gamma e^{-2T}e^{-2u},
\qquad
u:=\log(a/x),
\]

where `Gamma` collects the fixed normalization.

Status: `PROVED_HERE` rewrite of the source radiation first integral.

Since

\[
\dot a=e^u(1+u'),
\]

expansion to first order gives

\[
\boxed{
r'+r
=-\frac\Gamma2e^{-2T}.}
\]

Status: `PROVED_HERE`.

At second order the same expansion gives

\[
\boxed{
S'+S
=-3r^2-4rr'-\frac12(r')^2.
}
\]

Status: `PROVED_HERE`.

This equation is independent of the overall source coefficient after the first-order relation is used.

Status: `PROVED_HERE`.

Define, exactly as in the dust pass, the dimensionless first momentum perturbation

\[
\boxed{\pi=2r+r'.}
\]

Status: previous/current `PROVED_HERE`.

Then

\[
\boxed{
(\partial_T+1)S
=3r^2-2r\pi-\frac12\pi^2.
}
\]

Status: `PROVED_HERE`.

Call this fixed radiation quadratic form

\[
\boxed{
Q_R(r,\pi)
:=3r^2-2r\pi-\frac12\pi^2.
}
\]

Status: definition / target `PROVED_HERE` from the source first integral.

---

## 9. Parent second jet with radiation

The ordinary one-parent Milne gravitational second coefficient is

\[
\boxed{
\mathfrak C_G^{(2)}
=-2(S'+S)+4r^2-2r\pi-\pi^2.
}
\]

Status: previous `PROVED_HERE`.

For radiation the exact collapsed matter scalar is

\[
C_m\propto E a^{-1}.
\]

Write its normalized perturbative form as

\[
\mathfrak C_m
=\epsilon m_1(T)e^{-u}.
\]

Status: `PROVED_HERE` after absorbing the fixed background coefficient into `m_1`.

Thus

\[
\boxed{m_2=-m_1r.}
\]

Status: `PROVED_HERE`.

The first-order constraint gives

\[
2(r-\pi)+m_1=0,
\]

hence

\[
\boxed{m_1=2(\pi-r).}
\]

and therefore

\[
\boxed{
m_2=2r(r-\pi).
}
\]

Status: `PROVED_HERE`.

The total second-order constraint yields

\[
S'+S
=2r^2-r\pi-\frac12\pi^2
+\frac12m_2.
\]

Substituting the radiation coefficient gives

\[
\boxed{
S'+S
=3r^2-2r\pi-\frac12\pi^2
=Q_R(r,\pi).
}
\]

Status: `PROVED_HERE`.

This is exactly the independently derived source target in Section 8.

Therefore

\[
\boxed{
\texttt{PROVED_HERE: the one-parent FLRW ADM scalar plus the strict two-own-sheet radiation block reproduces the Janus radiation common second-order forcing, provided the homogeneous descriptor uses }\lambda=b/a.
}
\]

This is a homogeneous radiation `O(E^2)` PASS for the conformal structure-function-matched descriptor subclass.

---

## 10. General constant-`w` second-order formula

The same argument works for any constant barotropic `w` if the homogeneous transport factor obeys

\[
\lambda_w=(b/a)^{3w}.
\]

Then

\[
C_m\propto E a^{-3w}.
\]

Expansion gives

\[
\boxed{
m_2=-3wm_1r
=6w\,r(r-\pi).
}
\]

Status: `PROVED_HERE`.

Hence

\[
\boxed{
(\partial_T+1)S_w
=(2+3w)r^2-(1+3w)r\pi-\frac12\pi^2.
}
\]

Status: `PROVED_HERE` in the barotropic homogeneous parent candidate.

Equivalently,

\[
\boxed{
(\partial_T+1)S_w
=-(2+3w)r^2-3(1+w)rr'-\frac12(r')^2.
}
\]

Status: `PROVED_HERE`.

For

\[
w=0
\]

this reduces to the already-proved dust target, while for

\[
w=\frac13
\]

it gives the radiation target above.

Status: `PROVED_HERE`.

The formula is a Born--Janus completion result, not a claim that Petit and collaborators published the arbitrary-`w` interpolation.

---

## 11. What has and has not been selected

The radiation test gives a remarkably tight coincidence:

\[
\boxed{
V_{Janus}
=\lambda_{charge\ collapse}
=\lambda_{HDA\ conformal}
=\frac ba.
}
\]

Status: `PROVED_HERE` comparison, with the first factor `SOURCE_JANUS`.

However the full FP descriptor theorem already proves slice HDA closure for **arbitrary** nonzero matter-dressed `lambda`, because its state dependence is canceled by the FP lapse reaction and its structure defect by the FP shift reaction.

Status: previous `PROVED_HERE`.

Therefore closure does not by itself force the zero-defect representative.

Status: `PROVED_HERE`.

Accordingly:

\[
\boxed{
\texttt{CONJECTURE: the closure-independent cosmological reference-leaf section selects the minimal conformal representative }\lambda=b/a.
}
\]

This is now the decisive selector question.

If the fixed reference-leaf construction yields a different `lambda`, radiation provides an immediate quantitative mismatch in the homogeneous matter scalar even though the descriptor algebra still closes.

Status: `PROVED_HERE` as falsification logic.

---

## 12. A first-order descriptor target that is enough to falsify at second order

Use symmetric sheet parity

\[
\log(a/x)=\epsilon r+O(\epsilon^2),
\qquad
\log(b/x)=-\epsilon r+O(\epsilon^2).
\]

Then

\[
\frac ba=e^{-2\epsilon r+O(\epsilon^3)}.
\]

Therefore the radiation descriptor must satisfy

\[
\boxed{
\lambda
=1-2\epsilon r+2\epsilon^2r^2+O(\epsilon^3)
}
\]

within the selected conformal representative.

Status: `PROVED_HERE`.

In the coefficient convention

\[
\lambda=1+\epsilon\ell_1+\epsilon^2\ell_2+\cdots,
\]

this gives

\[
\boxed{\ell_1=-2r,\qquad \ell_2=2r^2.}
\]

Status: `PROVED_HERE` under symmetric second-order sheet parity.

At `O(E^2)`, already the first coefficient `ell_1=-2r` is necessary to remove dependence on the separate radiation charge magnitudes.

Status: `PROVED_HERE`.

Thus the next independent calculation does **not** require solving the full radiation second metric jet first.  It is enough to compute the homogeneous first normal-descriptor coefficient from the fixed reference-leaf section and test

\[
\boxed{\ell_1^{ref}\stackrel{?}{=}-2r.}
\]

Status: `OPEN` on the reference-leaf side; right-hand target `PROVED_HERE`.

This is now a cleaner falsifier than the raw second-order common metric coefficient.

---

## 13. Revised homogeneous status

### Dust

`PROVED_HERE` through `O(E^2)` in the common-time homogeneous pressureless-dust specialization, with `lambda=1`.

### Radiation

`PROVED_HERE` through `O(E^2)` in the homogeneous **conformal structure-function-matched descriptor subclass** `lambda=b/a`.

### Full strict reference-leaf selector

`OPEN`: whether the closure-independent cosmological zero-mode section selects `lambda=b/a` rather than another HDA-equivalent FP-repaired descriptor.

### Strong conclusion that is already independent of that selector

`PROVED_HERE`: the 2021 Janus radiation factor `V=b/a` has an exact canonical interpretation as the unique normal coefficient that (i) collapses two independent own-sheet radiation charges to the signed global source and (ii) makes the conformal FLRW normal-normal HDA structure functions coincide.

---

## Claim-status summary

- `SOURCE_JANUS`: in the 2021 radiation era, `V=b/a`, `W=a/b`, `E=rho_+ c_+^2 a^4+rho_- c_-^2 b^4=const`, and the Friedmann source is `E/a^4` on the plus sheet.
- `KNOWN_THEOREM`: a homogeneous constant-`w` perfect fluid has `rho a^{3(1+w)}=Q` and scalar Hamiltonian `H=NQ a^{-3w}`.
- `PROVED_HERE`: the strict two-own-sheet homogeneous scalar is `N[Q_+a^{-3w}-lambda Q_-b^{-3w}]`.
- `PROVED_HERE`: dependence only on the signed global charge `E=Q_+-Q_-` uniquely requires `lambda=(b/a)^{3w}`.
- `PROVED_HERE`: dust gives `lambda=1`; radiation gives `lambda=b/a`, exactly the published Janus `V` factor.
- `PROVED_HERE`: on conformal FLRW spatial metrics, `lambda=b/a` is also the unique positive factor for which `D^{ij}=lambda^2q_-^{ij}-q_+^{ij}=0`.
- `PROVED_HERE`: with this radiation factor the matter scalar collapses exactly to `NE/a` and the one-parent ADM constraint reproduces the published radiation first integral.
- `PROVED_HERE`: the source radiation second-order target is `(partial_T+1)S=3r^2-2r pi-(1/2)pi^2`.
- `PROVED_HERE`: the parent second jet with the collapsed radiation scalar gives exactly the same quadratic form.
- `PROVED_HERE`: more generally the barotropic homogeneous candidate gives `(partial_T+1)S_w=(2+3w)r^2-(1+3w)r pi-(1/2)pi^2`.
- `PROVED_HERE`: radiation requires `ell_1=-2r` and, under symmetric second-order parity, `ell_2=2r^2` in the conformal representative.
- `CONJECTURE`: the fixed closure-independent reference-leaf cosmological zero-mode section selects this conformal representative.
- `OPEN`: calculate `ell_1^{ref}` independently; then inhomogeneous fluid HDA, higher orders, global/strong-field and quantum tests.
