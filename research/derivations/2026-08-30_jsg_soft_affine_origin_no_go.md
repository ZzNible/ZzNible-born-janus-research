# JSG/BMS soft affine-origin no-go

**Date:** 2026-08-30

This pass attacks the remaining DC/soft/boundary selection problem after the hard 2PM readout, cross-time transport and dynamic soldering have been fixed to the extent currently possible.

The result is a sharp global underdetermination theorem: **PT/JSG grading + standard BMS equivariance + memory + standard antipodal scattering matching do not uniquely determine the soft part of the Janus sheet map.** Even after imposing an involution, an infinite-dimensional affine freedom remains in the supertranslation Goldstone origin.

This is not a no-go against the one-phase-space bulk construction. It is a no-go against completing it with no additional global boundary selection datum.

All status labels follow the project convention.

---

## 1. External and project input

Use the physical BMS phase spaces of He-Lysov-Mitra-Strominger (HLMS), arXiv:1401.7026, in which the boundary Goldstone modes are part of the physical soft phase space.

At future null infinity, suppressing the fixed angular tracefree-Hessian operator, the supertranslation Goldstone scalar transforms schematically as

\[
\boxed{\delta_f C=-2f.}
\]

At past null infinity,

\[
\boxed{\delta_g D=+2g.}
\]

**Status:** `KNOWN_THEOREM` in the HLMS phase-space conventions.

For the PT/deck readout, the previously derived parameter automorphism is

\[
\boxed{g=\alpha_{PT}f=-\mathcal A^*f,}
\]

where `A` is the antipodal map on `S^2`.

**Status:** `PROVED_HERE` in the earlier BMS pass.

The same earlier pass proved that BMS equivariance fixes the **linear** Goldstone parity to be even:

\[
D_{\rm lin}=+\mathcal A^*C.
\]

**Status:** prior `PROVED_HERE`.

---

## 2. Soft phase space is affine, not canonically based

The Goldstone field labels the degenerate family of supertranslation vacua. Supertranslations act by translation on `C`, so the vacuum sector is naturally an affine space/torsor for the nontrivial supertranslations rather than a vector space with a physically preferred zero supplied by the BMS symmetry itself.

**Status:** `KNOWN_THEOREM` / standard spontaneous-BMS-breaking interpretation of the soft vacuum sector.

Therefore fixing the derivative/linear part of a sheet map does not automatically fix its affine origin.

---

## 3. General PT/BMS-equivariant affine soft map

Consider

\[
\boxed{R_b(C)=\mathcal A^*C+b,}
\]

where `b(\Omega)` is independent of the state `C`.

Apply a plus supertranslation:

\[
R_b(C-2f)
=\mathcal A^*C+b-2\mathcal A^*f.
\]

The corresponding minus transformation has parameter

\[
g=-\mathcal A^*f
\]

and therefore

\[
\delta_gD=+2g=-2\mathcal A^*f.
\]

Hence

\[
\boxed{
R_b(C+\delta_f C)
=R_b(C)+\delta_{\alpha_{PT}f}D
}
\]

for **every** `b`.

Thus BMS equivariance fixes the linear part `A^*` but is completely blind to an affine offset.

**Status:** `PROVED_HERE`.

---

## 4. Imposing the strongest same-law Z2 condition still leaves infinitely many offsets

Suppose the same affine law is used from future to past and back. Then

\[
R_b^2(C)
=\mathcal A^*(\mathcal A^*C+b)+b
=C+\mathcal A^*b+b.
\]

The involution condition is therefore

\[
\boxed{(I+\mathcal A^*)b=0.}
\]

**Status:** `PROVED_HERE`.

Expand on spherical harmonics:

\[
\mathcal A^*Y_{\ell m}=(-1)^\ell Y_{\ell m}.
\]

Then the condition says exactly that `b` is antipodally odd:

\[
\boxed{b_{\ell m}=0\quad\text{for even }\ell,}
\]

while odd `ell` modes remain free.

The scalar-to-shear operator annihilates the ordinary `ell=0,1` kernel. After quotienting/fixing those translation-kernel modes, all odd

\[
\boxed{\ell=3,5,7,\ldots}
\]

remain.

Therefore even the strongest simple Z2 condition leaves an **infinite-dimensional family** of PT/BMS-equivariant soft sheet maps.

**Status:** `PROVED_HERE`.

If distinct affine offsets are allowed in the forward and reverse maps, the freedom is at least as large. Hence the result is not an artifact of an unnecessarily weak involution condition.

---

## 5. Memory cannot fix the affine origin

Let `C_i,C_f` be early and late soft-vacuum representatives. A common affine shift gives

\[
C_i\mapsto C_i+b,
\qquad
C_f\mapsto C_f+b.
\]

The displacement-memory difference is unchanged:

\[
\boxed{
\Delta C=(C_f-C_i)
\mapsto
(C_f+b)-(C_i+b)=\Delta C.
}
\]

**Status:** `PROVED_HERE`.

Equivalently, the integrated news/HLMS soft memory is insensitive to the absolute Goldstone origin. Therefore Bondi news, flux and leading displacement memory cannot select `b`.

**Status:** `PROVED_HERE` under the standard soft decomposition.

This explains why the previous common/DC reconstruction problem could be fixed dynamically in its differences while leaving an absolute boundary origin undetermined.

---

## 6. Standard diagonal BMS matching does not select an absolute soft origin

Under the usual asymptotically-flat matching assumptions, GR possesses a nontrivial diagonal BMS symmetry relating past and future null infinity via antipodal matching. The corresponding Ward identity is the standard BMS/soft-graviton scattering symmetry.

**Status:** `KNOWN_THEOREM` (Strominger; HLMS, under their stated asymptotic assumptions).

A diagonal common supertranslation of matched in/out data produces another matched pair. Therefore the matching relation is covariant under the diagonal BMS group rather than selecting one preferred supertranslation vacuum.

**Status:** `PROVED_HERE` as an immediate consequence of the matched symmetry action.

Hence

\[
\boxed{
\text{standard antipodal BMS matching does not fix the affine origin }b.
}
\]

It relates the two boundary frames; it does not choose an absolute frame from the BMS orbit.

---

## 7. Finite-dimensional JSG grading cannot select the infinite-dimensional soft origin

The Janus Symplectic Group source fixes, for PT, the finite Poincare/coadjoint grading

\[
\boxed{P^\mu\mapsto-P^\mu,\qquad J^{\mu\nu}\mapsto+J^{\mu\nu}.}
\]

**Status:** `SOURCE_JANUS`.

This is a condition on the finite-dimensional JSG/Poincare charge block. It does not define an action on the full BMS Goldstone orbit.

A direct counterexample is supplied by the family of supertranslated Minkowski vacua. They have zero radiative news and are physically distinct soft-vacuum representatives in the extended BMS phase space, while their vanishing Poincare charges satisfy the same JSG conditions trivially.

Therefore infinitely many soft representatives are indistinguishable by the JSG charge grading alone.

\[
\boxed{
\text{JSG }(P\text{ odd},J\text{ even})\text{ does not determine }b.
}
\]

**Status:** `PROVED_HERE` as an underdetermination theorem, using the `SOURCE_JANUS` grading as input.

This claim does not assert that JSG should contain BMS; it says precisely the opposite: the published finite-dimensional JSG data are insufficient to select the missing BMS-soft origin.

---

## 8. Born/inverse-soldering bulk algebra does not supply the missing soft zero either

The current bulk relation

\[
\boxed{g_-=s^Tg_+^{-1}s}
\]

and the dynamic soldering correction

\[
\sigma=c-\frac12h^2
\]

constrain the local/hard relation once the readout and its boundary conditions are fixed.

They contain no independent prescription selecting one element of the asymptotic supertranslation-vacuum orbit. A common change of asymptotic BMS frame changes the soft representative while leaving the local Born algebraic compatibility relation well-defined in the transformed frame.

Hence the local Born/inverse-soldering equations alone cannot choose the affine soft origin.

**Status:** `PROVED_HERE` under the standard asymptotically-flat separation between local bulk equations and physical large-BMS boundary data.

A genuinely global Born/deck topology may supply extra information, but that is an additional construction, not a consequence of the local inverse-soldering identity.

---

## 9. Soft-selection no-go

Combine Sections 3--8. The following proposed completion is insufficient:

\[
\boxed{
\text{finite JSG grading}
+\text{PT/BMS equivariance}
+\text{standard antipodal BMS matching}
+\text{news/flux/memory}
+\text{no extra boundary selection datum}
}
\]

because it admits the infinite family

\[
\boxed{R_b(C)=\mathcal A^*C+b,\qquad (I+\mathcal A^*)b=0,}
\]

including all odd `ell>=3` offsets after the trivial translation kernel is removed.

Therefore this class does **not** uniquely determine the soft Janus sheet map.

**Status:** `REFUTED` as a unique/predictive completion.

This is a global-selection no-go, not a local-propagating-DOF no-go.

---

## 10. Minimal ways to close the ambiguity

### Option A — Fix a soft BMS frame/vacuum representative

Choose a boundary condition such as a designated Goldstone origin `C_*=0` in a specified asymptotic frame. Then the affine offset is fixed and the hard/readout reconstruction can proceed relative to that choice.

This adds no local bulk canonical pair.

**Status:** `PROVED_HERE` as a mathematically sufficient selection of the affine origin.

But it is an **extra global boundary condition**, not derived from Janus/JSG/Born so far.

**Status:** `PROVED_HERE`.

### Option B — Boundary/edge structure

Introduce a nonpropagating or boundary dynamical structure whose equations select a preferred origin or a preferred relation between the two soft vacua.

**Status:** `CONJECTURE`.

The previous hard/soft Poisson-sign mismatch constrains such an edge strongly; it cannot simply be an invisible canonical repair on the minimal HLMS phase space.

### Option C — Global deck/topological selection

A two-ended Janus/Born geometry might identify a canonical midpoint/cut or fixed boundary section and thereby select the soft origin globally.

**Status:** `CONJECTURE`.

This is the most attractive route if it can be derived from the actual deck/soldering topology rather than stipulated.

---

## 11. Do not quotient the soft sector away without changing the theory

One could formally eliminate the ambiguity by declaring all supertranslation Goldstone vacua pure gauge. But in the standard asymptotically-flat BMS framework used here, the soft boundary modes are physical Goldstone/edge data and their Ward identities encode the soft theorem/memory sector.

**Status:** `KNOWN_THEOREM` in the HLMS-type extended phase-space framework.

Therefore simply quotienting the soft sector is not an innocuous gauge choice if the completion claims compatibility with standard BMS/memory physics. It would define a different asymptotic theory and must be stated as such.

---

## 12. Strategic consequence

The project has now separated two qualitatively different problems:

### Hard/local sector

At hard/nonzero modes through 2PM, the current assumptions largely determine:

- odd physical 1PM tangent;
- York scalar/longitudinal common response;
- forced TT common response;
- cross-time transport;
- dynamic symmetric soldering.

No new local graviton pair has been required.

### Soft/global sector

The absolute BMS Goldstone origin remains genuinely underdetermined by:

- vacuum GR dynamics;
- finite JSG charge grading;
- standard BMS equivariance/matching;
- memory/flux;
- local Born inverse-soldering.

Thus the next frontier is no longer another perturbative bulk coefficient. It is a **global boundary selection principle**.

The cleanest falsifiable question is now:

\[
\boxed{
\text{Does the global two-sheet/deck/Born geometry canonically select a BMS soft origin?}
}
\]

If yes, the remaining soft ambiguity can be removed without a new local DOF. If not, any predictive completion must carry an extra global boundary datum/superselection choice.