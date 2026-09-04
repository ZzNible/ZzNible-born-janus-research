# Translation-charge reduction PASS and parametrized-clock descent no-go

**Date:** 2026-09-04

## Executive result

The previous moment-map analysis left one concrete test: does the translation/Bondi-energy sector admit a minimal charge reduction such that the hard Janus map remains anti-symplectic and no extra physical canonical pair survives?

The answer is **yes** for a fixed-charge corner reduction, but **no** for a more naive parametrized-mechanics identification of the same corner pair with the hard evolution clock under the diagonal PT-like parity used in the current architecture.

The minimal extended cut model is

\[
\boxed{\mathcal E=\mathcal H\times T^*\mathbb R}
\]

with hard radiative phase space `(H,Omega_H)` and one translation-frame corner pair `(tau,E)`,

\[
\boxed{\Omega_{ext}=\Omega_H+d\tau\wedge dE.}
\]

The translation action

\[
\tau\mapsto\tau+a
\]

has moment map `E` (with the displayed convention). Fixing

\[
E=b
\]

and quotienting the translation-frame orbit gives

\[
\boxed{\mathcal P_b\simeq\mathcal H,\qquad \Omega_b=\Omega_H.}
\]

Thus the added corner pair contributes no physical reduced pair.

Take the JSG/PT-like corner parity

\[
\boxed{E\mapsto-E,\qquad \tau\mapsto-\tau.}
\]

This is symplectic on the corner block. Let the hard map be anti-symplectic,

\[
\boxed{J_b^*\Omega_{-b}=-\Omega_b.}
\]

On the fixed-charge level set `dE=0`, the corner two-form vanishes and the full level-set pullback is anti-presymplectic in the hard directions. The `tau` direction is null and is quotiented. Therefore the map descends exactly to the desired anti-symplectic fibre map

\[
\boxed{J_b:\mathcal P_b\to\mathcal P_{-b}.}
\]

This is a concrete `PASS / PROVED_HERE` for the one-translation charge-base mechanism.

However, if one instead tries to use the same pair `(tau,E)` as an ordinary parametrized clock with one first-class constraint

\[
\boxed{C_s=E-a_sH_s(x)=0,\qquad s=\pm,}
\]

where the hard sheet map is anti-symplectic and the corner parity remains `E` odd, `tau` odd, then preserving the constraint surfaces and preserving their characteristic gauge foliation are incompatible for any nontrivial hard Hamiltonian flow in this diagonal parity class.

The obstruction is elementary. Constraint-surface covariance fixes the target coefficient `a_{-s}`. But the characteristic vector

\[
\boxed{Z_s=\partial_\tau-a_sX_{H_s}}
\]

is pushed by the sheet map to a vector that is not proportional to the target characteristic vector when `tau -> -tau` and the hard map is anti-symplectic. The quotient therefore does not descend.

Equivalently, descent of a standard one-clock parametrized constraint requires the corner clock to be **even** under the sheet map in this class, whereas the present PT/JSG symplectic corner realization takes the asymptotic time-frame coordinate to be odd together with the odd translation charge.

Thus:

\[
\boxed{
\texttt{REFUTED: the same diagonal odd/odd translation corner pair can simultaneously serve as the symplectic JSG/PT charge block and as a standard single parametrized hard-evolution clock for an anti-symplectic hard sheet map.}
}
\]

The fixed-charge/history-fibre construction survives because it does **not** identify the cut charge with an instantaneous hard Hamiltonian through such a constraint. This is also structurally aligned with Wald-Zoupas: at null infinity with radiative symplectic flux, cut charges are not in general ordinary Hamiltonians of a closed instantaneous phase space.

A further interpretation follows. The JSG-odd energy component is an **oriented asymptotic charge**. The Lorentz invariant mass norm built from `P^mu P_mu` is even. Therefore this reduced architecture does not require identifying “odd energy charge” with a negative kinetic Hamiltonian or a negative-norm graviton mode.

That distinction is `PROVED_HERE` at the level of the charge grading, but its physical interpretation in a full Janus completion remains `CONJECTURE`.

---

## 1. Standard external ingredients

### 1.1 Radiative phase space at null infinity

Ashtekar and Streubel constructed the gravitational radiative phase space at null infinity as an infinite-dimensional symplectic space of radiative modes, with the BMS group acting canonically and the corresponding Hamiltonians interpreted as radiative fluxes.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Primary reference:

- A. Ashtekar and M. Streubel, *Symplectic Geometry of Radiative Modes and Conserved Quantities at Null Infinity*, Proc. Roy. Soc. Lond. A 376 (1981) 585-607, DOI 10.1098/rspa.1981.0109.

### 1.2 Charges with flux

At null infinity, Wald and Zoupas emphasize that when symplectic current escapes through the boundary there need not exist an ordinary Hamiltonian generating an asymptotic symmetry on an instantaneous closed-system phase space. Their prescription instead defines cut charges together with flux-balance laws.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Primary references:

- R. M. Wald and A. Zoupas, *A General Definition of “Conserved Quantities” in General Relativity and Other Theories of Gravity*, Phys. Rev. D 61 (2000) 084027, arXiv:gr-qc/9911095.
- A. M. Grant, K. Prabhu and I. Shehzad, *The Wald-Zoupas prescription for asymptotic charges at null infinity in general relativity*, Class. Quantum Grav. 39 (2022) 085002, arXiv:2105.05919.

Therefore the finite-dimensional corner model below is a **controlled reduction benchmark**, not a claim that the full WZ null-boundary phase space literally factorizes globally as `H x T*R`.

Status: scope statement.

---

## 2. Minimal one-translation corner extension

Let

\[
(\mathcal H,\Omega_H)
\]

be the hard radiative reduced phase space on a regular asymptotic patch.

Introduce one corner/frame pair

\[
\boxed{(\tau,E)\in T^*\mathbb R}
\]

and define

\[
\boxed{\mathcal E=\mathcal H\times T^*\mathbb R.}
\]

Take

\[
\boxed{\Omega_{ext}=\Omega_H+d\tau\wedge dE.}
\]

Status: `CONJECTURE` as a GR corner model; standard finite-dimensional symplectic extension as mathematics.

Let the translation-frame group `R` act by

\[
\boxed{\tau\mapsto\tau+a,\qquad E\mapsto E.}
\]

Its infinitesimal vector is `partial_tau`. Since

\[
\iota_{\partial_\tau}(d\tau\wedge dE)=dE,
\]

we have

\[
\boxed{\iota_{\partial_\tau}\Omega_{ext}=dE.}
\]

Hence

\[
\boxed{\mu=E}
\]

is the moment map for this one-translation action in the chosen convention.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 3. Fixed-charge reduction

Fix

\[
\boxed{E=b.}
\]

The level set is

\[
\mu^{-1}(b)=\mathcal H\times\mathbb R_\tau.
\]

On the level set

\[
dE=0,
\]

so

\[
\boxed{i_b^*\Omega_{ext}=\Omega_H.}
\]

The `tau` direction is null in the restricted presymplectic form and is exactly the orbit of the translation-frame action.

Quotienting gives

\[
\boxed{\mathcal P_b=\mu^{-1}(b)/\mathbb R_\tau\simeq\mathcal H.}
\]

The reduced form satisfies

\[
\boxed{\Omega_b=\Omega_H.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

DOF count:

\[
\dim\mathcal E=\dim\mathcal H+2,
\]

then fixing one moment-map value and quotienting one one-dimensional orbit removes exactly two dimensions.

Therefore

\[
\boxed{\dim\mathcal P_b=\dim\mathcal H.}
\]

No extra physical canonical pair survives the fixed-charge reduction.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 4. Corner parity from the current JSG/PT architecture

The current JSG/BMS grading has the translation charge odd:

\[
\boxed{E\mapsto-E.}
\]

Status: `SOURCE_JANUS` for the energy/four-momentum charge parity under PT.

In the local symplectic corner realization used by the project, take the conjugate asymptotic time-frame coordinate to be odd as well:

\[
\boxed{\tau\mapsto-\tau.}
\]

Status: project construction / `CONJECTURE` globally.

Then

\[
d(-\tau)\wedge d(-E)=d\tau\wedge dE,
\]

so the corner map is symplectic:

\[
\boxed{J_c^*\Omega_c=+\Omega_c.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is the one-translation version of the previous full JSG charge-block sign theorem.

---

## 5. Hard anti-symplectic fibre map

Assume the hard reduced Janus map satisfies

\[
\boxed{J_b^*\Omega_{-b}=-\Omega_b.}
\]

Status: prior `PROVED_HERE` on the tested hard Moller patch; global existence `CONJECTURE`.

Define the level-set representative

\[
\boxed{
\widehat J_b(x,\tau,E=b)
=
(J_bx,-\tau,E=-b).
}
\]

Because `dE=0` on both level sets,

\[
\widehat J_b^*i_{-b}^*\Omega_{ext}
=J_b^*\Omega_{-b}
=-\Omega_b
=-i_b^*\Omega_{ext}.
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The orbit direction transforms as

\[
\partial_\tau\mapsto-\partial_\tau,
\]

which is still tangent to the translation-frame orbit.

Therefore `Jhat_b` maps quotient orbits to quotient orbits and descends to

\[
\boxed{J_b:\mathcal P_b\to\mathcal P_{-b}.}
\]

The descended map is anti-symplectic.

Status:

\[
\boxed{\texttt{PASS / PROVED_HERE}}.
\]

Thus the simplest translation charge reduction works exactly as required.

---

## 6. Flux between charge fibres

Let a within-sheet radiative history connect two cuts with signed translation charges

\[
\boxed{E_1\to E_2}
\]

and define the outgoing integrated energy flux

\[
\boxed{F=E_1-E_2.}
\]

For the positive hard gravitational-energy flux convention,

\[
F\ge0
\]

for the energy component in the usual future orientation.

Status: `KNOWN_THEOREM` in the standard Bondi/WZ setting.

The Janus time-orientation reversal maps the chronological history to

\[
\boxed{-E_2\to-E_1.}
\]

The corresponding chronological flux is

\[
F_J=(-E_2)-(-E_1)=E_1-E_2=F.
\]

Therefore

\[
\boxed{F_J=F.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is the one-charge specialization of the previously derived cocycle law

\[
F(J\gamma)=-j_BF(\gamma).
\]

For an odd energy charge `j_B=-1`, the flux is even.

---

## 7. Why fixed-charge reduction is not a closed instantaneous Hamiltonian model

The construction above treats each cut charge `E=b` as a base level and histories as arrows between different levels.

It does **not** assert an equality

\[
E=H_{hard}(x)
\]

on each instantaneous cut.

This distinction is essential at null infinity, where Wald-Zoupas charge evolution includes symplectic flux through the boundary and the cut charge is not generically an ordinary Hamiltonian for a closed instantaneous subsystem.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}
\]

for the WZ obstruction; application to the present architecture `PROVED_HERE` as a required distinction.

---

## 8. Naive parametrized-mechanics attempt

Nevertheless, test the stronger local ansatz.

Let `s=+/-` label the sheets and suppose there is a hard Hamiltonian

\[
H_s:\mathcal H_s\to\mathbb R
\]

with Hamiltonian vector field `X_{H_s}` defined by

\[
\boxed{\iota_{X_{H_s}}\Omega_s=dH_s.}
\]

Assume one first-class parametrized constraint

\[
\boxed{C_s=E-a_sH_s=0,}
\]

where `a_s=+/-1` may depend on the sheet.

Status: test ansatz / `CONJECTURE` to be falsified.

Let the hard sheet map be anti-symplectic,

\[
J_s^*\Omega_{-s}=-\Omega_s,
\]

and suppose the hard Hamiltonians transform with parity

\[
\boxed{H_{-s}\circ J_s=\epsilon_HH_s,\qquad \epsilon_H=\pm1.}
\]

Status: general parity ansatz.

The corner parity is

\[
\boxed{E\mapsto-E,\qquad \tau\mapsto-\tau.}
\]

---

## 9. Constraint-surface covariance condition

Under the sheet map,

\[
C_{-s}\circ\widehat J_s
=-E-a_{-s}\epsilon_HH_s.
\]

For the zero set to map to the target zero set with the natural overall sign,

\[
C_{-s}\circ\widehat J_s=-C_s,
\]

we require

\[
-E-a_{-s}\epsilon_HH_s
=-E+a_sH_s.
\]

Thus

\[
\boxed{a_{-s}=-\epsilon_Ha_s.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

So the constraint surfaces themselves can be made covariant.

This is not yet enough for reduction: the characteristic null foliation of the presymplectic constraint surface must also map correctly.

---

## 10. Characteristic foliation

On the constraint surface

\[
E=a_sH_s,
\]

we have

\[
dE=a_sdH_s.
\]

Therefore

\[
\boxed{
\omega_{C_s}
=\Omega_s+a_s d\tau\wedge dH_s.
}
\]

A direct contraction shows that its null vector is

\[
\boxed{Z_s=\partial_\tau-a_sX_{H_s}.}
\]

Indeed,

\[
\iota_{Z_s}\omega_{C_s}=0.
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is the gauge/reparametrization direction to be quotiented.

---

## 11. Hard Hamiltonian vector under an anti-symplectic sheet map

From

\[
J_s^*\Omega_{-s}=-\Omega_s
\]

and

\[
H_{-s}\circ J_s=\epsilon_HH_s,
\]

one obtains

\[
\boxed{(J_s)_*X_{H_s}=-\epsilon_HX_{H_{-s}}.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is the standard Hamiltonian-vector-field transformation rule under an anti-symplectic map.

---

## 12. Failure of the characteristic foliation for an odd corner clock

Push the characteristic vector:

\[
\begin{aligned}
(\widehat J_s)_*Z_s
&=(\widehat J_s)_*\partial_\tau
-a_s(J_s)_*X_{H_s}\\
&=-\partial_\tau
+a_s\epsilon_HX_{H_{-s}}.
\end{aligned}
\]

Using

\[
a_{-s}=-\epsilon_Ha_s,
\]

the target characteristic vector is

\[
\begin{aligned}
Z_{-s}
&=\partial_\tau-a_{-s}X_{H_{-s}}\\
&=\partial_\tau+a_s\epsilon_HX_{H_{-s}}.
\end{aligned}
\]

The pushed vector is

\[
\boxed{
(\widehat J_s)_*Z_s
=-\partial_\tau+a_s\epsilon_HX_{H_{-s}},
}
\]

while the target null vector is

\[
\boxed{
Z_{-s}
=+\partial_\tau+a_s\epsilon_HX_{H_{-s}}.
}
\]

For nonzero hard flow they are not proportional.

Therefore the sheet map does not map the characteristic gauge orbit into the target characteristic gauge orbit.

Hence it cannot descend to the parametrized reduced quotient.

Status:

\[
\boxed{\texttt{REFUTED}}.
\]

This conclusion is independent of `epsilon_H`.

---

## 13. General clock-parity condition

Let the clock parity be generalized to

\[
\boxed{\tau\mapsto\epsilon_\tau\tau,\qquad \epsilon_\tau=\pm1.}
\]

while keeping

\[
E\mapsto-E
\]

and the hard anti-symplectic map.

Then

\[
(\widehat J_s)_*Z_s
=\epsilon_\tau\partial_\tau+a_s\epsilon_HX_{H_{-s}}.
\]

For this to be proportional to

\[
Z_{-s}=\partial_\tau+a_s\epsilon_HX_{H_{-s}},
\]

both coefficients require

\[
\boxed{\epsilon_\tau=+1}
\]

for a nontrivial hard Hamiltonian vector field.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore, in this diagonal one-clock ansatz:

\[
\boxed{
\text{parametrized-clock descent requires }\tau\text{ even}.}
\]

But the current PT/JSG symplectic corner realization takes

\[
E\text{ odd},\qquad \tau\text{ odd}.
\]

Hence the two uses of the same corner pair are incompatible.

---

## 14. Precise no-go

Assume simultaneously:

1. a hard reduced sheet map is anti-symplectic;
2. the translation charge is odd;
3. its canonical time-frame coordinate is also odd, so the corner block is symplectic;
4. the same corner pair is used as a standard parametrized-mechanics clock/energy pair;
5. there is a single first-class constraint `C_s=E-a_sH_s` with nontrivial hard Hamiltonian flow;
6. the sheet map must descend to the characteristic quotient.

Then Sections 9-13 give a contradiction.

Therefore:

\[
\boxed{
\texttt{REFUTED: assumptions 1--6 hold simultaneously in the diagonal one-clock parametrized model.}
}
\]

The minimal hypotheses that can be changed are:

- do **not** identify the cut charge pair with the hard parametrized clock; this is the current charge-base/history route;
- make the corner clock even, abandoning the present diagonal PT-like corner parity;
- abandon hard anti-symplecticity;
- use a more complicated/non-diagonal corner action or additional constraint structure.

Only the first option preserves all already-passed architecture without adding structure.

---

## 15. Why the fixed-charge model avoids the no-go

In fixed-charge reduction there is no constraint tying `E` to `H_s(x)`.

On `E=b`, the corner form vanishes after restriction:

\[
dE=0.
\]

The `tau` orbit is quotiented independently.

Therefore the mixed-sign action

\[
\boxed{
\text{hard anti-symplectic}
\oplus
\text{corner symplectic}
}
\]

causes no characteristic-foliation conflict.

Histories move between charge fibres by the WZ/Bondi flux law rather than by a single closed-system constraint `E-H=0` on each cut.

Status:

\[
\boxed{\texttt{PASS / PROVED_HERE}}
\]

within the minimal one-charge model.

---

## 16. Signed charge versus positive energy norm

The JSG statement is a parity of the four-momentum:

\[
\boxed{P^\mu\mapsto-P^\mu.}
\]

Status: `SOURCE_JANUS`.

Its Lorentz invariant quadratic norm obeys

\[
\boxed{P_\mu P^\mu\mapsto P_\mu P^\mu.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus any positive mass norm constructed as

\[
m=\sqrt{|P_\mu P^\mu|}
\]

is even.

Status: `PROVED_HERE`.

Therefore the present reduced architecture distinguishes:

\[
\boxed{
\text{odd oriented time-translation charge}
\neq
\text{negative kinetic norm or negative invariant mass magnitude}.
}
\]

Status: `PROVED_HERE` as a mathematical distinction.

Whether this is the physically correct interpretation of Janus negative mass is **not** claimed to be `SOURCE_JANUS`.

Status:

\[
\boxed{\texttt{CONJECTURE}}
\]

as an interpretation of the completion.

---

## 17. Relation to the Bondi mass terminology

Care is required with the phrase “Bondi mass flips sign.”

The covariant object naturally transformed by the JSG/PT grading is the oriented asymptotic four-momentum / time-translation charge.

A positive scalar mass magnitude derived from the four-momentum norm need not flip.

Status: `PROVED_HERE` as a distinction.

Therefore future project notes should preferably say

\[
\boxed{\text{signed Bondi time-translation charge}}
\]

when discussing the odd variable, unless a convention is fixed in which that quantity is literally called the Bondi mass.

Status: terminology recommendation.

---

## 18. Current verdict

The one-translation reduction gives the first concrete realization of the abstract charge/fibre architecture:

\[
\boxed{
\mathcal E=\mathcal H\times T^*\mathbb R
\longrightarrow
\mathcal P_b\simeq\mathcal H.
}
\]

After fixing the signed translation charge and quotienting the asymptotic time-frame orbit:

\[
\boxed{
J_b:\mathcal P_b\to\mathcal P_{-b}
}
\]

is anti-symplectic and there is no extra physical pair.

Status:

\[
\boxed{\texttt{PASS / PROVED_HERE}}.
\]

But the same odd/odd corner pair cannot also be used as a standard parametrized hard clock through one constraint `E-a_sH_s=0` while retaining anti-symplectic hard grading.

Status:

\[
\boxed{\texttt{REFUTED}}.
\]

This strongly favors the history/fixed-charge interpretation over an instantaneous closed-system Hamiltonian interpretation at null infinity.

---

## 19. Next decisive test

The next step should now make the one-charge model less toy-like without jumping directly to full BMS:

1. insert the explicit Ashtekar-Streubel radiative symplectic form for Bondi shear/news;
2. choose a controlled finite-mode truncation or one tensor harmonic so all kernels are explicit;
3. add the minimal translation corner/frame pair;
4. impose the Bondi/WZ energy-flux relation as a history constraint, **not** `E=H_hard`;
5. construct the orientation-reversing Janus map on `(C_{AB},N_{AB};tau,E)`;
6. verify directly that fixed-charge reduction and the flux cocycle commute with the map;
7. check whether any zero-mode/memory endpoint forces an additional nonquotient canonical pair.

A required surviving endpoint pair beyond the ordinary soft/corner structure would be a new obstruction. A PASS would justify extending the explicit construction from translations to the full BMS algebra.