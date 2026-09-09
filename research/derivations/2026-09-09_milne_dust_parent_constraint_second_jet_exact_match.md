# Milne dust parent constraint: exact second-jet match to the Janus common forcing

**Date:** 2026-09-09

## Purpose

The preceding two notes compressed the source-audited 2021 Janus dust target around the common Milne branch to the synchronization-independent quadratic forcing

\[
\boxed{
(\partial_T+1)S_2
=Q_J(r,\pi)
:=2r^2-r\pi-\frac12\pi^2,
}
\]

with

\[
\pi=2r+r'.
\]

The open P0-B question was whether this very specific quadratic form can arise from the strict one-parent construction rather than being inserted as a second readout coefficient by hand.

This note obtains a strong positive result at the homogeneous minisuperspace level:

> the quadratic form `Q_J` is exactly the second-order constraint curvature of the **ordinary one-parent FLRW ADM scalar constraint around vacuum Milne**, provided the effective pressureless-dust parent term is affine in the signed conserved dust charge through this order.

No extra second-order gravitational degree of freedom and no independently chosen constant `nu` are needed.  The common `E^2` response is forced by the nonlinear gravitational constraint itself.

The remaining nontrivial question is now much narrower: does the full two-own-sheet/reference-leaf dust pullback reduce, in the source-audited common chronological gauge, to an affine signed dust term modulo the first-order constraint ideal?  If yes, the homogeneous nonlinear dust benchmark passes automatically through `O(E^2)`.  If not, its extra quadratic scalar coefficient is measured directly by the mismatch.

---

## 1. Standard one-parent FLRW gravitational constraint

Use the standard isotropic ADM canonical pair `(a,p_a)` with lapse convention in which

\[
\boxed{
C_G(a,p_a)
=-\frac{p_a^2}{12a}-3ka
}
\]

up to the overall conventional gravitational normalization which is irrelevant below.

Status: `KNOWN_THEOREM` / standard FLRW ADM minisuperspace constraint.

For the Janus dust benchmark use

\[
\boxed{k=-1.}
\]

Status: `SOURCE_JANUS` for the audited accelerating matter-era branch.

Then

\[
\boxed{
C_G=-\frac{p_a^2}{12a}+3a.
}
\]

At zero signed dust charge, choose the expanding common Milne branch

\[
\boxed{a=x,\qquad p_0=-6x}
\]

in units where the reference Milne speed is one.  Restoring `c` rescales `p_0` but cancels out of the dimensionless identities below.

Status: `PROVED_HERE` from `C_G=0` and the standard canonical momentum relation.

Define

\[
\boxed{T:=\log(x/x_*),}
\]

and set `x_*=1` in intermediate dimensionless formulas.

Status: definition.

---

## 2. Logarithmic scale and normalized canonical momentum

Write the plus/readout logarithmic perturbation as

\[
\boxed{
u(T,E):=\log\frac{a}{x}
=E r(T)+E^2S(T)+O(E^3).
}
\]

Status: definition.

The dimensionless scale ratio is

\[
\boxed{A:=\frac ax=e^u.}
\]

For standard FLRW ADM,

\[
p_a\propto a\dot a.
\]

Therefore, relative to the Milne background momentum,

\[
\boxed{
P:=\frac{p_a}{p_0}
=e^{2u}(1+u'),
}
\]

where prime denotes `partial_T`.

Status: `PROVED_HERE` from `a=xe^u`, `dT/dt=\dot x/x`, and the standard canonical momentum relation.  The sign of `p_0` cancels in the ratio.

To first order,

\[
\boxed{
P=1+E\pi+O(E^2),
\qquad
\pi=2r+r'.
}
\]

Status: `PROVED_HERE`.

This independently reproduces the dimensionless phase-space variable used in the preceding Janus-target note.

---

## 3. Exact normalized gravitational constraint function

Divide the gravitational scalar by its Milne scale:

\[
\boxed{
\mathfrak C_G
:=\frac{C_G}{3x}
=A-\frac{P^2}{A}.
}
\]

Status: `PROVED_HERE`.

This compact expression is enough to determine the full second jet.

Using

\[
A=e^u,
\qquad
P=e^{2u}(1+u'),
\]

one may equivalently write

\[
\boxed{
\mathfrak C_G
=e^u-e^{3u}(1+u')^2.
}
\]

Status: `PROVED_HERE`.

---

## 4. First-order constraint coefficient

Expand

\[
u=Er+E^2S+O(E^3).
\]

At first order,

\[
\boxed{
\mathfrak C_G^{(1)}
=-2(r+r').
}
\]

Status: `PROVED_HERE` by direct Taylor expansion.

Since

\[
\pi=2r+r',
\]

this is also

\[
\boxed{
\mathfrak C_G^{(1)}
=2(r-\pi).
}
\]

Status: `PROVED_HERE`.

The audited Janus dust first-order equation is

\[
\boxed{
r+r'=-\frac\Gamma2e^{-T}.}
\]

Status: previous `PROVED_HERE` from the `SOURCE_JANUS` first integrals.

Therefore the normalized effective dust contribution required by the one-parent constraint at first order is

\[
\boxed{
\mathfrak C_m^{(1)}
=-\Gamma e^{-T},
}
\]

up to the already-fixed overall sign convention for the signed dust charge.

Status: `PROVED_HERE`; this is the same absolute-normalization match established in the preceding canonical-dust note.

---

## 5. Second gravitational jet

Expanding the exact expression

\[
\mathfrak C_G=e^u-e^{3u}(1+u')^2
\]

through `O(E^2)` gives

\[
\boxed{
\mathfrak C_G^{(2)}
=-2(S'+S)
-4r^2-(r')^2-6rr'.
}
\]

Status: `PROVED_HERE` by direct Taylor expansion.

Using

\[
r'=\pi-2r,
\]

this becomes

\[
\boxed{
\mathfrak C_G^{(2)}
=-2(S'+S)
+4r^2-2r\pi-\pi^2.
}
\]

Status: `PROVED_HERE`.

This is the key one-parent constraint-curvature formula.

---

## 6. Minimal affine signed-dust parent

Consider the homogeneous effective parent constraint

\[
\boxed{
\mathfrak C
=\mathfrak C_G+\mathfrak C_m,
}
\]

with the signed pressureless-dust term affine in its conserved charge through this order:

\[
\boxed{
\mathfrak C_m
=E\,m_1(T)+O(E^3),
}
\]

so that

\[
\boxed{\mathfrak C_m^{(2)}=0.}
\]

Status: construction / minimal homogeneous one-parent dust candidate.  Affinity of an ordinary comoving pressureless-dust Hamiltonian in its conserved rest-energy variable is `KNOWN_THEOREM`; exact identification of the full two-own-sheet reference-leaf pullback with this minimal signed term remains `OPEN`.

The second-order scalar constraint is then simply

\[
\mathfrak C_G^{(2)}=0.
\]

Hence

\[
-2(S'+S)+4r^2-2r\pi-\pi^2=0,
\]

and therefore

\[
\boxed{
S'+S
=2r^2-r\pi-\frac12\pi^2.
}
\]

Status: `PROVED_HERE`.

But this is exactly the boundary-invariant Janus target

\[
\boxed{
(\partial_T+1)S_2
=Q_J(r,\pi)
=2r^2-r\pi-\frac12\pi^2.
}
\]

Status: target previous `PROVED_HERE`; equality with the one-parent affine-dust constraint `PROVED_HERE`.

Thus

\[
\boxed{
\texttt{PROVED_HERE: the minimal one-parent FLRW ADM constraint with an affine signed dust charge reproduces the complete synchronization-independent Janus dust common forcing through }O(E^2).
}
\]

This is a homogeneous nonlinear PASS for that candidate class.

---

## 7. Interpretation as a constraint second fundamental form

The result above is not produced by inserting a new even metric mode by hand.

At fixed background scale, write small fractional phase-space perturbations

\[
A=1+\delta A,
\qquad
P=1+\delta P.
\]

The exact gravitational function satisfies

\[
\boxed{
A-\frac{P^2}{A}
=2(\delta A-\delta P)
-(\delta P-\delta A)^2
+O(3).
}
\]

Status: `PROVED_HERE`.

The square

\[
\boxed{-(\delta P-\delta A)^2}
\]

is the quadratic curvature of the Milne gravitational constraint surface in this normalized chart.

Status: `PROVED_HERE` as the explicit second Taylor coefficient; geometric interpretation as the local second fundamental form is standard once a transverse normalization is chosen.

When the first-order signed dust source bends the solution away from Milne, this gravitational second jet forces the even/common `E^2` response.

Therefore

\[
\boxed{
\text{odd first-order dust response}
\quad\Longrightarrow\quad
\text{forced even second-order common response}
}
\]

with no second canonical gravitational pair.

Status: `PROVED_HERE` in the displayed minisuperspace candidate.

This is precisely the nonlinear pattern sought by the Born--Janus program.

---

## 8. General quadratic matter/descriptor correction

Do not assume affinity.  Write instead

\[
\boxed{
\mathfrak C_m
=E m_1(T)
+E^2m_2(T;r,\pi)
+O(E^3).
}
\]

Status: definition of the most general effective homogeneous second coefficient after the first normalization is fixed.

Then the total second-order constraint gives

\[
\boxed{
(S'+S)
=Q_J(r,\pi)+\frac12m_2(T;r,\pi).
}
\]

Status: `PROVED_HERE`.

Therefore the source-audited Janus target is reproduced iff

\[
\boxed{
m_2=0
}
\]

on the first-order constraint surface, modulo changes of constraint representative.

Status: `PROVED_HERE`.

This turns the previous broad P0-B into a single sharply defined scalar test.

---

## 9. Constraint-ideal invariance

The representative of a first-class scalar constraint is not unique.  Multiplying it by a smooth nonvanishing factor or adding an order-two term proportional to the lower-order constraint changes the off-shell Taylor coefficients without changing the same constraint surface to the tested order.

Status: `KNOWN_THEOREM` / standard constraint-representative freedom.

At second order this shifts

\[
m_2\mapsto m_2+F_1\,\mathfrak C^{(1)}
\]

for some smooth coefficient `F_1`.

Status: `PROVED_HERE` by perturbative expansion of a constraint rescaling.

Hence the invariant selector is the quotient class

\[
\boxed{
[m_2]\in
\mathcal F/\langle\mathfrak C^{(1)}\rangle.
}
\]

Status: `PROVED_HERE` as the correct on-shell equivalence class.

The exact Janus common forcing requires

\[
\boxed{[m_2]=0.}
\]

Status: `PROVED_HERE`.

This formulation is stronger than demanding a particular off-shell coefficient vanish in one canonical chart.

---

## 10. Relation to the earlier constant-`nu` failure

The earlier algebraic readout test assumed

\[
S_2=\nu r^2
\]

with constant `nu` and found no solution on an open dust interval.

Status: previous `REFUTED` result.

The present calculation explains why that ansatz failed.  The true one-parent forcing depends on the full first-order phase-space tangent:

\[
\boxed{
Q_J(r,\pi)
=2r^2-r\pi-\frac12\pi^2.
}
\]

Status: `PROVED_HERE`.

The momentum/extrinsic-curvature dependence is not evidence for a second graviton.  It is already present in the curvature of the **same** FLRW ADM constraint surface.

Status: `PROVED_HERE` in the minisuperspace construction.

Therefore

\[
\boxed{
\texttt{REFUTED: matching the Janus }E^2\texttt{ common dust response necessarily requires an independent second gravitational mode or an ad hoc constant quadratic metric embedding.}
}
\]

Status: `REFUTED` as a necessity claim.

---

## 11. What remains to be proved for the strict full candidate

The homogeneous calculation above isolates exactly one unresolved completion-dependent quantity.

The strict two-own-sheet/reference-leaf construction contains:

- two healthy pressureless matter sectors;
- an oriented parent descriptor/lapse pull-over;
- two induced metric readouts;
- one parent ADM/Holst gravitational scalar.

At the common Milne branch, the first signed source normalization has already been locked.

Status: previous `PROVED_HERE`.

The next calculation is now:

\[
\boxed{
[m_2]_{\rm full\ dust\ pullback}
\stackrel{?}{=}0.
}
\]

Status: `OPEN`.

If the homogeneous oriented lapse/readout pull-over contributes no nontrivial quadratic class, then

\[
\boxed{Q_{ref}=Q_J}
\]

follows automatically from Sections 5--9.

Status: `PROVED_HERE` conditional on `[m_2]=0`.

If instead

\[
[m_2]\neq0,
\]

the mismatch is not adjustable by the synchronization mode `C_2e^{-T}` and gives the precise amount by which the strict pulled-back matter/descriptor sector misses the Janus target.

Status: `PROVED_HERE` as falsification logic.

This is much sharper than recomputing the full common metric history from scratch.

---

## 12. Scope

This PASS is:

- homogeneous/minisuperspace;
- perturbative through `O(E^2)` around vacuum Milne;
- based on the ordinary one-parent FLRW ADM gravitational scalar;
- exact in the displayed Taylor coefficients;
- independent of the arbitrary common synchronization mode.

It is **not**:

- a proof that the full two-own-sheet reference-leaf dust pullback has `[m_2]=0`;
- a full local HDA proof with dust zero/nonzero modes;
- a global strong-field completion;
- a Hamiltonian boundedness theorem;
- a QFT/unitarity result.

Statuses: scope statement.

---

## Claim-status summary

- `KNOWN_THEOREM`: standard FLRW ADM gravity has `C_G=-p_a^2/(12a)-3ka` up to overall conventional normalization.
- `PROVED_HERE`: on `k=-1` Milne, the normalized gravitational scalar is `C_G/(3x)=A-P^2/A` with `A=a/x`, `P=p_a/p_0`.
- `PROVED_HERE`: for `u=log(a/x)=Er+E^2S+...`, `P=e^{2u}(1+u')` and the first normalized momentum perturbation is `pi=2r+r'`.
- `PROVED_HERE`: the second gravitational coefficient is `-2(S'+S)+4r^2-2r pi-pi^2`.
- `PROVED_HERE`: if the effective signed pressureless-dust parent scalar is affine in its conserved charge through `O(E^2)`, the one-parent constraint gives exactly `(partial_T+1)S=2r^2-r pi-(1/2)pi^2`.
- `PROVED_HERE`: this is exactly the synchronization-independent second-order Janus dust target derived independently from the published first integrals.
- `REFUTED`: the target common `E^2` response by itself requires a second gravitational canonical pair or a constant-`nu` algebraic repair.
- `PROVED_HERE`: with a general second effective matter/descriptor coefficient `m_2`, the mismatch is exactly `m_2/2`.
- `PROVED_HERE`: only the quotient class `[m_2] mod <C^(1)>` is invariant under constraint-representative changes; the Janus target requires `[m_2]=0`.
- `OPEN`: compute `[m_2]` from the actual full two-own-sheet/reference-leaf pressureless-dust pullback, including the oriented lapse/descriptor sector, and then retest the mixed zero/nonzero HDA only if a nontrivial repair is required.
