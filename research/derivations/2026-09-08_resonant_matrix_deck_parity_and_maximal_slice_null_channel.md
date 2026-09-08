# Resonant matrix, deck parity, and the maximal-slice null channel

**Date:** 2026-09-08

## Purpose

The preceding pass isolated persistent coherent backgrounds as the only natural place where a long-time Floquet instability can survive after localized free KG dispersion is taken into account.  Before choosing a boson-star/oscillaton/periodic-box benchmark, the correct next step is to derive the completion-specific resonant matrix element itself.

This note does that in a way adapted to the current one-parent anti-symplectic architecture.

The main results are:

1. a general quadratic Hamiltonian formula for the **anomalous/pair-creation resonant matrix** in a positive-energy TT spectral basis;
2. a deck-parity theorem: at a fixed point of the reduced anti-symplectic involution, the Born--Janus minus-versus-reference quadratic Hessian can only have a `Q--P` block; its `Q--Q` and `P--P` blocks vanish identically;
3. for the current normalized maximal/York configuration-only class, the physical TT `Q--P` block also vanishes through the tested order because the FP clock is even in `Pi_TT` and exactly zero on the normalized slice;
4. therefore the full **completion-specific TT quadratic kernel vanishes at source-linear order on the common maximal fixed-point benchmark**.  The direct homogeneous-KG Mathieu modulation found in the preceding note is a common/reference matter effect, not a Born--Janus-specific one;
5. on a nonmaximal persistent background the first possible `O(source)` completion-specific Floquet channel is the physical TT `Q--P` block.  Its resonant matrix element is written explicitly below.

This is a local perturbative statement about the current completion candidate, not a statement about published Janus.

---

## 1. Reference TT spectral basis

Let the reduced/gauge-fixed reference TT quadratic Hamiltonian be diagonalized as

\[
\boxed{
H_{0,TT}
=\frac12\sum_a\left(p_a^2+\omega_a^2q_a^2\right),
\qquad \omega_a>0.
}
\]

Status: `KNOWN_THEOREM` locally for a positive diagonalizable quadratic Hamiltonian / spectral decomposition on the chosen stable reference domain.

Here `a` includes spatial mode labels and TT polarization labels.  Boundary/continuous-spectrum normalization is suppressed; the formulas below are first written in a discrete/box notation and extend by replacing sums with spectral integrals.

Define

\[
W:=\operatorname{diag}(\omega_a).
\]

The complex normal variables are

\[
\boxed{
q=\frac1{\sqrt2}W^{-1/2}(a+a^*),
\qquad
p=-\frac{i}{\sqrt2}W^{1/2}(a-a^*).
}
\]

Status: `PROVED_HERE` / canonical normal-mode change of variables.

---

## 2. General lower-order periodic quadratic perturbation

Write the completion-specific TT quadratic perturbation as

\[
\boxed{
\Delta H_2(t)
=\frac12q^TA(t)q
+q^TD(t)p
+\frac12p^TC(t)p,
}
\]

with

\[
A^T=A,
\qquad
C^T=C.
\]

For real classical variables the middle term is equivalently the symmetrized `Q--P` block.

Status: definition.

Assume a persistent periodic component with fundamental frequency `Omega`,

\[
A(t)=\sum_nA_ne^{-in\Omega t},
\quad
D(t)=\sum_nD_ne^{-in\Omega t},
\quad
C(t)=\sum_nC_ne^{-in\Omega t}.
\]

Reality gives the usual `(-n)` adjoint relations.

Status: definition.

---

## 3. Anomalous resonant matrix

Substitute the normal variables into `Delta H_2`.  The coefficient of the pair-creation term can be written

\[
\boxed{
\Delta H_{pair}
=\frac12a^{*T}\mathcal G(t)a^*
+\frac12a^T\mathcal G(t)^*a,
}
\]

where

\[
\boxed{
\mathcal G(t)
=\frac12W^{-1/2}A(t)W^{-1/2}
-\frac12W^{1/2}C(t)W^{1/2}
+i\,\operatorname{Sym}\!\left(W^{-1/2}D(t)W^{1/2}\right).
}
\]

Status: `PROVED_HERE` by direct substitution and collection of the `a^*a^*` and `aa` coefficients.

For the `n`th Fourier harmonic,

\[
\boxed{
\mathcal G_n
=\frac12W^{-1/2}A_nW^{-1/2}
-\frac12W^{1/2}C_nW^{1/2}
+i\,\operatorname{Sym}\!\left(W^{-1/2}D_nW^{1/2}\right).
}
\]

Status: `PROVED_HERE`.

In the interaction picture, the pair term coupling modes `a,b` carries phase

\[
e^{i(\omega_a+\omega_b-n\Omega)t}.
\]

Therefore the pair/squeezing resonance condition is

\[
\boxed{
n\Omega=\omega_a+\omega_b.
}
\]

Status: `KNOWN_THEOREM` / rotating-wave-Floquet resonance condition, with the displayed matrix element `PROVED_HERE`.

On an isolated exact resonance, the leading exponential rate is controlled by the singular/eigenvalues of the resonant block of `mathcal G_n`; in the one-mode case it is simply

\[
\boxed{\gamma=|\mathcal G_n|+O(\|\Delta H_2\|^2).}
\]

Status: `KNOWN_THEOREM` for first-order Hamiltonian averaging/Floquet theory.

### Potential-only check

If `D=C=0`,

\[
\boxed{(\mathcal G_n)_{ab}=\frac{(A_n)_{ab}}{2\sqrt{\omega_a\omega_b}}.}
\]

Status: `PROVED_HERE`.

For one oscillator with

\[
A(t)=v\cos(2\omega t),
\]

one has `A_1=v/2`, hence

\[
\gamma=\frac{|v|}{4\omega},
\]

which reproduces the standard Mathieu result.

Status: `PROVED_HERE` consistency check.

---

## 4. Number-conserving resonant matrix

The `a^*a` block is

\[
\boxed{
\mathcal N(t)
=\frac12W^{-1/2}A(t)W^{-1/2}
+\frac12W^{1/2}C(t)W^{1/2}
-i\,\operatorname{Anti}\!\left(W^{-1/2}D(t)W^{1/2}\right).
}
\]

Status: `PROVED_HERE` by the same substitution.

Its resonance condition is

\[
\boxed{n\Omega=\omega_a-\omega_b}
\]

or the opposite sign harmonic.

Status: `KNOWN_THEOREM`.

For a positive-energy TT sector, the isolated number-conserving resonant evolution is generated by a Hermitian `mathcal N` and is unitary in the mode-amplitude norm.  It produces mode conversion/Rabi beating rather than an exponential instability.

Status: `PROVED_HERE` from the anti-Hermitian interaction-picture generator; equivalent statement is standard `KNOWN_THEOREM`.

Therefore the leading Floquet-instability diagnostic in the present positive-TT sector is the anomalous block `mathcal G`, not a difference-frequency `a^*a` resonance.

---

## 5. Reduced anti-symplectic deck and Hessian parity

The surviving local reduced deck is

\[
\boxed{j(Q,P)=(-Q,+P),}
\]

with

\[
j^*\Omega_{red}=-\Omega_{red}.
\]

Status: previous `PROVED_HERE`.

Let `F` be any smooth reduced sector functional and define its deck-conjugate

\[
F_-(Q,P):=F(-Q,+P).
\]

Let

\[
\Delta F:=F_- -F.
\]

At a fixed point of the deck,

\[
Q_*=0,
\qquad
j(Q_*,P_*)=(Q_*,P_*),
\]

write the Hessian of `F` as

\[
K=D^2F_*
=\begin{pmatrix}
A&B\\
B^T&C
\end{pmatrix}.
\]

Since

\[
J:=Dj=\begin{pmatrix}-I&0\\0&I\end{pmatrix},
\]

we have

\[
D^2F_-|_*=J^TKJ.
\]

Therefore

\[
\boxed{
D^2\Delta F|_*
=J^TKJ-K
=\begin{pmatrix}
0&-2B\\
-2B^T&0
\end{pmatrix}.
}
\]

Status: `PROVED_HERE` by direct block multiplication.

This is an exact local selection rule:

\[
\boxed{
\Delta K_{QQ}=0,
\qquad
\Delta K_{PP}=0,
\qquad
\Delta K_{QP}\text{ is the only possible quadratic deck-odd block.}
}
\]

Status: `PROVED_HERE` at every deck-fixed point.

---

## 6. Direct own-sheet matter Hessian is exactly deck-even

On the physical slice, the current readouts have the form

\[
\boxed{
g_+(Q)=\mathcal E(Q),
\qquad
g_-(Q)=\mathcal E(-Q).}
\]

Status: previous `PROVED_HERE` as the local reduced construction.

For a fixed matter canonical state `psi`, let

\[
F(Q):=H_m[\mathcal E(Q),\psi].
\]

Then the minus direct matter functional is exactly `F(-Q)`.

At `Q=0`,

\[
\boxed{
D^2F(-\cdot)|_0=D^2F|_0.
}
\]

Status: `PROVED_HERE`.

Writing

\[
\mathcal E(Q)
=\bar g+LQ+\frac12\mathcal B_2(Q,Q)+\cdots,
\]

the equality is explicit:

\[
\boxed{
D^2(H_m\circ\mathcal E(\pm\cdot))_0[h,h]
=D^2H_m[Lh,Lh]
+DH_m[\mathcal B_2(h,h)].
}
\]

Status: previous/current `PROVED_HERE`.

Thus all direct `TT^2 x source` terms, including the common constrained second-fundamental-form contribution encoded in `mathcal B_2`, are the same for the reflected minus readout and for an ordinary unreversed own-sheet readout at the common point.

Status: `PROVED_HERE`.

Consequently

\[
\boxed{
\Delta A_{direct}=0
}
\]

for the completion-specific `Q--Q` TT kernel at the common point, even when the matter state is time dependent.

Status: `PROVED_HERE`.

---

## 7. Upgrade of the previous homogeneous-KG Mathieu interpretation

The preceding pass found for one homogeneous canonical KG block the direct TT modulation

\[
\delta H_{TT}^{m}
=-\frac{\kappa\eta^2m^2}{8}
\cos(2mt)\,h_{ij}h^{ij}.
\]

Status: previous `PROVED_HERE` for the isolated matter block.

Section 6 now proves a stronger interpretation:

\[
\boxed{
\text{this direct }Q^2\text{ modulation is deck-even.}
}
\]

Therefore it is present equally in the reflected minus own-sheet Hessian and in the unreversed own-sheet reference Hessian at the common point.

Status: `PROVED_HERE`.

Hence

\[
\boxed{
\texttt{REFUTED: the direct homogeneous-KG Mathieu }Q^2\texttt{ term is itself a Born--Janus-specific resonant kernel at source-linear order.}
}
\]

The toy remains a correct demonstration of a generic matter-driven Mathieu mechanism, but it cancels from the **completion-specific minus-versus-own-sheet subtraction** at the common fixed point.

---

## 8. What anti-symplectic parity still allows

The deck-parity theorem does **not** imply that the entire completion-specific quadratic kernel always vanishes.  It allows the mixed physical block

\[
\boxed{
\Delta H_{QP}(t)=Q^TD_{BJ}(t)P.
}
\]

Status: `PROVED_HERE` as the only deck-odd quadratic possibility at a fixed point.

For such a pure `Q--P` perturbation,

\[
A=C=0,
\]

so the anomalous matrix is

\[
\boxed{
\mathcal G_n^{QP}
=i\,\operatorname{Sym}
\left(W^{-1/2}D_{BJ,n}W^{1/2}\right).
}
\]

Status: `PROVED_HERE`.

Componentwise,

\[
\boxed{
(\mathcal G_n^{QP})_{ab}
=\frac{i}{2}
\left[
\sqrt{\frac{\omega_b}{\omega_a}}(D_{BJ,n})_{ab}
+\sqrt{\frac{\omega_a}{\omega_b}}(D_{BJ,n})_{ba}
\right].
}
\]

Status: `PROVED_HERE`.

The corresponding leading instability surface is

\[
\boxed{n\Omega=\omega_a+\omega_b.}
\]

Status: `KNOWN_THEOREM` plus the current matrix element.

For one mode with `D_BJ(t)=d cos(2 omega t)`, the exact first-order reduction gives

\[
\boxed{\gamma=|d|/2+O(d^2).}
\]

Status: `PROVED_HERE`, consistent with eliminating `p` to obtain `qddot+[omega^2-d_dot]q=0` at first order.

Thus a time-dependent `Q--P` kernel is a genuine possible squeezing channel even though `Q^2` and `P^2` deck-odd differences vanish.

---

## 9. Current maximal/York class kills the physical TT `Q--P` block

The normalized York/FP clock is

\[
T=\mathcal M^{-1}p,
\]

where `p` is the trace clock momentum.

On the normalized maximal slice,

\[
\boxed{p=0\quad\Longrightarrow\quad T=0}
\]

for every regular TT momentum and matter state.

Status: previous `PROVED_HERE`.

Therefore

\[
\boxed{D_{\Pi^{TT}}T|_{\mathcal S}=0.}
\]

Status: previous `PROVED_HERE`.

Moreover the exact maximal York operator is even in the TT momentum through `K_TT^2`, so

\[
\boxed{T[K^{TT};p]=T[-K^{TT};p]}
\]

and there is no term linear in `Pi_TT` in the clock pieces entering the tested descriptor jets.

Status: previous `PROVED_HERE`.

The physical metric readouts themselves are configuration-only on the reduced slice.

Status: previous `PROVED_HERE`.

Hence, after quotienting the vertical FP gauge-return terms, the matter/readout sector has no physical reduced derivative linear in `Pi_TT` on the normalized maximal hard-TT slice through the tested order.

Therefore

\[
\boxed{
D_{BJ}^{TT}=0
}
\]

for the physical completion-specific `Q_TT--P_TT` Hessian block in this declared maximal/configuration-only sub-class.

Status: `PROVED_HERE` from the three displayed properties; this does not cover nonmaximal gauges/backgrounds.

The primary `P_TT--P_TT` Hessian is already known to equal the undeformed parent GR block, so its completion-specific difference also vanishes.

Status: previous `PROVED_HERE`.

---

## 10. Maximal fixed-point null-channel theorem

Combine Sections 6 and 9.

At a common deck-fixed background on the normalized maximal slice, in the current reference-leaf/configuration-only/canonical-KG class through the tested order,

\[
\boxed{
\Delta K_{TT}^{BJ-ref}
=\begin{pmatrix}
\Delta K_{QQ}&\Delta K_{QP}\\
\Delta K_{PQ}&\Delta K_{PP}
\end{pmatrix}
=0.
}
\]

Status: `PROVED_HERE` under the explicitly stated local assumptions.

Consequently every source-linear completion-specific TT resonant matrix element vanishes:

\[
\boxed{
\mathcal G_{BJ,n}^{(1)}=0
}
\]

on this benchmark.

Status: `PROVED_HERE`.

For canonical KG field amplitude `eta`, source-linear order is `O(eta^2)`.  Hence

\[
\boxed{
\mathcal G_{BJ,n}=O(\eta^4)
}
\]

unless another assumption is left, e.g. a nonmaximal background, a non-fixed-point gravitational displacement, a boundary/zero-mode contribution, or a higher-order horizontal physical momentum dependence.

Status: `PROVED_HERE` as perturbative scaling relative to the declared class.

Thus

\[
\boxed{
\texttt{REFUTED: a source-linear }O(\eta^2)\texttt{ Born--Janus-specific TT Floquet instability exists on the common normalized maximal fixed-point benchmark.}
}
\]

Status: `REFUTED` for this benchmark class.

---

## 11. Small nonzero background displacement

Let the persistent gravitational background have a small reduced physical displacement

\[
Q_{bg}=O(\beta)
\]

from the deck fixed point, where `beta` is a weak source amplitude.

Because the direct deck difference

\[
\Delta F(Q)=F(-Q)-F(Q)
\]

is odd in `Q`, its Hessian is also odd:

\[
\boxed{
D^2\Delta F(Q_{bg})
=D^3\Delta F(0)[Q_{bg}]+O(Q_{bg}^3).
}
\]

Status: `PROVED_HERE` by Taylor parity.

For a matter background whose quadratic stress coefficients are themselves `O(beta)`, the direct completion-specific TT Hessian generated by shifting away from the fixed point is therefore

\[
\boxed{O(\beta^2).}
\]

Status: `PROVED_HERE` under the stated weak-source scaling.

For KG field amplitude `eta`, `beta=O(eta^2)`, hence this direct channel begins at

\[
\boxed{O(eta^4).}
\]

Status: `PROVED_HERE`.

This matches the independent earlier observation that the mixed conformal-resolver feedback enters the reduced TT Hessian only from `O(eta^4)` under the flat-reference orthogonality assumptions.

Status: consistency with previous `PROVED_HERE`.

---

## 12. What can produce a leading `O(source)` Born--Janus resonance

The maximal fixed-point theorem leaves a precise list.

A leading completion-specific resonant matrix can occur only if at least one of the following is present:

1. **nonmaximal physical phase background**: the reduced descriptor/readout acquires a genuine `Q_TT--P_TT` block odd under the anti-symplectic deck;
2. **background away from the deck fixed set** at order independent of the tested matter source;
3. **boundary/zero/charge sector** not represented by the regular bulk FP inverse;
4. **higher Janus/source order** generating horizontal physical momentum dependence;
5. a completion modification that abandons the current configuration-only physical readout class.

Status: `PROVED_HERE` as exhaustion relative to Sections 5--10.

This is much sharper than searching arbitrary periodic potentials.

---

## 13. Revised next persistent-background test

The next useful persistent background must be nonmaximal or otherwise carry nontrivial physical phase-space motion.  On such a background compute the reduced completion-specific mixed Hessian

\[
\boxed{
D_{BJ}(t)
:=\frac{\delta^2(H_{BJ}-H_{ref})}
{\delta Q_{TT}\,\delta P_{TT}}
}
\]

after full constraint/gauge reduction.

Status: definition / `OPEN` target.

Then Fourier-decompose

\[
D_{BJ}(t)=\sum_nD_{BJ,n}e^{-in\Omega t}
\]

and evaluate

\[
\boxed{
(\mathcal G_n^{QP})_{ab}
=\frac{i}{2}
\left[
\sqrt{\frac{\omega_b}{\omega_a}}(D_{BJ,n})_{ab}
+\sqrt{\frac{\omega_a}{\omega_b}}(D_{BJ,n})_{ba}
\right].
}
\]

The first genuine Born--Janus Floquet falsifier is

\[
\boxed{
\mathcal G_n^{QP}\ne0
\quad\text{on}\quad
n\Omega=\omega_a+\omega_b
}
\]

**together with** a self-consistent persistent background and a stable reference comparison.

Status: `OPEN` as an occurrence; the criterion itself is `PROVED_HERE` / `KNOWN_THEOREM` Floquet logic.

A vanishing `D_BJ,n` on all sum-resonant surfaces would push the first persistent-background instability test to `O(source^2)`.

---

## 14. Consequence for benchmark choice

A stationary complex boson-star-type background has a time-independent stress tensor despite a harmonic complex scalar phase.  Its linear coefficients are therefore stationary rather than periodically pumped in a coordinate system adapted to the timelike Killing field.

Status: `KNOWN_THEOREM` for the standard harmonic complex-scalar ansatz when such matter is used.

Such a background is useful for canonical-energy/spectral stability, but not for testing a nonzero periodic `D_BJ,n` unless the completion introduces additional time dependence.

Status: `PROVED_HERE` as benchmark logic.

A real-scalar oscillaton or another genuinely periodic/quasiperiodic self-gravitating background is therefore the more direct target for the `Q--P` Floquet matrix.

Status: research-design conclusion / `CONJECTURE` as the best next benchmark, not a published-Janus statement.

---

## Claim-status summary

- `PROVED_HERE`: the general anomalous quadratic resonant matrix is `G=1/2 W^-1/2 A W^-1/2 -1/2 W^1/2 C W^1/2 + i Sym(W^-1/2 D W^1/2)`.
- `KNOWN_THEOREM`: pair resonance occurs on `n Omega=omega_a+omega_b`; the resonant anomalous block controls first-order Floquet growth.
- `PROVED_HERE`: number-conserving difference-frequency resonances are unitary mode conversion in the positive-energy TT sector, not an exponential instability by themselves.
- `PROVED_HERE`: at an anti-symplectic deck fixed point, the minus-versus-reference quadratic Hessian has only a `Q--P` block; `Q--Q` and `P--P` differences vanish.
- `PROVED_HERE`: direct own-sheet matter `TT^2` response, including the common second embedding jet, is deck-even at the common point.
- `REFUTED`: the direct homogeneous-KG Mathieu `Q^2` term is itself a Born--Janus-specific resonant kernel at source-linear order.
- `PROVED_HERE`: a deck-odd `Q--P` kernel has anomalous matrix `G_n^QP=i Sym(W^-1/2 D_n W^1/2)` and can parametrically squeeze on the sum-resonance surface.
- `PROVED_HERE`: in the normalized maximal/York configuration-only class, `T=0`, `D_PiTT T=0`, and York parity exclude a physical `Q_TT--P_TT` completion-specific block through the tested order.
- `PROVED_HERE`: therefore the full completion-specific TT quadratic kernel and all source-linear TT Floquet matrix elements vanish on the common normalized maximal fixed-point benchmark.
- `REFUTED`: an `O(eta^2)` Born--Janus-specific TT Floquet instability exists on that benchmark for weak KG amplitude `eta`.
- `PROVED_HERE`: a small source-generated displacement away from the deck fixed point pushes the direct completion-specific TT Hessian to `O(source^2)=O(eta^4)`.
- `OPEN`: the physical `Q--P` kernel `D_BJ(t)` on a self-consistent nonmaximal persistent background, its sum-resonant matrix elements, boundary/charge sectors and higher-order channels.
