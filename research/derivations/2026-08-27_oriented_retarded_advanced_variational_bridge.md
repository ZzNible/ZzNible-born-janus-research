# Opposite time orientations convert the retarded/advanced adjoint pair into own-time retarded reciprocity

Date: 2026-08-27

## 1. Purpose

The project previously established a variational obstruction for a **single time orientation**: if a readout uses a retarded Green operator inside an ordinary single-history action, variation produces the adjoint advanced kernel. Therefore one cannot demand a retarded kernel in both directions of a reciprocal variational coupling on the same oriented spacetime.

Janus, however, is intrinsically two-sheeted/antichronous. This note tests whether opposite time orientations change that conclusion.

They do.

The result does not construct the full Born-Janus gravity parent, but it opens a mathematically clean history-level completion class that was previously treated too pessimistically.

## 2. Green-operator adjoint theorem

Let `P` be a real formally self-adjoint Green-hyperbolic operator on a globally hyperbolic spacetime and let

\[
G_{\rm ret},\qquad G_{\rm adv}
\]

be its retarded and advanced Green operators in a fixed time orientation.

For compactly supported test sections,

\[
\boxed{
G_{\rm ret}^{\dagger}=G_{\rm adv},
\qquad
G_{\rm adv}^{\dagger}=G_{\rm ret}.
}
\]

Status: `KNOWN_THEOREM`.

This is the standard formal-adjoint property of Green operators for formally self-adjoint hyperbolic operators.

## 3. Time reversal of support

Let the minus sheet carry the opposite proper-time orientation and, after folding both sheets onto one coordinate chart, write

\[
\boxed{t_-=-t_+.}
\]

A kernel retarded in minus proper time obeys

\[
\theta(t_--t_-')
=\theta(-t_+ +t_+')
=\theta(t_+'-t_+).
\]

Therefore, after folding onto the plus-oriented time coordinate,

\[
\boxed{
G_{-,\rm ret}^{\rm folded}=G_{+,\rm adv}
}
\]

whenever the deck/time-reversal map intertwines the relevant operator.

Status: `PROVED_HERE`.

Thus "retarded on each sheet in its own future" is represented in a common folded time coordinate by a retarded/advanced pair, not by two retarded kernels.

## 4. Self-adjoint off-diagonal two-sheet kernel

Fold both source spaces onto one oriented base and write

\[
J=
\begin{pmatrix}
J_+\\
J_-
\end{pmatrix}.
\]

Define

\[
\boxed{
\mathbb G
=
\begin{pmatrix}
0&G_{\rm ret}\\
G_{\rm adv}&0
\end{pmatrix}.
}
\]

Using `G_ret^dagger=G_adv`,

\[
\boxed{\mathbb G^\dagger=\mathbb G.}
\]

Status: `PROVED_HERE`.

Hence the bilinear functional

\[
\boxed{
S_{\times}[J_+,J_-]
=\frac12\langle J,\mathbb GJ\rangle
}
\]

is an ordinary real variational functional. Equivalently,

\[
S_{\times}
=\frac12\langle J_+,G_{\rm ret}J_-\rangle
+\frac12\langle J_-,G_{\rm adv}J_+\rangle.
\]

By adjointness the two terms are equal, so one may also write

\[
S_{\times}=\langle J_+,G_{\rm ret}J_-\rangle.
\]

Status: `PROVED_HERE`.

## 5. Euler derivatives

Variation gives

\[
\boxed{
\frac{\delta S_{\times}}{\delta J_+}
=G_{\rm ret}J_-,
}
\]

and

\[
\boxed{
\frac{\delta S_{\times}}{\delta J_-}
=G_{\rm adv}J_+.
}
\]

Status: `PROVED_HERE`.

In the common folded `t_+` coordinate, the second equation is advanced. But on the minus sheet, whose own proper time is `t_-=-t_+`, the same kernel is retarded.

Therefore:

\[
\boxed{
\text{ordinary variational reciprocity}
\quad\Longleftrightarrow\quad
\text{retarded response on each sheet in its own time orientation}
}
\]

for this two-sheet off-diagonal Green kernel.

Status: `PROVED_HERE` under the stated intertwining/time-reversal assumptions.

## 6. Explicit oscillator check

For

\[
P=\partial_t^2+\omega^2,
\]

one may choose

\[
G_{\rm ret}(t,t')
=\theta(t-t')\frac{\sin\omega(t-t')}{\omega}.
\]

Its adjoint kernel is

\[
G_{\rm adv}(t,t')
=G_{\rm ret}(t',t).
\]

With `t_-=-t`, the minus-retarded support condition is

\[
t_-\ge t_-'
\iff
t\le t',
\]

which is exactly advanced support in the folded plus time.

Status: `PROVED_HERE`.

This is the simplest explicit verification that no causal contradiction is hidden in the notation.

## 7. Correction to the earlier retarded-action no-go

The earlier statement remains valid in its proper scope:

\[
\boxed{
\text{same time orientation}
+\text{ordinary reciprocal action}
+\text{retarded in both directions}
}
\]

is `REFUTED`.

But the stronger blanket inference

> an ordinary variational action can never realize a causal retarded two-way interaction if the two sectors have opposite arrows of time

is `REFUTED`.

The correct statement is that variational reciprocity requires the two directional kernels to be adjoints. Opposite time orientation turns exactly that retarded/advanced adjoint pair into own-time retarded/retarded propagation.

Status: `PROVED_HERE`.

## 8. Relation to the direct-cross-matter reciprocity no-go

This result does **not** rescue a direct cross matter action of the form

\[
S_\times[g_+,g_-,\psi_+,\psi_-]
\]

if one simultaneously demands that each matter Euler equation remain exactly the uncoupled own-metric equation. The mixed functional Hessian argument still applies to direct matter couplings.

Status: prior `PROVED_HERE`.

The oriented Green bridge is instead relevant if the nonlocal kernel belongs to a **gravitational reconstruction/intermediary** which, after elimination or readout reconstruction, mediates the interaction while the fundamental matter actions remain

\[
S_m^+[g_+,\psi_+]+S_m^-[g_-,\psi_-].
\]

Successful realization in the full theory is `CONJECTURE`.

## 9. Candidate history-level common TT reconstruction

The generic hard common TT response obeys schematically

\[
\mathcal D\,c^{TT}=S_2^{TT}[h,h]
\]

with no desired independent homogeneous TT datum.

Instead of imposing an instantaneous pseudodifferential Cauchy graph, one may define branchwise forced responses by boundary conditions:

\[
\boxed{
c_+^{TT}=G_{+,\rm ret}S_-^{TT},
\qquad
c_-^{TT}=G_{-,\rm ret}S_+^{TT}.
}
\]

After folding the minus sheet,

\[
\boxed{
c_-^{TT,\rm folded}=G_{+,\rm adv}S_+^{TT}.}
\]

This is a natural off-diagonal adjoint pair.

Status: `CONJECTURE` as a Born-Janus common-sector reconstruction; only the kernel reciprocity is proved here.

If the Green boundary prescription is fixed, no homogeneous solution is added by the reconstruction itself.

Status: `PROVED_HERE` kinematically for the linear forced problem with a fixed Green operator.

## 10. Global rather than Cauchy-local character

The construction is not an instantaneous phase-space graph. In folded time it uses data/boundary conditions from opposite temporal directions:

- plus retarded data are fixed from the plus past;
- minus own-retarded data become plus-time advanced and are fixed from the plus future.

Thus the global two-sheet system is naturally a **two-boundary/oriented boundary-value problem** rather than an ordinary one-sided Cauchy problem for the pair of readouts.

Status: `PROVED_HERE`.

This is a cost, not a contradiction. It means the construction must be judged in the boundary/global layer before being called a classical completion.

## 11. Possible relation to Janus antichrony

The JSG/Janus corpus motivates opposite time orientations between sectors/sheets (`SOURCE_JANUS`). The mathematical result above shows that this orientation structure is exactly what is needed to turn the variational retarded/advanced adjoint pair into retarded propagation relative to each sheet's own future.

The identification of the published Janus pull-over/antichrony with this specific Green-kernel completion is **not** in the source and remains `CONJECTURE`.

## 12. Remaining falsifiers

The oriented Green bridge survives only if all of the following can be met:

1. construct a Diff/Lorentz-equivariant Green operator for the relevant gauge-fixed or gauge-complex gravitational common sector;
2. show Bianchi/Noether compatibility of the reconstructed source;
3. prove that no additional homogeneous TT Cauchy pair is introduced;
4. preserve exact own-metric matter equations at the fundamental level;
5. define a sensible global two-boundary variational principle;
6. check classical energy/stability and then the oriented scattering/soft-graviton problem.

Until those steps are completed, the full Born-Janus history-level completion remains `CONJECTURE`.

## 13. Strategic consequence

The current instantaneous Cauchy-graph squeeze should not force an immediate modification of the GR kinetic sector. There is now a mathematically distinct surviving class:

\[
\boxed{
\text{one gravitational content}
+\text{two opposite time orientations}
+\text{adjoint retarded/advanced forced reconstruction}
}
\]

which is variationally consistent at the linear Green-kernel level and has no readout-homogeneous mode once its boundary prescription is fixed.

This class deserves to be tested before introducing additional physical fields or abandoning the one-phase-space program.
