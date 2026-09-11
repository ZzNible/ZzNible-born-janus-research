# Variable-constants regime — one relative logarithm controls all sheet ratios, while the instability Hessian needs an even control

**Date:** 2026-09-11

## Executive result

The published generalized scaling laws can be rewritten in the same relative logarithm used in the one-parent endpoint analysis.  This produces a useful compression of the primordial problem.

Write

\[
q:=\frac12\log\frac ab,
\qquad \frac ab=e^{2q}.
\]

The 2025 source gives separately in each sheet

\[
c\propto a^{-1/2},\quad h\propto a^{2/3},\quad G\propto a^{-1},\quad m\propto a,
\]

\[
e\propto a^{1/2},\quad \hat t\propto a^{2/3},\quad \mu_0\propto a,
\]

and the barred analogues.  `SOURCE_JANUS`.

Taking ratios between sheets gives exactly

\[
\boxed{\frac{c_+}{c_-}=e^{-q}},\qquad
\boxed{\frac{G_+}{G_-}=e^{-2q}},\qquad
\boxed{\frac{m_+}{m_-}=e^{2q}},
\]

\[
\boxed{\frac{h_+}{h_-}=e^{4q/3}},\qquad
\boxed{\frac{e_+}{e_-}=e^{q}},\qquad
\boxed{\frac{\hat t_+}{\hat t_-}=e^{4q/3}},\qquad
\boxed{\frac{\mu_{0+}}{\mu_{0-}}=e^{2q}}.
\]

`PROVED_HERE` from the published exponents.
Thus a **single** deck-odd relative scale variable can encode the whole published pattern of inter-sheet constant ratios.  No independent dynamical field is required for each varying constant at this kinematic level.

This is only a representation of the published scaling laws, not yet their dynamical derivation from the Born--Janus parent.

## Invariant energy scales do not select the sign of the q Hessian

The same source emphasizes conservation/invariance of physical equations.  Its exponents imply, for example,

\[
mc^2\propto a\,a^{-1}=\mathrm{const},
\]

\[
\frac{Gm^2}{a}\propto a^{-1}a^2a^{-1}=\mathrm{const},
\]

and

\[
\frac{h}{\hat t}\propto a^{2/3}a^{-2/3}=\mathrm{const}.
\]

`PROVED_HERE` from the source exponents.

Therefore the single-sheet generalized scaling identities by themselves are flat with respect to these characteristic energy scales.  They do not tell us whether the **relative** mode has positive, zero, or negative second variation once the two sheets are coupled.

This sharpens BJ-C312: the missing sign is genuinely information about the cross-sheet parent dynamics.

## Deck parity of the source term

Assume the homogeneous conserved `E` appearing in the published fixed-era equations is the signed temporal Noether charge and hence follows the JSG grading

\[
(q,E)\mapsto(-q,-E).
\]

Then the exact fixed-era relative force

\[
-CE A^{-p}\cosh(nq)
\]

is generated, modulo the time-dependent kinetic prefactor/friction, by a contribution proportional to

\[
\boxed{V_E(q)\propto E\sinh(nq).}
\]

This combination is deck-even because both factors are odd.
Its expansion is

\[
V_E(q)\propto E\left(nq+\frac{n^3q^3}{6}+\cdots\right).
\]

There is **no `q^2` term** from this odd charge contribution.  At the deck-fixed value `E=0`, it disappears entirely.

`PROVED_HERE` conditional on the stated JSG identification of `E`.

Hence the quadratic instability coefficient required by the one-parent double-well normal form must be controlled by deck-even background data:

\[
\boxed{B_{pot}=B_{pot}(u_{even}),}
\]

not by a lone deck-odd charge through a linear `E q` coupling.

`PROVED_HERE` as a parity constraint on any smooth deck-invariant local normal form.

## Constructive target

The minimal primordial reduced Hamiltonian consistent with all of this is therefore

\[
\boxed{
H_{odd}=\frac{A_{kin}(u)}2P^2+\frac{B(u)}2Q^2+\frac{C_4(u)}4Q^4-J_{odd}(u)Q+\cdots
}
\]

where:

- `Q` is one existing parent physical deck-odd coordinate;
- `A_kin`, `B`, `C_4` are deck-even;
- `J_odd` is deck-odd and vanishes on the symmetric precursor;
- the endpoint inverse-coframe variable remains a regular odd readout `mathcal K=kappa(Q)`.

For the source-stated spontaneous exponential asymmetry, the actual parent reduction must derive `A_kin>0` and `B<0` in the variable-constants phase.  This sign remains `OPEN`; the displayed normal form is a `CONJECTURE` for the completion.

The strongest next calculation is no longer another FLRW fit. It is the second variation of the coefficient-complete source-target Cartan/Holst parent, including the variable-constants constitutive scaling, followed by the scalar constraint/Dirac reduction onto the physical odd mode.
