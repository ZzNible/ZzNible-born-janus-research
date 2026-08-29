# Janus primary-source red-team audit — 2026-08-29

## Scope

Final adversarial verification before drafting a note to Jean-Pierre Petit. This audit is deliberately narrow: it checks the published/non-published Janus constitutive structure, the 2015 constrained variation, and the kinetic-sign issue of the 2024 two-metric action. It does **not** attempt to defend a Born/complex completion.

Status vocabulary is canonical: `PROVED_HERE / KNOWN_THEOREM / SOURCE_JANUS / NUMERICAL_EVIDENCE / CONJECTURE / REFUTED`.

## A. 2007: conjugate metrics are explicitly declared non-independent

`SOURCE_JANUS`

Petit & d'Agostini, *Bigravity as an interpretation of the cosmic acceleration* (CITV 2007 / arXiv:0712.0067), write

\[
S_+[g_+]=-S_-[g_-]
\]

and then state that the two metrics are not independent, call them conjugate, and state that if `g_+` is known `g_-` can be deduced.

This must be represented fairly: it is false to say that Petit never proposed any relation between the metrics.

However, the paper does not provide a general explicit, unique, Diff-covariant reconstruction map

\[
 g_- = F[g_+]
\]

with boundary/gauge/constraint/DOF data sufficient to define the full nonlinear theory.

## B. 2015 Eq. (14): exact scope and Schwarzschild check

Petit & d'Agostini, *Lagrangian derivation of the two coupled field equations in the Janus cosmological model*, Astrophys. Space Sci. 357, 67 (2015), introduce the bivariation constraint

\[
\delta g_+^{\mu\nu}=-\delta g_-^{\mu\nu}. \tag{14}
\]

They then motivate it using the Schwarzschild pair only **after** taking `r >> R_s`, and subsequently state that Eq. (14) will be considered the mathematical definition of Janus geometry.

### Exact check against their unexpanded Schwarzschild pair

Let

\[
x=\frac{2GM}{c^2r}.
\]

For the exact pair used immediately before the weak-field expansion,

\[
 g_{+,tt}=c^2(1-x),\qquad g_{-,tt}=c^2(1+x).
\]

Eq. (14) is a relation on the contravariant variations used in the action. Thus

\[
 g_+^{tt}=\frac{1}{c^2(1-x)},\qquad
 g_-^{tt}=\frac{1}{c^2(1+x)}.
\]

Differentiation along the mass parameter gives

\[
\partial_M g_+^{tt}
=\frac{2G}{c^4r}(1-x)^{-2},
\]

whereas

\[
-\partial_M g_-^{tt}
=\frac{2G}{c^4r}(1+x)^{-2}.
\]

They are equal only at `x=0` (or at first order in the weak-field expansion).

**Status:** `PROVED_HERE`.

Therefore the promoted exact reading of Eq. (14) is not compatible with the exact Schwarzschild `M <-> -M` pair along this parameter family. The weaker statement — Eq. (14) holds at linear/weak-field order for the displayed pair — is supported by the paper.

## C. 2015 constrained variation: only one projected Euler-Lagrange equation follows

`PROVED_HERE`

Write the first variation schematically as

\[
\delta S=\int d^4x\left[
\sqrt{|g_+|}\,E^+_{\mu\nu}\,\delta g_+^{\mu\nu}
+
\sqrt{|g_-|}\,E^-_{\mu\nu}\,\delta g_-^{\mu\nu}
\right].
\]

If Eq. (14) is enforced as the exact admissible-variation constraint, then

\[
\delta g_-^{\mu\nu}=-\delta g_+^{\mu\nu}
\]

and therefore

\[
\delta S=\int d^4x\,
\left[
\sqrt{|g_+|}E^+_{\mu\nu}
-
\sqrt{|g_-|}E^-_{\mu\nu}
\right]
\delta g_+^{\mu\nu}.
\]

Stationarity yields the single projected condition

\[
\boxed{
\sqrt{|g_+|}E^+_{\mu\nu}
-
\sqrt{|g_-|}E^-_{\mu\nu}=0
}
\]

(up to the usual boundary qualifications), not separately `E^+=0` and `E^-=0`.

The paper's Eq. (22) is already a single integral multiplying `delta g_+`; it then says this equation "is satisfied by" the pair (23a,b). That pair is indeed sufficient, but it is not equivalent to the constrained Euler-Lagrange equation without an additional independence/constitutive assumption.

This is the precise statement to communicate. Do **not** overstate it as “the whole paper is invalid”.

## D. 2019: the Eq. (14) assumption persists, but only on restricted solution families

`SOURCE_JANUS`

Petit, d'Agostini & Debergh, *Physical and Mathematical Consistency of the Janus Cosmological Model* (Progress in Physics 15(1), 2019), explicitly reuse

\[
\delta g_-^{\mu\nu}=-\delta g_+^{\mu\nu}
\]

as a “basic assumption”, test it on Newtonian/spherical and FLRW families, and note that the earlier system develops an inconsistency in a stationary spherical setting before updating it.

This does not supply a general nonlinear one-phase-space reconstruction map; it shows instead that Eq. (14) is being used as a relation on selected joint solution subsets.

Patrick Marquet's 2019 Cartan/Hodge paper derives a dual/opposite-sign field-equation structure, but does not provide the missing unique nonlinear reconstruction `z -> (g_+,g_-)` either.

## E. 2024 EPJC: the formulation changes to two independently varied metrics

`SOURCE_JANUS`

Petit, Margnat & Zejli, EPJC 84:1226 (2024), write the two-layer action

\[
A=\int \sqrt{|g|}\left(\frac{R}{2\chi}+S+\mathcal S\right)d^4x
+
\int \sqrt{|\bar g|}\left(\frac{\kappa\bar R}{2\bar\chi}+\bar S+\bar{\mathcal S}\right)d^4x.
\]

The paper then states "For any variation `delta g` and `delta bar g`, we locally obtain" two equations, so this formulation treats the metric variations independently at that step. It explicitly chooses

\[
\kappa=-1
\]

in order to obtain the desired Newtonian interaction laws.

The paper also states in its strong-field discussion that the exact source tensor of the other sector need not be supplied there, that its form would be imposed by Bianchi identities, and that someone might provide the exact tensor in the future.

## F. Bianchi does not uniquely determine a general interaction tensor

`PROVED_HERE`

Bianchi gives necessary divergence constraints. It does not, without extra constitutive/symmetry/boundary assumptions, select a unique symmetric tensor.

A flat-space explicit infinite family is

\[
X_{\mu\nu}[\phi]
=(\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)\phi,
\]

for arbitrary smooth scalar `phi`. Then identically

\[
\partial^\mu X_{\mu\nu}=0.
\]

Hence "zero divergence" alone cannot be a unique constitutive law for the cross-source tensor. It may become determining only after a sufficiently restrictive ansatz is added.

## G. 2024 kinetic-sign audit: conditional but real obstruction

The gravitational principal part in Eq. (80) has coefficients

\[
\frac{1}{\chi},\qquad \frac{\kappa}{\bar\chi}.
\]

Around a common regular vacuum background, if

1. `g` and `bar g` are independent real spin-2 fields,
2. `chi` and `bar chi` have the same sign/magnitude convention (as in the later displayed opposite-sign field equations), and
3. the unspecified matter/interaction Lagrangians do not modify the principal spin-2 derivative operator in vacuum,

then with `kappa=-1` the TT quadratic kinetic matrix has opposite inertia:

\[
K_{TT}\propto
\operatorname{diag}\left(\frac1\chi,-\frac1{\bar\chi}\right).
\]

By Sylvester's law of inertia (`KNOWN_THEOREM`), no real nonsingular local field redefinition removes that relative sign.

**Status of the conditional conclusion:** `PROVED_HERE` under assumptions 1–3.

Do **not** state unconditionally “the published theory has a physical ghost”. If the interaction terms alter the principal symbol, or if a nonstandard orientation/constraint changes the actual canonical phase space, the full spectrum must be recomputed. The correct wording is: **the literal independent-two-EH reading has an unresolved opposite kinetic-sign problem; the published action does not supply enough extra structure to demonstrate its removal.**

## H. 2025–2026 audit: no later closure found in the main corpus examined

`SOURCE_JANUS` + bounded `PROVED_HERE` statement about the audited corpus.

The 2025 Petit–d'Agostini note *How is the Janus cosmological model a simple variant...* again writes the two field equations with equal-and-opposite Einstein couplings and interaction tensors, and refers to the 2024 formulation. It does not provide a one-phase-space nonlinear reconstruction law.

The 2026 Petit–d'Agostini black-hole/plugstar paper again summarizes Janus with two metrics, opposite Einstein constants, and interaction tensors `K`/`bar K`. It does not replace them by a unique constitutive reconstruction.

Therefore, in the principal Janus corpus audited here through 2026-08-29, no later paper was found that supplies all of:

\[
\boxed{z\mapsto(g_+[z],g_-[z])}
\]

with one gravitational phase space, a complete nonlinear cross-source law, closed constraints, and a demonstrated healthy spectrum.

This is an absence statement **only for the explicitly audited corpus**, not a claim about every unpublished note or future construction.

## I. What survives for a note to J.-P. Petit

The note should retain only these narrow claims:

1. `PROVED_HERE`: Eq. (14) is justified from the displayed Schwarzschild pair only after weak-field expansion and fails as an exact contravariant tangent relation for the exact pair.
2. `PROVED_HERE`: with Eq. (14) enforced as an admissible-variation constraint, the 2015 action gives one projected Euler-Lagrange equation; (23a,b) are sufficient, not uniquely derived.
3. `PROVED_HERE` (conditional): the literal 2024 independent-two-EH reading with `kappa=-1` has opposite TT kinetic inertia unless unspecified extra structure changes the principal/canonical problem.
4. `PROVED_HERE`: Bianchi alone does not uniquely determine a generic cross tensor; and in the audited Janus corpus, the full nonlinear constitutive law remains unspecified.

## J. Claims explicitly removed from the JPP note

- “Petit never related the two metrics.” — `REFUTED` by 2007 and 2015.
- “Any constraint added to `S_EH[g_+]-S_EH[g_-]` necessarily kills either symplectic form or Hamiltonian.” — too broad; remove.
- “The 2024 action necessarily has a physical ghost.” — too categorical; replace by the conditional kinetic-sign theorem above.
- “Helmholtz conditions are violated.” — not demonstrated without explicit complete cross functionals; remove.
- Born/complex/Maslov/Pin/BMS/Møller material — unrelated to the narrow audit; omit from the first JPP note.

## K. Consequence for the research program

The audit strengthens rather than weakens the current canonical architecture:

\[
\boxed{
\text{ONE gravitational phase space}
\longrightarrow
(g_+,g_-)
}
\]

with one parent Diff/Lorentz symmetry and cross sources generated by the chain rule. This remains **our proposed completion**, not `SOURCE_JANUS`.

The next constructive task is still to close one parent scalar/Hamiltonian constraint in first-order Cartan/Holst variables; the present audit does not solve that problem, but it gives a much sharper reason why it is the right problem.
