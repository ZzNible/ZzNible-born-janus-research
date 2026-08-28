# Normal-orientation character and chi-universal FP cancellation

Date: 2026-08-28

## 1. Purpose

Before computing the Route-A hard scalar bracket, one sign ambiguity has to be removed.

The project simultaneously requires:

1. one parent Diff/HDA;
2. opposite proper-future time orientations for the two Janus sheets;
3. positive matter energy with respect to each sheet's **own** future;
4. an oriented parent four-momentum with `P_-^0=-P_+^0`;
5. an odd physical gravitational readout on the horizontal tangent, producing the linear source difference.

A common source of sign errors is to use the same symbol `N` both for the parent normal descriptor and for the lapse measured relative to each sheet's own future normal. These are not the same convention on an antichronous sheet.

This note introduces an explicit normal-orientation character `chi_sigma`, proves that the normal sign flip is fully compatible with the HDA, and then reruns the `G3` cross-Hessian/complete-observable cancellation with arbitrary `chi`. The cancellation survives exactly.

The result preserves the previous cross-Hessian PASS while correcting its convention-dependent matter combination.

## 2. Proper-future normals and parent normal descriptors

Let `n_+` and `n_-` be unit normals chosen future-directed in the **proper future** of their respective sheets. For the antichronous deck/PT relation, the natural normal map is

\[
\boxed{
\tau_*n_+=-n_-.
}
\]

Status: `CONJECTURE` as the chosen Born-Janus global orientation convention; it is the canonical geometric realization of the already-used opposite proper-time orientation.

Let a plus-sheet deformation vector be

\[
\xi=Nn_++v^ie_i^+.
\]

Assume at the symmetric background that the spatial frame is deck transported without an additional spatial sign,

\[
\tau_*e_i^+=e_i^-.
\]

Then

\[
\tau_*\xi=(-N)n_-+v^ie_i^-.
\]

Hence the same geometric deformation has proper-future descriptors

\[
\boxed{
(N_-,v_-)=(-N,v)
}
\]

on the minus sheet.

Status: `PROVED_HERE` from the stated normal-orientation convention.

Introduce

\[
\boxed{
\chi_+=+1,\qquad \chi_-=-1,
}
\]

so at the symmetric background

\[
\Phi_\sigma(N,v)=(\chi_\sigma N,v).
\]

## 3. The normal sign flip is an HDA algebroid isomorphism

For one spatial metric `q`, write the hypersurface-deformation bracket schematically as

\[
[(N,v),(M,w)]_q
=
\left(
 v[M]-w[N],
 [v,w]+q^\sharp(NdM-MdN)
\right).
\]

Status: `KNOWN_THEOREM` up to the global sign convention for the HDA.

Define

\[
J_\chi(N,v)=(\chi N,v),\qquad \chi^2=1.
\]

Then

\[
\begin{aligned}
[J_\chi(N,v),J_\chi(M,w)]_q^{normal}
&=v[\chi M]-w[\chi N]\\
&=\chi(v[M]-w[N]),
\end{aligned}
\]

while the spatial component is

\[
\begin{aligned}
&[v,w]+q^\sharp\big((\chi N)d(\chi M)-(\chi M)d(\chi N)\big)\\
&=[v,w]+q^\sharp(NdM-MdN).
\end{aligned}
\]

Therefore

\[
\boxed{
[J_\chi u,J_\chi v]_q
=J_\chi[u,v]_q.
}
\]

Status: `PROVED_HERE`.

Thus flipping the sign of the **normal descriptor only** is not the forbidden internal map `xi -> -xi`. It is an isomorphism between two HDA descriptions using oppositely oriented unit normals.

This corrects a possible conceptual confusion with the earlier no-go for assigning an internal opposite Diff charge to the entire vector field.

## 4. Nonlinear branch metrics: the chi sign does not alter the structure-function mismatch

When `q_+ != q_-`, the two sheet HDA spatial structure functions differ. The project already introduced a state-dependent pull-over/frame correction to repair this mismatch.

The scalar-scalar structure term on sheet `sigma` contains

\[
q_\sigma^\sharp
\left((\chi_\sigma N)d(\chi_\sigma M)
-(\chi_\sigma M)d(\chi_\sigma N)\right).
\]

Since `chi_sigma^2=1`, this is exactly

\[
\boxed{
q_\sigma^\sharp(NdM-MdN).
}
\]

Status: `PROVED_HERE`.

Therefore the previously derived state-dependent shift/frame correction, schematically

\[
B_N^i
=N(q_-^{ij}-q_+^{ij})\partial_jT,
\]

is unaffected at this level by the proper-future normal sign. The sign convention and the branch structure-function correction are separate issues.

## 5. Proper-future positive energy versus parent oriented energy

Let `H_-^{pf}[N_-]` be the standard minus-sector matter Hamiltonian smeared with the lapse measured relative to the minus sheet's own future normal. For positive `N_->0`, this is the ordinary positive proper-future energy generator.

The same parent geometric normal deformation with plus descriptor `N` has

\[
N_-=-N.
\]

By linearity in the lapse,

\[
\boxed{
H_-^{pf}[N_-]
=H_-^{pf}[-N]
=-H_-^{pf}[N].
}
\]

Status: `PROVED_HERE`.

Thus a negative **parent-oriented** minus energy does not require a negative proper-future matter Hamiltonian. It is the same positive matter system evaluated on the opposite normal orientation.

This gives a clean classical interpretation of the JSG-like oriented charge sign

\[
P_-^0=-P_+^0
\]

without a wrong-sign KG kinetic term.

The relation to the published JSG charge grading is `SOURCE_JANUS`; the canonical normal-orientation realization used here is `CONJECTURE` as a completion choice.

## 6. Do not confuse normal orientation with the physical horizontal readout sign

The orientation character `chi_-=-1` acts on the **descriptor coordinates of a geometric normal vector**.

The physical Janus tangent acts instead on the horizontal physical gravitational readout:

\[
\boxed{
D_Hg_-=-D_Hg_+.
}
\]

Status: prior `PROVED_HERE` as the required linear readout grading on the chosen horizontal block.

On vertical gauge directions the two readouts remain equivariant under the same parent Diff:

\[
\boxed{
D_Vg_-=D_Vg_+.
}
\]

Status: prior `PROVED_HERE`.

There is no contradiction. `chi` changes the basis coefficient of the same spacetime vector when the sheet normal orientation is reversed; it is **not** the tangent grading operator `Gamma=2P_V-I`.

This distinction is essential for all subsequent scalar-constraint sign bookkeeping.

## 7. Scalar generator with an explicit orientation character

For the isolated hard TT x matter calculation, write the parent matter scalar contribution in a convention-neutral form

\[
\boxed{
C_m[N]
=H_+[N;Q_+]+\chi H_-[N;Q_-],
}
\]

where

\[
\chi=\pm1.
\]

`chi=-1` corresponds to using the minus **proper-future** Hamiltonian with the parent plus-sheet normal descriptor. `chi=+1` corresponds to a folded convention in which the minus Hamiltonian has already been defined relative to the deck-pushed/past-directed normal.

These are two descriptions of the same orientation bookkeeping if used consistently.

Status: `PROVED_HERE` as a convention translation.

The reduced readouts are

\[
Q_+=q+K_2,
\qquad
Q_-=-q+K_2,
\qquad
K_2=\frac{\delta G_3}{\delta p}.
\]

Let

\[
\Pi_\sigma=\frac{\delta H_\sigma}{\delta Q_\sigma}.
\]

## 8. Chi-dependent naive cross-Hessian residue

At leading nontrivial order,

\[
\{Q_+(x),Q_-(y)\}
=2G_{3,pp}(x,y).
\]

Status: prior `PROVED_HERE`.

Define

\[
X[N,M]
=\iint [N(x)M(y)-M(x)N(y)]
\Pi_+(x)G_{3,pp}(x,y)\Pi_-(y).
\]

The gravitational mutual-matter bracket now gives

\[
\boxed{
\mathcal R_0^{(\chi)}[N,M]
=2\chi X[N,M].
}
\]

Status: `PROVED_HERE`.

Thus the sign of the raw residue depends on the orientation convention, as it must.

## 9. Chi-dependent complete-observable correction

The parent matter scalar derivative with respect to the odd canonical coordinate is

\[
\frac{\delta C_m[N]}{\delta q}
=N(\Pi_+-\chi\Pi_-)
\]

at the displayed order.

Therefore

\[
\boxed{
\{K_2,C_m[N]\}
=-G_{3,pp}N(\Pi_+-\chi\Pi_-)
}
\]

in the project Poisson-sign convention.

Status: `PROVED_HERE`.

For a normalized clock `T`, the standard first complete-observable/gauge-unfixing lift gives

\[
\boxed{
\Delta_TK_2
=T\,G_{3,pp}(\Pi_+-\chi\Pi_-).
}
\]

Status: `PROVED_HERE`.

This shows explicitly that the previously written combination `Pi_+-Pi_-` is **convention-dependent**. In the proper-future convention `chi=-1`, the combination is instead

\[
\boxed{
\Pi_++\Pi_-.
}
\]

The physical result below is convention-independent.

## 10. Induced scalar correction and exact chi-universal cancellation

The variation of the two matter Hamiltonians with respect to the common readout correction is

\[
(\Pi_++\chi\Pi_-)\Delta_TK_2.
\]

Using the symmetry of the Hessian,

\[
G_{3,pp}(x,y)=G_{3,pp}^T(y,x),
\]

the cross-sector part becomes

\[
\boxed{
\Delta C_\times^{(\chi)}[M]
=\chi\iint
[T(x)M(y)-M(x)T(y)]
\Pi_+(x)G_{3,pp}(x,y)\Pi_-(y).
}
\]

Status: `PROVED_HERE`.

On the normalized clock slice,

\[
\{C_G[N],T(x)\}=-N(x),
\]

so after antisymmetrization in `N,M`,

\[
\boxed{
\mathcal R_{ext}^{(\chi)}[N,M]
=-2\chi X[N,M].
}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\mathcal R_0^{(\chi)}
+\mathcal R_{ext}^{(\chi)}
=0
}
\]

for either `chi=+1` or `chi=-1`.

Status: `PROVED_HERE`.

The leading nonzero-mode `G3` cross-Hessian cancellation is therefore **orientation-convention invariant**.

## 11. Self-sector terms remain zero for either chi

The self-sector kernels are proportional to

\[
\Pi_+(x)G_{3,pp}(x,y)\Pi_+(y)
\]

and

\[
\Pi_-(x)G_{3,pp}(x,y)\Pi_-(y).
\]

They are symmetric under exchange of the two spacetime arguments, while the scalar-bracket smearing kernel is antisymmetric.

The minus self coefficient contains `chi^2=1`, so the orientation character drops out.

Hence

\[
\boxed{
\mathcal R_{++}=\mathcal R_{--}=0
}
\]

for either orientation convention.

Status: `PROVED_HERE`.

## 12. Consequence for the earlier claims

The following earlier physical statements survive unchanged:

- the naive reduced `G3` cross-Hessian term is nonzero;
- strict additive gauge-slice insertion fails;
- standard clock/complete-observable completion cancels the leading cross term;
- no new canonical pair is required;
- self-sector terms do not create a same-order anomaly.

However any formula that writes specifically

\[
\Delta_TK_2\propto G_{pp}(\Pi_+-\Pi_-)
\]

without declaring the normal-orientation convention is too narrow.

The convention-neutral formula is

\[
\boxed{
\Delta_TK_2
=T G_{pp}(\Pi_+-\chi\Pi_-).
}
\]

Status: `PROVED_HERE`.

No previous PASS needs to be withdrawn; the formulas should be normalized during the next ledger/status sync.

## 13. New scalar-constraint convention for Route A

For the next hard Route-A bracket calculation, use the proper-future convention because it keeps matter positivity transparent:

\[
\boxed{
\chi_+=+1,\qquad \chi_-=-1.
}
\]

Then

\[
\boxed{
C_m[N]
=H_+[N]-H_-[N]
}
\]

where each `H_sigma[N]` is positive for positive lapse relative to that sector's own future.

The opposite sign is **not** a wrong-sign matter Hamiltonian; it is the pullback of the parent normal deformation into the oppositely oriented minus normal frame.

The physical metric readout remains odd horizontally and gauge-even vertically.

This is the cleanest sign convention for comparing the scalar moment map to the JSG `P odd / J even` orientation grading.

Status: `CONJECTURE` as the preferred completion convention; HDA compatibility and the chi-universal cancellation are `PROVED_HERE`.

## 14. Immediate next falsifier

With the orientation ambiguity removed, the next Route-A test can finally be stated without hidden signs:

\[
\boxed{
C_{BJ}[N]
=C_G[N]
+H_+[N;Q_+]
-H_-[N;Q_-]
+C_{FP}[N]
+C_{pull}[N]
+\cdots
}
\]

in the proper-future convention.

The next calculation must test the first hard compact-support order **beyond** the already-cancelled `G_{pp}` term, where new contributions can come from

- the `O(G_3^2)` mutual readout bracket;
- the q-dependence `G_{3,pq}`;
- second-order FP/descriptor terms;
- the scalar/longitudinal reconstruction;
- the canonical-vs-geometric distinction if Route B is tested.

A residual physical term at that order would be a substantially stronger no-go than the leading cross-Hessian obstruction, which is now known to cancel independently of orientation convention.
