# Homogeneous KG scalar-rank test for the reciprocal Born/Yamabe candidate

**Date:** 2026-09-02

This pass tests the scalar second-class pair `(C_B, chi)` on homogeneous hyperbolic CMC backgrounds with canonical Klein-Gordon matter. It sharpens the previous local Dirac result: the pair remains nondegenerate near the Milne/Minkowski regime, but it can lose rank at finite field strength for sufficiently potential-dominated minus-sector KG matter.

The result is a scalar/foliation obstruction, not a TT ghost.

All important statements use the project status vocabulary.

---

## 1. Candidate and homogeneous variables

Use the current spacetime readout candidate

\[
q_- = u^8 q,
\qquad
N_-=-u^{-4}N,
\qquad
\beta_- = \beta,
\]

with `u` determined on every preferred CMC leaf by

\[
-8\Delta_q u+R[q]u+\frac23K^2u^5=0.
\]

Status: full completion `CONJECTURE`; the displayed readout identities are the current candidate definition.

On homogeneous hyperbolic data

\[
q_{ij}=a^2\gamma^{(-1)}_{ij},
\qquad
V:=a^3,
\]

and with the project ADM normalization,

\[
\boxed{
\{V,K\}=\frac32.
}
\]

The reduced gravitational scalar constraint is

\[
\boxed{
H_G(V,K)=-\frac13VK^2+3V^{1/3}.
}
\]

Status: `PROVED_HERE` in the previously fixed minisuperspace normalization.

The homogeneous Yamabe equation gives

\[
\boxed{
u:=u^4=\frac{9}{a^2K^2}.}
\]

Equivalently, if `v=dot a/N` and `K=-3v/a`,

\[
\boxed{u^4=v^{-2}.}
\]

Status: `PROVED_HERE`.

---

## 2. Homogeneous KG terms under the readout

For one canonical KG field define on the parent spatial metric

\[
A:=\frac{p_\phi^2}{2V},
\qquad
C:=\frac{V}{2}m^2\phi^2.
\]

There is no gradient term on the homogeneous background.

The reciprocal Born/Yamabe lapse-spatial readout maps the minus KG Hamiltonian to

\[
\boxed{
M_- = u^{-16}A+u^8C.
}
\]

Status: `PROVED_HERE`.

Write

\[
\widetilde A:=u^{-16}A,
\qquad
\widetilde C:=u^8C,
\qquad
M_-:=\widetilde A+\widetilde C.
\]

At fixed `K`, since `u^4 propto V^{-2/3}`, one has

\[
\boxed{
\widetilde A\propto V^{5/3},
\qquad
\widetilde C\propto V^{-1/3}.
}
\]

Therefore

\[
\boxed{
\left.\partial_VM_-\right|_K
=\frac{1}{3V}\left(5\widetilde A-\widetilde C\right).
}
\]

Status: `PROVED_HERE`.

The ratio of the two terms is the same as in the physical minus KG energy because the lapse prefactor multiplies both terms equally. Hence define the physical instantaneous minus equation-of-state parameter

\[
\boxed{
w_-:=\frac{\widetilde A-\widetilde C}{\widetilde A+\widetilde C}.}
\]

Then

\[
\boxed{
5\widetilde A-\widetilde C=(2+3w_-)M_-.
}
\]

Status: `PROVED_HERE`.

For a canonical homogeneous KG field,

\[
-1\le w_-\le1.
\]

Status: `PROVED_HERE`.

---

## 3. General two-sector homogeneous lapse coefficient

Let the homogeneous scalar constraint be

\[
\boxed{
\mathcal C_B
=H_G+\mu H_+ -\mu M_-
\approx0,
}
\]

where the common positive coupling `mu` is kept symbolic and can absorb the project's normalization convention.

Define positive parent-weighted homogeneous densities

\[
\epsilon_+:=\mu\frac{H_+}{V},
\qquad
\epsilon_-:=\mu\frac{M_-}{V}.
\]

For the plus homogeneous KG field define

\[
w_+:=\frac{A_+-C_+}{A_++C_+}.
\]

Status: definitions.

Because

\[
\{K,F(V,K)\}=-\frac32\partial_VF|_K,
\]

the homogeneous Dirac/lapse coefficient is

\[
\mathcal G:=\{K,\mathcal C_B\}.
\]

A direct derivative gives

\[
\boxed{
\mathcal G
=\frac12K^2-\frac{3}{2a^2}
+\frac32w_+\epsilon_+
+\frac12(2+3w_-)\epsilon_-.
}
\]

Status: `PROVED_HERE`.

The constraint itself implies

\[
\boxed{
\epsilon_- -\epsilon_+
=\frac3{a^2}-\frac13K^2.
}
\]

Using this identity eliminates `K^2` and yields the particularly simple form

\[
\boxed{
\mathcal G
=\frac3{a^2}
+\frac32(1+w_+)\epsilon_+
+\frac12(3w_- -1)\epsilon_-.
}
\]

Status: `PROVED_HERE`.

This is the exact homogeneous zero-mode coefficient of the scalar Dirac matrix in the current candidate and normalization.

---

## 4. Interpretation of the signs

For canonical plus KG matter,

\[
1+w_+\ge0,
\]

so the plus-sector contribution to `mathcal G` is nonnegative.

Status: `PROVED_HERE`.

The minus-sector contribution changes sign at

\[
\boxed{w_-=\frac13.}
\]

For

\[
w_-<\frac13,
\]

it lowers the scalar lapse coefficient.

Status: `PROVED_HERE`.

This effect comes from the phase-space dependence of the composite minus readout; it is not a negative TT kinetic term.

Status: `PROVED_HERE`.

---

## 5. Exact minus-only certificate

Set the plus matter background to zero:

\[
\epsilon_+=0.
\]

Define

\[
\boxed{
s:=1-\frac{a^2K^2}{9}=1-v^2.}
\]

On the physical sub-Milne branch,

\[
0<s<1.
\]

The constraint gives

\[
\boxed{
\epsilon_- = \frac{3s}{a^2}.
}
\]

Status: `PROVED_HERE`.

Substitution in the Dirac coefficient yields

\[
\boxed{
\mathcal G
=\frac3{a^2}
\left[
1+\frac{s}{2}(3w_- -1)
\right].
}
\]

Status: `PROVED_HERE`.

Hence the homogeneous scalar pair loses rank when

\[
\boxed{
s_*=\frac{2}{1-3w_-}.}
\]

A zero occurs inside the physical interval `0<s<1` iff

\[
\boxed{w_-<-\frac13.}
\]

Status: `PROVED_HERE`.

Examples:

\[
w_-=-1\quad\Rightarrow\quad s_*=\frac12,
\]

\[
w_-=-\frac23\quad\Rightarrow\quad s_*=\frac23,
\]

and as

\[
w_-\to-\frac13^-\quad\Rightarrow\quad s_*\to1^-.
\]

Status: `PROVED_HERE`.

Canonical KG initial data can realize any instantaneous `w_- in [-1,1]` while keeping positive energy. The field amplitude can then be chosen so that the scalar constraint gives the required positive `epsilon_-=3s_*/a^2`.

Therefore there exist regular positive-energy canonical KG homogeneous backgrounds for which

\[
\boxed{\{K,\mathcal C_B\}=0.}
\]

Status: `PROVED_HERE`.

---

## 6. Consequence for Dirac rank

The previous local result established that near the Milne/Minkowski regime (`s` sufficiently small and matter sufficiently weak) the lapse-fixing operator has the GR elliptic principal symbol and is invertible.

Status: prior `PROVED_HERE`.

The present calculation shows that the stronger statement

> the scalar pair `(C_B,chi)` remains second-class for every positive-energy canonical KG background

is

\[
\boxed{\texttt{REFUTED}}.
\]

At `mathcal G=0`, the homogeneous CMC preservation equation

\[
\dot K=N\mathcal G
\]

cannot determine the homogeneous lapse. If the prescribed `dot tau` is nonzero there is no homogeneous lapse solution; if it vanishes the lapse becomes undetermined. In both cases the scalar Dirac matrix loses rank.

Status: `PROVED_HERE`.

This is a **constraint-rank / preferred-foliation breakdown**, not by itself a ghost or negative-energy propagating degree of freedom.

Status: `PROVED_HERE`.

---

## 7. Relation to energy conditions

For a canonical scalar, `w_-<-1/3` corresponds to sufficiently potential-dominated data and violates the strong-energy-condition inequality `rho+3p>=0`, while the null-energy condition can remain satisfied.

Status: `KNOWN_THEOREM` + `PROVED_HERE` application.

Therefore the rank-loss backgrounds are not exotic phantom matter; an ordinary canonical massive scalar can realize them.

Status: `PROVED_HERE`.

This matters because excluding them would be an additional physical restriction on the completion, not a consequence of ordinary positive-energy/NEC assumptions.

Status: `PROVED_HERE`.

---

## 8. Scope and possible exits

The result does **not** refute the candidate as a local perturbative completion around weak fields. In the minus-only certificate,

\[
\mathcal G\to\frac3{a^2}>0
\qquad(s\to0),
\]

so the local Dirac result is recovered.

Status: `PROVED_HERE`.

The following possible exits remain logically open:

1. restrict the physical domain so that the evolution never reaches `mathcal G=0`;
2. restrict the allowed minus matter states, for example by imposing an effective bound `w_- >= -1/3` on the relevant branch;
3. modify the lapse/spatial readout away from the reciprocal Born/Yamabe candidate at finite field strength while preserving its weak-field jet;
4. change the physical foliation condition so its Dirac bracket does not use `K` alone.

Status: logical alternatives `PROVED_HERE`; viability of each is `CONJECTURE`.

None is currently selected by a Janus primary-source principle.

Status: `PROVED_HERE` based on the currently inspected source corpus.

---

## 9. Current interpretation

The current candidate has now passed a meaningful **local** set of tests:

- one scalar multiplier;
- two local gravitational DOF near the vacuum;
- no direct TT kinetic correction from pressure matter;
- spatial-Diff covariance;
- regular Yamabe scalar reflection;
- reciprocal lapse weak-field sign.

But it has failed the stronger global requirement of scalar-rank preservation for arbitrary positive-energy KG backgrounds.

Status: local successes `PROVED_HERE`; global all-background claim `REFUTED`.

The highest-value next test is to determine whether the rank-loss surface `mathcal G=0` is accompanied by a divergence or sign change in the reduced scalar response after explicitly eliminating the constrained scalar pair, and whether any such pathology feeds back into the TT Hamiltonian. That distinguishes a mere CMC-coordinate boundary from a genuine dynamical instability.

Status: `CONJECTURE` / next task.
