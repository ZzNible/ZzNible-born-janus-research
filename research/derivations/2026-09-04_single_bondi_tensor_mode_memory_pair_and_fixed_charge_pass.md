# Single Bondi tensor mode: memory-pair grading and fixed-charge PASS

**Date:** 2026-09-04

## Executive result

The translation-charge toy model passed fixed-charge reduction. The next test inserts an explicit one-mode truncation of the Ashtekar-Streubel radiative symplectic form.

For one real tensor harmonic with shear amplitude `q(u)` and news amplitude

\[
\boxed{n(u)=q'(u),}
\]

the radiative symplectic form is, up to a positive convention-dependent constant `kappa_AS`,

\[
\boxed{
\Omega_{AS}
=\kappa_{AS}\int_{-\infty}^{+\infty}du\;\delta q(u)\wedge\delta q'(u).
}
\]

Take the orientation-reversing Born-Janus map

\[
\boxed{q_-(u)=-q_+(-u).}
\]

Then

\[
\boxed{q_-'(u)=+q_+'(-u),}
\]

and direct substitution gives

\[
\boxed{J_{rad}^*\Omega_{AS,-}=-\Omega_{AS,+}.}
\]

Thus the **entire one-mode radiative phase space**, including its endpoint/memory sector when those modes are allowed, is anti-symplectic. This sharpens the previous architecture:

\[
\boxed{
\text{radiative hard + radiative soft/memory: anti-symplectic},
}
\]

whereas the independent moment-map/frame corner pair `(tau,E)` carrying the JSG translation charge remains

\[
\boxed{
\text{charge/frame corner: symplectic}.
}
\]

Therefore the earlier shorthand “soft/corner is symplectic” was too coarse. There are at least two different boundary-sensitive structures:

1. **radiative endpoint/memory modes**, inherited from the Ashtekar-Streubel shear/news field and transformed anti-symplectically with the radiative fibre;
2. **Hamiltonian charge/frame corner variables**, introduced to realize the asymptotic moment map and transformed symplectically according to the JSG charge algebra.

A second exact result concerns memory. Define endpoint average and memory jump

\[
\boxed{c:=\frac12(q_++q_-^{end}),\qquad m:=q_+^{end}-q_-^{end}}
\]

more explicitly

\[
q_i:=q(-\infty),\qquad q_f:=q(+\infty),
\]

\[
\boxed{c:=\frac{q_f+q_i}{2},\qquad m:=q_f-q_i.}
\]

Under the sheet map,

\[
\boxed{c\mapsto-c,\qquad m\mapsto+m.}
\]

On a standard endpoint/radiative splitting the Ashtekar-Streubel two-form contains a soft term proportional to

\[
\boxed{\delta c\wedge\delta m,}
\]

which is itself anti-symplectic under the above parity.

This endpoint pair is **not an extra Born-Janus gravitational pair**: both `c` and `m` are functionals/boundary data of the same ordinary radiative field `q(u)`. In particular

\[
\boxed{m=\int_{-\infty}^{+\infty}n(u)\,du.}
\]

So separating `(c,m)` is a boundary decomposition of the standard radiative phase space, not the introduction of a second bulk spin-2 copy.

Finally, adding the translation-frame pair

\[
\Omega_{ext}=\Omega_{AS}+d\tau\wedge dE
\]

and fixing `E=b` again gives

\[
\boxed{\Omega_b=\Omega_{AS}.}
\]

Thus the explicit radiative mode and the translation fixed-charge reduction commute exactly: the charge/frame pair disappears under reduction while the full radiative hard+memory fibre remains anti-symplectic.

Status:

\[
\boxed{\texttt{PASS / PROVED_HERE}}
\]

for this one-mode benchmark.

No hidden additional **bulk** gravitational pair appears. A genuine soft endpoint canonical pair can remain if both endpoint frame and memory are varied, but it is the ordinary GR radiative soft pair and must not be misclassified as a second Janus graviton.

---

## 1. External input: Ashtekar-Streubel radiative form

The radiative gravitational phase space at null infinity carries the Ashtekar-Streubel symplectic structure, schematically

\[
\Omega_{AS}(\delta_1 C,\delta_2 C)
\propto
\int_{\mathscr I}du\,d^2\Omega
\left(
\delta_1 C^{AB}\delta_2 N_{AB}
-\delta_2 C^{AB}\delta_1 N_{AB}
\right),
\]

with

\[
N_{AB}=\partial_u C_{AB}
\]

in a Bondi frame, up to convention-dependent normalization factors.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Primary reference:

- A. Ashtekar and M. Streubel, *Symplectic Geometry of Radiative Modes and Conserved Quantities at Null Infinity*, Proc. Roy. Soc. Lond. A 376 (1981) 585-607.

This note uses only the symplectic structure and does not assume that all endpoint extensions used below are part of the original minimal Ashtekar-Streubel choice of falloff/polarization.

Status: scope statement.

---

## 2. One real tensor harmonic

Choose a real normalized transverse-traceless tensor harmonic `Y_AB(x)` on the celestial sphere and truncate

\[
\boxed{C_{AB}(u,x)=q(u)Y_{AB}(x).}
\]

Then

\[
\boxed{N_{AB}(u,x)=q'(u)Y_{AB}(x).}
\]

After integrating the positive harmonic norm over the sphere, the symplectic form reduces to

\[
\boxed{
\Omega_{AS}
=\kappa_{AS}\int du\;\delta q\wedge\delta q',
\qquad \kappa_{AS}>0.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

from the `KNOWN_THEOREM` Ashtekar-Streubel form under the one-mode truncation.

The exact value of `kappa_AS` is irrelevant for all parity and DOF statements below.

---

## 3. Orientation-reversing radiative sheet map

Take

\[
\boxed{(J_{rad}q)(u)=-q(-u).}
\]

Status: current Born-Janus asymptotic reconstruction `CONJECTURE` globally; its parity is motivated by the prior Bondi/JSG flux analysis.

Differentiate:

\[
\boxed{(J_{rad}q)'(u)=+q'(-u).}
\]

Status: `PROVED_HERE`.

For tangent variations,

\[
\delta(Jq)(u)=-\delta q(-u),
\]

\[
\delta(Jq)'(u)=+\delta q'(-u).
\]

Therefore

\[
\begin{aligned}
J_{rad}^*\Omega_{AS}
&=\kappa_{AS}\int_{-\infty}^{+\infty}du\;
[-\delta q(-u)]\wedge[+\delta q'(-u)]\\
&=-\kappa_{AS}\int_{-\infty}^{+\infty}du\;
\delta q(-u)\wedge\delta q'(-u).
\end{aligned}
\]

Changing variable `v=-u` leaves the unoriented positive integration measure over the full real line unchanged after reversing the integration limits, hence

\[
\boxed{J_{rad}^*\Omega_{AS}=-\Omega_{AS}.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus the one-mode radiative sheet map is anti-symplectic on the full radiative function space on which the integral is defined.

---

## 4. Energy flux

For the same mode, the gravitational hard energy flux has the form

\[
\boxed{F_E=\kappa_E\int du\,[q'(u)]^2,\qquad \kappa_E>0}
\]

up to the standard normalization.

Status: `KNOWN_THEOREM` specialization of the Bondi news-squared energy flux.

Under the sheet map,

\[
q_-'(u)=q_+'(-u),
\]

so

\[
\begin{aligned}
F_{E,-}
&=\kappa_E\int du\,[q_+'(-u)]^2\\
&=F_{E,+}.
\end{aligned}
\]

Hence

\[
\boxed{F_{E,-}=F_{E,+}.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is the explicit one-mode realization of the previous theorem that an odd time-translation charge requires an even chronological energy flux under null-time reversal.

---

## 5. Endpoint variables

Assume finite endpoint limits

\[
\boxed{q_i:=q(-\infty),\qquad q_f:=q(+\infty).}
\]

Define

\[
\boxed{c:=\frac{q_f+q_i}{2}}
\]

and

\[
\boxed{m:=q_f-q_i.}
\]

Here `c` is an endpoint-average/frame-like zero mode and `m` is the memory jump of the chosen tensor harmonic.

Status: definitions.

Under

\[
q_-(u)=-q_+(-u),
\]

we have

\[
q_{i,-}=-q_{f,+},
\]

\[
q_{f,-}=-q_{i,+}.
\]

Therefore

\[
\boxed{c_-=-c_+,}
\]

and

\[
\boxed{m_-=+m_+.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus endpoint average is odd while chronological memory is even.

---

## 6. Memory is contained in the news

By the fundamental theorem of calculus,

\[
\boxed{m=\int_{-\infty}^{+\infty}q'(u)\,du}
\]

for the assumed endpoint regularity.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore `m` is not an independent variable beyond the radiative history once `q'` and one endpoint value are specified.

This is essential for DOF counting.

The pair `(c,m)` can appear as a canonical boundary pair after decomposing the radiative field, but it is made from the same one-mode gravitational history `q(u)`.

Status: `PROVED_HERE`.

---

## 7. Endpoint/radiative decomposition

Choose any smooth interpolation profile `s(u)` satisfying

\[
\boxed{s(-\infty)=-1,\qquad s(+\infty)=+1.}
\]

Decompose

\[
\boxed{q(u)=c+\frac m2s(u)+r(u),}
\]

with

\[
\boxed{r(\pm\infty)=0.}
\]

Status: definition of a splitting.

Then

\[
q'(u)=\frac m2s'(u)+r'(u).
\]

Substituting into `Omega_AS` gives

\[
\Omega_{AS}
=\kappa_{AS}\left[
\delta c\wedge\delta m
+\Omega_{mix}(m,r;s)
+\int du\,\delta r\wedge\delta r'
\right].
\]

The coefficient of `delta c wedge delta m` follows because

\[
\frac12\int_{-\infty}^{+\infty}s'(u)du=1.
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The exact mixed term depends on the chosen interpolation/splitting and can be removed locally by choosing a symplectic complement to the endpoint block when the endpoint block is treated as nondegenerate.

Status: prior symplectic-complement theorem / `KNOWN_THEOREM` application.

Thus locally one can use adapted coordinates with

\[
\boxed{
\Omega_{AS}
=\kappa_{AS}\delta c\wedge\delta m
+\Omega_{hard}^{adapted}.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

on a regular split patch.

This is a local canonical decomposition, not a claim of a unique global hard/soft split.

---

## 8. Symplectic sign of the endpoint/memory pair

Under the Janus parity,

\[
\boxed{c\mapsto-c,\qquad m\mapsto+m.}
\]

Therefore

\[
\delta c\wedge\delta m
\mapsto
(-\delta c)\wedge(+\delta m)
=-\delta c\wedge\delta m.
\]

Hence the endpoint/memory soft pair is anti-symplectic:

\[
\boxed{J_{soft-rad}^*\Omega_{soft-rad}=-\Omega_{soft-rad}.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is not in conflict with the previous result that the **charge/frame corner** carrying the JSG moment map is symplectic. They are different canonical structures.

---

## 9. Architectural correction: three boundary-sensitive sectors

The previous shorthand

\[
\text{hard radiative}\oplus\text{soft/corner}
\]

is too coarse.

The one-mode calculation forces at least the following distinction:

### A. Proper gauge

Quotiented/even directions.

Status: prior `PROVED_HERE`.

### B. Radiative phase space, including memory endpoint modes

\[
\boxed{\Omega_{rad}=\Omega_{hard}+\Omega_{memory}+\cdots}
\]

with

\[
\boxed{J^*\Omega_{rad}=-\Omega_{rad}.}
\]

Status: `PROVED_HERE` for the one-mode benchmark and prior hard patch.

### C. Charge/frame moment-map corner

For translation,

\[
\boxed{\Omega_{charge}=d\tau\wedge dE,}
\]

with

\[
\boxed{E\mapsto-E,\qquad \tau\mapsto-\tau,}
\]

so

\[
\boxed{J^*\Omega_{charge}=+\Omega_{charge}.}
\]

Status: prior `PROVED_HERE` in the minimal corner model.

Therefore the global sign conflict lies specifically between the **radiative AS sector** and the **Hamiltonian charge/frame corner**, not between hard radiation and all objects traditionally called “soft”.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 10. Does the memory pair add a second graviton?

No in this benchmark.

The data `(c,m)` arise from the same single function `q(u)`:

\[
c=\frac12[q(+\infty)+q(-\infty)],
\]

\[
m=q(+\infty)-q(-\infty)=\int q'du.
\]

No second field `q_2(u)` and no independent second bulk wave equation has been introduced.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

If both endpoint modes are included in the physical phase space, they form a genuine **boundary/soft canonical pair**.

Status: `PROVED_HERE` in the one-mode symplectic splitting.

But this pair is already contained in ordinary radiative GR data with the chosen enlarged endpoint boundary conditions.

Therefore:

\[
\boxed{
\texttt{REFUTED: the appearance of }\delta c\wedge\delta m\texttt{ in the Born-Janus fibre is evidence for a second bulk spin-2 pair.}
}
\]

Status: `REFUTED`.

---

## 11. Polarization/fixed-endpoint options

If the asymptotic frame variable `c` is externally fixed,

\[
\delta c=0,
\]

then the endpoint canonical term vanishes on that polarized subspace.

Status: `PROVED_HERE`.

If memory `m` is fixed instead,

\[
\delta m=0,
\]

then the same happens.

Status: `PROVED_HERE`.

Thus whether the explicit soft pair appears as a nondegenerate factor depends on the boundary polarization/allowed endpoint variations.

Status: `PROVED_HERE`.

This is a boundary-condition issue, not a bulk DOF bifurcation.

---

## 12. Add the translation charge/frame pair

Now define

\[
\boxed{
\Omega_{ext}
=\Omega_{AS}+d\tau\wedge dE.
}
\]

Status: same minimal extended corner benchmark as the previous note.

Fix

\[
\boxed{E=b.}
\]

Then

\[
dE=0
\]

on the level set, so

\[
\boxed{i_b^*\Omega_{ext}=\Omega_{AS}.}
\]

Quotienting the `tau` orbit gives

\[
\boxed{\mathcal P_b\simeq\mathcal P_{AS}}
\]

with

\[
\boxed{\Omega_b=\Omega_{AS}.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore fixed translation-charge reduction removes the charge/frame canonical pair while retaining the complete radiative hard+memory phase space.

---

## 13. Commutation of fixed-charge reduction with the Janus map

On the extended level set define

\[
\boxed{
(q(u),\tau,E=b)
\mapsto
(-q(-u),-\tau,E=-b).
}
\]

The target level is `E=-b`.

The `tau` orbit maps into the `tau` orbit.

On level-set tangent vectors,

\[
J^*i_{-b}^*\Omega_{ext}
=J_{rad}^*\Omega_{AS}
=-\Omega_{AS}
=-i_b^*\Omega_{ext}.
\]

Therefore the map descends to an anti-symplectic reduced map

\[
\boxed{J_b:\mathcal P_b\to\mathcal P_{-b}.}
\]

Status:

\[
\boxed{\texttt{PASS / PROVED_HERE}}.
\]

No extra pair is required for the descent.

---

## 14. Flux compatibility

The energy flux is

\[
F_E[q]=\kappa_E\int du\,(q')^2.
\]

Under the reduced Janus map,

\[
\boxed{F_E[Jq]=F_E[q].}
\]

Status: `PROVED_HERE`.

Thus if a plus-sheet history moves between charge fibres

\[
\boxed{b_1\to b_2=b_1-F_E,}
\]

then the reversed minus history moves

\[
\boxed{-b_2\to-b_1}
\]

with the same positive chronological flux `F_E`.

Status: `PROVED_HERE`.

This is exactly the charge-flux cocycle law of the previous abstract groupoid note.

---

## 15. Memory versus energy

For the one-mode history,

\[
\boxed{m=\int du\,q'}
\]

is linear in the news, whereas

\[
\boxed{F_E\propto\int du\,(q')^2}
\]

is quadratic.

Status: `PROVED_HERE` / standard flux structure.

Therefore no algebraic equality

\[
E\equiv E(m)
\]

is implied by the one-mode radiative symplectic structure alone.

Status: `PROVED_HERE`.

This further supports the distinction between:

- radiative memory soft data in the anti-symplectic fibre;
- translation charge/frame data in the symplectic moment-map corner.

---

## 16. Current verdict

The explicit one-mode calculation passes all targeted checks:

\[
\boxed{
\begin{array}{ll}
\text{radiative symplectic form} & \text{anti-symplectic under }q(u)\mapsto-q(-u),\\
\text{positive hard energy flux} & \text{even},\\
\text{endpoint average }c & \text{odd},\\
\text{memory }m & \text{even},\\
\text{endpoint/memory pair} & \text{anti-symplectic},\\
\text{translation charge/frame pair} & \text{symplectic},\\
\text{fixed-charge reduction} & \text{removes only }(\tau,E),\\
\text{reduced radiative fibre} & \text{anti-symplectic, no new bulk pair}.
\end{array}
}
\]

Status:

\[
\boxed{\texttt{PASS / PROVED_HERE}}.
\]

The strongest correction is terminological and architectural:

\[
\boxed{
\text{radiative soft/memory}\neq\text{moment-map charge/frame corner}.
}
\]

The former belongs naturally to the anti-symplectic radiative fibre; the latter is the symplectic block that must be reduced/fibered over.

---

## 17. Next decisive test

The next useful step is not yet full BMS. It is a **single supertranslation harmonic** extension:

1. retain the radiative tensor mode `(c,m,r)`;
2. include one supertranslation charge `Q_f` and its frame coordinate `T_f`;
3. impose the linearized/leading Wald-Zoupas soft+hard balance law for that same harmonic;
4. test whether `Q_f` can remain odd and `(T_f,Q_f)` symplectic while the memory variable `m` is even and belongs to the anti-symplectic radiative fibre;
5. determine whether the balance law identifies `m` with part of `Q_f` strongly enough to destroy the base/fibre splitting.

That is now the sharpest place where the distinction established here could fail.