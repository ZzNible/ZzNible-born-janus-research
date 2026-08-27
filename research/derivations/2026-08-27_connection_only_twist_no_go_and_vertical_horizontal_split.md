# Connection-only fiber twist no-go and the vertical/horizontal 2PM split

Date: 2026-08-27

## 1. Purpose

The previous pass identified a functional/field-space connection as a natural realization of the tangent grading

\[
\Gamma=+1\ \text{on gauge directions},
\qquad
\Gamma=-1\ \text{on physical directions}.
\]

That identification is correct at tangent level, but one tempting extrapolation must now be rejected:

> field-space connection curvature/holonomy by itself generates the full nonlinear common Born-Janus metric, including the forced physical TT common sector.

This note proves that this is false. A gauge connection can determine the **vertical/gauge** completion of the two readouts, but a genuine horizontal/physical common correction is independent dynamical data reconstructed from the same parent phase space.

This sharpens the architecture into

\[
\boxed{
\text{gauge connection/frame completion}
+\text{horizontal dynamical common reconstruction}.
}
\]

The second term is not a second graviton because it carries no independent homogeneous canonical pair.

## 2. Primary external geometry

Henrique Gomes and Aldo Riello, *The Observer's Ghost: a field-space connection-form and its application to gauge theories and general relativity*, JHEP 05 (2017) 017, arXiv:1608.08226, provides the functional-connection geometry used here.

For a functional connection `varpi`, horizontal vectors satisfy

\[
\varpi(X_H)=0,
\]

and the vertical component of the bracket of horizontal vectors is controlled by the functional curvature

\[
\mathfrak F=\delta\varpi+\frac12[\varpi,\varpi].
\]

Status: `KNOWN_THEOREM`.

The paper explicitly allows nonzero functional curvature as the generic global case.

## 3. Projector derivative theorem

Let

\[
P_H^2=P_H,
\qquad
P_V=I-P_H,
\]

and define

\[
\Gamma=P_V-P_H=I-2P_H.
\]

Differentiate the projector identity in an arbitrary field-space direction `u`:

\[
(D_uP_H)P_H+P_H(D_uP_H)=D_uP_H.
\]

Multiplying on both sides by `P_H` gives

\[
\boxed{P_H(D_uP_H)P_H=0.}
\]

Similarly,

\[
\boxed{P_V(D_uP_H)P_V=0.}
\]

Therefore the first variation of a projector is block-off-diagonal:

\[
\boxed{
D_uP_H
=P_V(D_uP_H)P_H
+P_H(D_uP_H)P_V.
}
\]

Status: `PROVED_HERE`.

Since

\[
D_u\Gamma=-2D_uP_H,
\]

one also has

\[
\boxed{
P_H(D_u\Gamma)P_H=0,
\qquad
P_V(D_u\Gamma)P_V=0.
}
\]

Status: `PROVED_HERE`.

Thus the first field dependence of the grading only mixes the vertical and horizontal subspaces; it cannot map horizontal to horizontal or vertical to vertical.

## 4. Consequence for a radial finite reflection

Take a background `z=0` and a purely horizontal tangent `h`,

\[
P_H(0)h=h,
\qquad
\Gamma_0h=-h.
\]

Suppose one tries to generate the minus sheet solely by integrating the pointwise grading along the radial field-space path

\[
z(s)=s h.
\]

Define the path-generated reflection by

\[
\frac{dJ(s)}{ds}=\Gamma_{z(s)}h,
\qquad J(0)=0.
\]

Expansion gives

\[
J(\epsilon h)
=-\epsilon h
+\frac{\epsilon^2}{2}(D_h\Gamma)_0h
+O(\epsilon^3).
\]

Status: `PROVED_HERE`.

By Section 3,

\[
\boxed{
(D_h\Gamma)_0h\in V_0.
}
\]

Hence the quadratic common part

\[
C^{(2)}_{conn}
\propto
h+J(h)
\]

is purely vertical/gauge at this order:

\[
\boxed{
P_H C^{(2)}_{conn}=0.
}
\]

Status: `PROVED_HERE` for the connection-generated radial construction.

## 5. The result is independent of whether the connection is flat or curved

There are two important cases.

### 5.1 Gauge-fixing / Faddeev-Popov connection

If horizontal directions are defined as tangents to an actual local gauge-fixing surface

\[
\chi^\alpha(z)=0,
\]

then, inside a regular gauge patch, the horizontal distribution is locally integrable by construction.

Status: `PROVED_HERE` / local Frobenius consequence.

The associated gauge-fixing connection is locally flat in this product chart, modulo global Gribov obstructions outside the patch.

Status: `KNOWN_THEOREM` in the local regular-section sense.

The York-clock/spatial-coordinate construction used in this project is of this FP/gauge-section type unless one separately chooses the Singer-DeWitt metric-orthogonal connection.

Status: `PROVED_HERE` as a classification of the project construction.

Thus the previous statement that the York clock automatically realizes a nonzero-curvature Singer-DeWitt connection was too strong.

### 5.2 Singer-DeWitt / metric-orthogonal connection

For a generic metric-orthogonal functional connection the horizontal distribution can have nonzero curvature:

\[
P_V[X_H,Y_H]
=-\mathfrak F(X_H,Y_H)^\#.
\]

Status: `KNOWN_THEOREM`.

But the curvature/holonomy is still **vertical**, i.e. gauge-valued.

Therefore curvature can generate vertical holonomy/common frame corrections, not an independent horizontal physical TT common field.

Status: `PROVED_HERE`.

So both flat FP and curved Singer-DeWitt realizations lead to the same conclusion relevant here:

\[
\boxed{
\text{connection-only nonlinear correction at the first nontrivial order is gauge/vertical.}
}
\]

## 6. Clash with the established Einstein 2PM common TT

Earlier project passes proved that generic noncollinear TT gravitational data generate a nonzero quadratic Einstein TT source away from real three-wave resonance.

The corresponding forced common solution is pseudodifferential/nonlocal and has a genuine horizontal TT component.

Status: prior `PROVED_HERE`.

Write the physical second-order common correction as

\[
\boxed{
C_2=C_{2,V}+C_{2,H},
}
\]

with

\[
P_VC_{2,H}=0,
\qquad
P_HC_{2,V}=0.
\]

The field-space/gauge connection can account for `C_{2,V}`.

But the generic Einstein forced TT result implies

\[
\boxed{C_{2,H}^{TT}\neq0}
\]

for generic off-resonant radiative data.

Status: prior `PROVED_HERE`.

Therefore

\[
\boxed{
\text{field-space connection/holonomy alone cannot be the full nonlinear Born-Janus fiber reconstruction.}
}
\]

Status: `PROVED_HERE`.

The completion class "connection-only fiber twist, with no additional horizontal common functional" is

\[
\boxed{\texttt{REFUTED}.}
\]

## 7. Correct nonlinear role of the connection

The functional connection should instead be assigned the narrower role

\[
\boxed{
\text{separate gauge/frame directions from physical directions and transport one parent Diff/Lorentz action.}
}
\]

Status: `PROVED_HERE` as the surviving use.

At tangent level it supplies

\[
\delta g_+=\delta g_V+\delta g_H,
\]

\[
\delta g_-=\delta g_V-\delta g_H.
\]

At higher order, equivariance fixes the vertical/gauge completion, but the horizontal common part must be reconstructed dynamically.

Status: `PROVED_HERE` as the decomposition; existence of the full dynamic reconstruction remains `CONJECTURE`.

## 8. The horizontal common term is already known in the reduced radiative sector

On the nonzero radiative TT phase space, the project previously constructed a quadratic common graph

\[
(k^{TT},\pi_k^{TT})=F_2(q^{TT},p^{TT})
\]

with anti-symplectic sheet consistency condition

\[
\delta K_2\wedge\delta p
+\delta q\wedge\delta P_2=0.
\]

This implies the existence of a cubic functional `G3` such that

\[
\boxed{
K_2=\frac{\delta G_3}{\delta p},
\qquad
P_2=-\frac{\delta G_3}{\delta q},
}
\]

or

\[
\boxed{F_2=X_{G_3}.}
\]

Status: prior `PROVED_HERE`.

The homological equation is

\[
\boxed{\{H_2,G_3\}=-H_3^{rad}.}
\]

Because the only nonzero real three-wave resonances are collinear and the TT cubic numerator vanishes there, this pseudodifferential canonical dressing is regular on the nonzero real radiative resonance set.

Status: prior `PROVED_HERE`.

Thus the required horizontal common 2PM piece already has a mathematically natural candidate:

\[
\boxed{C_{2,H}^{rad}=X_{G_3}^{(q)}.}
\]

Status: `PROVED_HERE` in the reduced radiative sector, up to the canonical/gauge identification of the coordinate representative.

## 9. A useful split theorem at 2PM

The minimal 2PM architecture is therefore not one mechanism but two complementary mechanisms:

\[
\boxed{
C_2
=C_{2,V}^{conn}
+C_{2,H}^{dyn}.
}
\]

Here:

- `C_{2,V}^{conn}` is fixed by gauge/frame equivariance, functional connection and pull-over;
- `C_{2,H}^{dyn}` is fixed by the gravitational nonlinear dynamics/invariant graph and is pseudodifferential on the reduced radiative block;
- neither introduces a second independent canonical pair.

Status: `PROVED_HERE` as a necessary decomposition given the previous results; existence of one globally covariant parent producing both pieces is `CONJECTURE`.

This makes precise the project's earlier distinction between "TT composite/forced" and "new independent TT datum".

## 10. Correction to the proposed identification of `Omega_mix` with field-space curvature

The previous field-space note suggested that the Born-Janus matter-induced symplectic correction might be exactly a functional-connection curvature term.

That universal identification is too strong.

If a functional connection is used only for the gauge/frame embedding,

\[
g_\sigma=F_{X_\sigma[z]}^*\widehat g_\sigma,
\qquad
\psi_\sigma=F_{X_\sigma[z]}^*\widehat\psi_\sigma,
\]

then simultaneous variation of metric and matter along `X_sigma` is Noether-trivial modulo boundary.

Status: prior `PROVED_HERE`.

Therefore a purely gauge/frame momentum dependence of `X_sigma[z]` does **not** by itself generate a physical matter Legendre correction when the matter fields are correctly co-dressed.

Status: `PROVED_HERE`.

By contrast, the previously derived

\[
\Omega_{mix}
=\delta\int(\mathcal A_++\mathcal A_-)\,\delta q
\]

is forced when the **physical hatted readout itself** depends on `K`/momentum.

Status: prior `PROVED_HERE`.

Hence

\[
\boxed{
\text{field-space curvature term}\equiv\Omega_{mix}
}
\]

is `REFUTED` as a universal identity.

There may be model-dependent relations between them in a specific covariant completion, but that is `CONJECTURE`.

## 11. Common/relative source parity is automatically consistent with the split

Let

\[
C=\frac12(g_++g_-),
\qquad
R=\frac12(g_+-g_-).
\]

The exact source chain rule is

\[
\mathcal J_z
=\frac12(DC)^\dagger(\Pi_++\Pi_-)
+\frac12(DR)^\dagger(\Pi_+-\Pi_-).
\]

Status: prior `PROVED_HERE`.

If the first momentum-dependent physical correction appears in the common channel `C_2`, its Legendre/symplectic response is naturally weighted by the **sum** of sector stresses, while the linear odd relative channel is weighted by the **difference**.

Status: `PROVED_HERE` by the chain rule.

Thus the appearance of `A_++A_-` in the canonical momentum shift is not a sign problem; it is precisely the common/even sector response expected by the architecture.

## 12. Reduced symplectic integrability PASS for the horizontal 2PM sector

For the reduced radiative common graph,

\[
\alpha_3
=\int(K_2\,\delta p-P_2\,\delta q).
\]

Because

\[
K_2=\frac{\delta G_3}{\delta p},
\qquad
P_2=-\frac{\delta G_3}{\delta q},
\]

one has

\[
\boxed{\alpha_3=\delta G_3}
\]

and therefore

\[
\boxed{\delta\alpha_3=0.}
\]

Status: `PROVED_HERE`.

This is a genuine symplectic-integrability PASS for the nonzero radiative 2PM horizontal reconstruction.

It is **not** yet the parent scalar-constraint PASS, because the scalar/Diff constraints and matter have already been reduced/fixed in this sector.

Status: `PROVED_HERE` as a scope limitation.

## 13. Implication for the full scalar moment-map test

The decisive full test should no longer ask the field-space connection to produce all of `C_2`.

Instead use

\[
\boxed{
\widehat C_2
=C_{2,H}^{dyn}
+\text{constrained scalar/longitudinal physical pieces},
}
\]

then apply the field-space connection only to obtain the full gauge-covariant lift.

The order of construction should be:

1. solve/reconstruct the **horizontal physical** common response on a reduced slice;
2. verify its reduced symplectic integrability;
3. add the vertical gauge/frame completion by the FP/functional connection;
4. co-dress both matter sectors;
5. derive the physical `Theta_mix` only from genuine `K`-dependence of the hatted readout;
6. form the full

   \[
   \alpha_N=\iota_{X_N^{diag}}\Omega_{BJ}
   \]

   and test `delta alpha_N`.

Status: `PROVED_HERE` as the corrected decision procedure.

## 14. New falsifier

A particularly sharp next falsifier is now available.

Take the known canonical nonzero-mode radiative common graph `F_2=X_{G3}` and couple two independent compact-support scalar matter packets through

\[
\widehat q_\pm
=\bar q\pm h_H+K_2[h_H,p_H]+\cdots.
\]

Include:

- the companion common momentum `P_2` fixed by `G3`;
- the FP-normalized clock/frame pull-over;
- the Legendre/Darboux correction generated by the same momentum-dependent physical readout;
- independent `T_+` and `T_-`.

Then compute the mixed compact-support residue of the parent normal generator.

If the residual two-form

\[
\boxed{\delta\alpha_N|_{H\times matter}}
\]

is nonzero after these compulsory terms, the surviving instantaneous pseudodifferential one-parent completion is refuted.

If it vanishes, this would be the first serious parent-scalar PASS with a nontrivial physical common TT reconstruction.

## 15. Status summary

- Projector derivative is off-diagonal between gauge and physical blocks: `PROVED_HERE`.
- A connection-generated quadratic common correction from a horizontal displacement is vertical/gauge: `PROVED_HERE`.
- FP York-clock connection and generic curved Singer-DeWitt connection are distinct; the former is locally integrable in a regular gauge patch: `PROVED_HERE` / `KNOWN_THEOREM`.
- Functional-connection curvature/holonomy alone cannot generate the known physical TT common 2PM response: `PROVED_HERE`.
- "connection-only fiber twist gives the full nonlinear Born-Janus common metric" : `REFUTED`.
- Universal identity `field-space curvature term = Omega_mix` : `REFUTED`.
- The nonzero radiative horizontal common graph `F_2=X_G3` passes reduced symplectic integrability: `PROVED_HERE`.
- Full vertical-connection + horizontal-dynamical parent scalar closure: `CONJECTURE`.
