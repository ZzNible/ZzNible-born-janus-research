# Graded Born full-observable embedding: local rescue of the scalar selector

**Date:** 2026-09-12

## Executive result

The coupled-scalar Kähler no-go does not kill the Born selector route. It only kills a **single positive** flow-invariant complex structure on a phase space that contains both elliptic radiation and hyperbolic dust modes.

Two structural observations reopen a narrower route.

First, positivity is not required for the second-fundamental-form selector. A pseudo-Riemannian/para-Born pairing gives a unique tangent/normal splitting whenever its restriction to the physical tangent space is nondegenerate.

Second, the kernel problem of the metric-only immersion can be removed without identifying the two matter sectors: the relevant map may be the full physical observable embedding

\[
\mathscr O_\sigma:z_{red}\mapsto\bigl(g_\sigma[z],\psi_+,\psi_-\bigr),
\]

with identity on the already-independent matter coordinates. Pure matter tangents then remain visible to `D O_sigma` even when `Dg_sigma` annihilates them.

Combining the radiation complex block with the dust para-complex block gives a nondegenerate graded pairing on the primitive gapped scalar asymptotic. Hence there is **no local linear-algebraic obstruction** to applying the normal-graph selector to the full coupled observable embedding there.

This is a conditional local rescue, not yet a derivation of the healthy scalar jet.## 1. Indefinite orthogonal splitting theorem

Let `(W,G)` be a finite-dimensional real vector space with nondegenerate symmetric bilinear form, not assumed positive. Let `T subset W` be a subspace such that the restricted form `G|_T` is nondegenerate.

Then

\[
\boxed{W=T\oplus T^{\perp_G}.}
\]

Indeed `T cap T^perp={0}` by nondegeneracy of `G|_T`, and dimension counting gives the direct sum.

Status: `KNOWN_THEOREM` / elementary pseudo-Riemannian linear algebra.

Therefore the isometric-immersion argument of the Born-metric normal-graph theorem does not fundamentally require a positive Hilbert metric. It requires a **nondegenerate induced tangent metric**.

Status: `PROVED_HERE` as the scope sharpening.## 2. Dust para-metric is nondegenerate on the full canonical dust plane

For the hyperbolic dust pair, the previous note gives

\[
K_h=\mathrm{diag}(1,-1),
\qquad
\eta_h(u,v)=\Omega(u,K_hv).
\]

In Darboux coordinates its matrix is, up to an overall sign,

\[
\eta_h=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\]

with determinant `-1`.

Thus the full two-dimensional dust canonical plane is nondegenerate even though its individual stable and unstable eigenlines are null.

Status: `PROVED_HERE`.

This distinction matters: null eigendirections do not by themselves destroy the orthogonal splitting if the physically relevant tangent block contains the complete canonical pair.## 3. Full observable embedding removes the metric-kernel blind spot

The previous TT-only selector used the gravitational metric readout differential

\[
L=Dg_\sigma.
\]

A pure matter tangent can lie in `ker L`, so metric immersion alone cannot constrain its matter-dressed nonlinear response.

Instead consider the source-target observable map on the reduced product phase space

\[
\boxed{\mathscr O_\sigma(z)=\bigl(g_\sigma[z],\psi_+,\psi_-\bigr).}
\]

The matter entries are **not** identified across sheets; they are simply carried as the two independent coordinates already present in the theory.

For a pure matter tangent `u_m`,

\[
D\mathscr O_\sigma(u_m)=\bigl(Dg_\sigma(u_m),u_{m,+},u_{m,-}\bigr).
\]

Even if `Dg_sigma(u_m)=0`, the identity matter components make the full differential injective on that direction.

Status: `PROVED_HERE` as a kinematic statement about the product observable map.## 4. Primitive graded scalar pairing

On the healthy primitive scalar asymptotic, the reduced physical block splits into an elliptic radiation pair and a hyperbolic dust pair.

Let

\[
G_{rad}(u,v)=\Omega_{rad}(u,J_{rad}v)
\]

be the positive oscillator metric, and let

\[
\eta_{dust}(u,v)=\Omega_{dust}(u,K_{dust}v)
\]

be the neutral para-metric.

Define the graded direct-sum pairing

\[
\boxed{G_{gr}=G_{rad}\oplus\eta_{dust}.}
\]

It is symmetric and nondegenerate. Its restriction to the complete radiation+dust canonical tangent block is nondegenerate.

Status: `PROVED_HERE` on the primitive asymptotic block.

Thus indefinite signature is not by itself an obstruction to a local normal/tangent decomposition.## 5. Conditional scalar-selector theorem on the primitive block

Equip the ambient observable space of `(g,psi_+,psi_-)` with a nondegenerate product/graded pairing whose pullback by `O_sigma` equals the reduced graded pairing through first nonlinear order.

Then the same differentiated-isometry theorem used in the gravitational Born-metric note applies to the **full** observable Hessian. Its common covariant second derivative is orthogonal to the full tangent image.

If, in addition,

1. the tangent image is nondegenerate for the ambient graded pairing;
2. the resulting normal complement agrees with the normal used by the scalar constraint/Dirac solve;
3. the matter identity coordinates introduce no extra readout dynamics;

then the residual tangential quadratic modulus is eliminated on the primitive scalar block and the metric component of the second fundamental form is fixed by the constraint-normal solve.

Status: `PROVED_HERE` as a conditional pseudo-Riemannian immersion theorem.

Crucially, this does **not** identify `psi_+` with `psi_-`; sector independence is preserved.## 6. What remains genuinely open

The theorem above is structural, not yet coefficient-complete. The ambient graded pairing has not been derived from the one-Holst + two-matter action, and the equality between its orthogonal normal and the Dirac/constraint normal has not been checked on the explicit `mu>3/2` scalar matrices.

Moreover the spectral dust polarization becomes nonselective at the Dollard/free asymptotic. A global completion therefore still needs a boundary/scattering prescription or another source-target principle to transport the graded pairing through the gap closure without inserting arbitrary data.

The decisive next calculation is now explicit:

\[
\boxed{P_N^{G_{gr}}\mathcal B_2\stackrel{?}{=}-A^\dagger(AA^\dagger)^{-1}J_2}
\]

on the stored reduced dust+radiation scalar benchmark, with the adjoints and projectors computed from the actual quadratic action rather than chosen by hand.

If this equality fixes an effective scalar jet in the healthy region independently of `mu`, the Born selector route gains predictive content. If it leaves a continuous modulus, the route is refuted as a selector even though it remains a valid kinematic organization.

---

## Status summary

- `KNOWN_THEOREM`: a nondegenerate pseudo-Riemannian restriction on a tangent subspace gives a direct tangent/orthogonal-normal splitting.
- `PROVED_HERE`: the complete dust canonical plane is nondegenerate for its natural para-metric despite null stable/unstable eigenlines.
- `PROVED_HERE`: extending the observable embedding by identity on the two independent matter sectors removes the pure-matter kernel of the metric-only differential without identifying the sectors.
- `PROVED_HERE`: the primitive radiation complex metric plus dust para-metric gives a nondegenerate graded pairing on the complete scalar canonical block.
- `PROVED_HERE`: conditionally, an isometric full-observable embedding for this pairing selects a unique normal second fundamental form whenever the graded tangent restriction and constraint-normal complement are nondegenerate and coincide.
- `CONJECTURE`: the actual one-Holst + matter quadratic action and source-target geometry provide exactly this ambient graded pairing and select the healthy scalar jet.
- `OPEN`: coefficient-complete comparison with the stored scalar matrices and global transport through the Dollard/gap-closing regime.