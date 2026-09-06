# Localized slice-reflection parent and exact gauge-slice HDA map

**Date:** 2026-09-06

## Purpose

This pass asks whether the nonlocal gauge reflection

\[
\Gamma=2KQ-I
\]

can arise from a **local parent constraint system** with no new propagating gravitational pair, and whether the York-clock HDA repair found on the TT witness extends beyond TT.

The answer is positive at the spatial/linearized kinematic level and for the descriptor algebra on a normalized-clock gauge slice.  The full nonlinear Hamiltonian closure is still open.

A second result identifies the precise field-space integrability obstruction: a curved functional connection cannot in general be integrated as the same reflection field everywhere; its Nijenhuis tensor is controlled by the connection curvature.

---

## 1. Flat spatial operators

On a flat 3-slice define the linearized spatial-diffeomorphism generator

\[
(KX)_{ij}:=\partial_iX_j+\partial_jX_i,
\]

and the de Donder/York gauge operator

\[
(Lh)_i:=\partial^j h_{ij}-\frac12\partial_i h,
\qquad h:=\delta^{ij}h_{ij}.
\]

A direct calculation gives

\[
\boxed{LK=\Delta I}
\]

because

\[
\partial^j(\partial_iX_j+\partial_jX_i)
-\frac12\partial_i(2\partial^jX_j)
=\Delta X_i.
\]

Status: `PROVED_HERE`.

On a patch where the scalar Laplacian has a fixed inverse (nonzero Fourier modes or declared boundary prescription), define

\[
Q:=\Delta^{-1}L,
\qquad QK=I,
\]

and

\[
P_V:=KQ,
\qquad
\Gamma:=2P_V-I.
\]

Then

\[
P_V^2=P_V,
\qquad
\Gamma^2=I.
\]

The abstract versions of these projector/reflection identities are already formalized in `BornJanus/GaugeConnectionReflection.lean`.

---

## 2. Local PDE realization of the nonlocal reflection

Introduce auxiliary configuration variables

\[
c_{ij},\qquad X_i,
\]

but no kinetic term for either.  Impose the **local differential constraints**

\[
\boxed{
\chi_{ij}:=c_{ij}+h_{ij}-2(KX)_{ij}=0,
}
\]

\[
\boxed{
\psi_i:=L_i(c-h)=0.
}
\]

The first equation gives

\[
c=2KX-h.
\]

Substitution into the second gives

\[
0=L(c-h)=2(LKX-Lh)=2(\Delta X-Lh),
\]

hence

\[
\boxed{X=\Delta^{-1}Lh=Qh}
\]

and therefore

\[
\boxed{c=(2KQ-I)h=\Gamma h.}
\]

Status: `PROVED_HERE` on the stated inverse-Laplacian patch.

The parent equations are local and finite differential order.  The pseudodifferential operator appears only **after solving the auxiliary constraints**.

This realizes exactly the loophole left open by the regular finite-jet same-slice no-go.

---

## 3. One diagonal spatial Diff is exact at the linearized level

Under one spatial gauge parameter `xi_i`, assign

\[
\delta_\xi h=K\xi,
\qquad
\delta_\xi c=K\xi,
\qquad
\delta_\xi X=\xi.
\]

Then

\[
\delta_\xi\chi
=K\xi+K\xi-2K\xi=0,
\]

and

\[
\delta_\xi\psi
=L(K\xi-K\xi)=0.
\]

Thus the local parent constraint system carries one diagonal spatial Diff, not two independent Diff groups.

Status: `PROVED_HERE`.

Two immediate corollaries are

\[
h=K\xi\quad\Longrightarrow\quad c=h
\]

for pure gauge directions, while

\[
Lh=0\quad\Longrightarrow\quad c=-h
\]

for horizontal directions.

Hence

\[
\boxed{
Dg_-|_{gauge}=+Dg_+,
\qquad
Dg_-|_{horizontal}=-Dg_+.
}
\]

This contains the desired TT-odd grading as a subcase without demanding an impossible global sign `-I` on gauge directions.

---

## 4. Auxiliary second-class count

Give the auxiliaries canonical momenta

\[
P_c^{ij}\approx0,
\qquad
P_X^i\approx0.
\]

The configuration-constraint Jacobian with respect to `(c,X)` is

\[
J=
\begin{pmatrix}
I&-2K\\
L&0
\end{pmatrix}.
\]

Suppose

\[
J\binom{\delta c}{\delta X}=0.
\]

Then

\[
\delta c=2K\delta X,
\]

and

\[
0=L\delta c=2LK\delta X=2\Delta\delta X.
\]

On the chosen nonzero-mode/boundary patch, `Delta` is invertible, so

\[
\delta X=0,
\qquad
\delta c=0.
\]

Therefore `J` is modewise invertible there.  The 9 primary momentum constraints plus the 9 configuration constraints form an auxiliary second-class block and remove all 9 auxiliary configuration variables together with their momenta.

Status: `PROVED_HERE` for the linearized flat nonzero-mode block.

No new propagating gravitational pair is introduced.

Zero modes and backgrounds with residual Killing symmetries are excluded from this statement and require separate boundary/global treatment.

---

## 5. Localizing the York normal clock

At flat `p=0`, use the ADM convention

\[
\delta_Np=-2\Delta N.
\]

Instead of writing the nonlocal composite

\[
\tau_Y=-\frac12\Delta^{-1}p,
\]

introduce one auxiliary scalar `T` and impose the local differential constraint

\[
\boxed{
\chi_T:=\Delta T+\frac12p=0
}
\]

with primary momentum

\[
P_T\approx0.
\]

Then, after reduction,

\[
T=-\frac12\Delta^{-1}p=\tau_Y,
\]

and

\[
\boxed{\delta_NT=N.}
\]

Moreover

\[
\{P_T,\chi_T\}\sim-\Delta,
\]

so this auxiliary pair is second-class and is removed on the same nonzero-mode/boundary patch.

Status: `PROVED_HERE` at the stated linearized ADM point.

This converts the previously pseudodifferential York clock into a **local parent auxiliary with no physical canonical pair**.

---

## 6. Exact descriptor-algebra repair on a normalized-clock slice

Now forget the TT restriction.  Let `q_+` and `q_-` be arbitrary spatial metrics on a patch and define

\[
D^{ij}:=q_-^{ij}-q_+^{ij}.
\]

Let `T` be a scalar clock satisfying, on the gauge slice `T=0`,

\[
\rho_+(N,V)T=N+\mathcal L_VT=N.
\]

Define the state-dependent descriptor map

\[
\boxed{
\Phi_z(N,V)
=
\left(
N,
V^i+N D^{ij}\partial_jT
\right).
}
\]

On `T=0` itself,

\[
\Phi_z(N,V)=(N,V),
\]

but its state derivative is nonzero.

For

\[
w_j:=N\partial_jM-M\partial_jN,
\]

the intrinsic minus HDA bracket contains

\[
q_-^{ij}w_j.
\]

The state-dependence term contributes

\[
\rho_u(\Phi(v))^i-\rho_v(\Phi(u))^i
=M D^{ij}\partial_jN-ND^{ij}\partial_jM
=-D^{ij}w_j.
\]

Therefore

\[
\boxed{
q_-^{ij}w_j-D^{ij}w_j
=q_+^{ij}w_j.
}
\]

Since the lapse part, shift-shift bracket and shift-lapse part of the HDA do not contain the spatial inverse metric structure function, the same calculation yields the full **descriptor-algebra** identity on the normalized-clock slice:

\[
\boxed{
[\Phi_z u,\Phi_z v]_- +
(D\Phi[v])\rho_+(u)-
(D\Phi[u])\rho_+(v)
=
\Phi_z([u,v]_+)
}
\]

on `T=0`, assuming the declared tensor/scalar spatial covariance.

Status: `PROVED_HERE` for the descriptor algebra on the gauge slice.

This result is exact in the spatial metric difference `D`; it is not a TT-only or first-order-in-`D` statement.

### Scope warning

This is **not yet** a proof that the complete Hamiltonian constraints close.  Full canonical closure also requires the readout fields themselves to transform with the corresponding anchors, including the normal evolution of `q_-`, and requires all gravity-matter cross brackets to match.  The theorem removes the structure-function mismatch at descriptor level; it does not manufacture the missing scalar generator.

---

## 7. Local slice theorem gives the kinematic construction abstractly

For a generic metric with trivial stabilizer, the Ebin-Palais slice theorem gives a local product description of the space of Riemannian metrics under `Diff(Sigma)`:

\[
\text{metric near }q_0
\simeq
(\text{physical slice coordinate }b,
\text{diffeomorphism }\varphi).
\]

Status of local slice existence: `KNOWN_THEOREM`.

Choose any local involution `r` on the physical slice with

\[
r(b_0)=b_0,
\qquad
Dr|_{b_0}=-I.
\]

Define the lifted readout

\[
\boxed{
F\big(\varphi^*s(b)\big)
:=\varphi^*s(r(b)).
}
\]

Then, on the local trivialization:

- `F` is Diff-equivariant;
- `F^2=I` if `r^2=I`;
- the gauge/diffeomorphism coordinate is unchanged;
- the physical-slice tangent is reversed.

Thus

\[
\boxed{
DF|_{vertical}=+I,
\qquad
DF|_{physical}=-I.
}
\]

Status: `PROVED_HERE`, conditional on the local slice/trivialization.

The operation of extracting `(b,varphi)` is generally elliptic/nonlocal, so this construction does **not** contradict the regular finite-jet naturality no-go.

### Relation to the preferred exponential chart

If the physical slice is parametrized by

\[
s(X)=\bar g\exp(X+\nu X^2+\cdots),
\]

and the quotient involution is simply

\[
r(X)=-X,
\]

then

\[
F(s(X))=s(-X)
=\bar g\exp(-X+\nu X^2+\cdots).
\]

So the existing reduced Born-Janus pair

\[
g_\pm=\bar g\exp(\pm X+\nu X^2+\cdots)
\]

has a clean interpretation:

\[
\boxed{
\text{it is a local reflection on physical superspace, lifted while keeping the Diff fiber coordinate fixed.}
}
\]

Status: `PROVED_HERE` as a local-chart interpretation; not a published Janus construction.

---

## 8. Field-space curvature is the integrability obstruction for using one reflection field everywhere

Let `Q` now be a genuine principal functional connection, with vertical projector

\[
P_V=KQ,
\]

horizontal bundle

\[
H=\ker Q,
\]

and almost-product reflection

\[
\Gamma=2P_V-I.
\]

For horizontal vector fields `X,Y`, one has

\[
\Gamma X=-X,
\qquad
\Gamma Y=-Y.
\]

Using the Nijenhuis tensor

\[
N_\Gamma(X,Y)
=[\Gamma X,\Gamma Y]
-\Gamma[\Gamma X,Y]
-\Gamma[X,\Gamma Y]
+\Gamma^2[X,Y],
\]

we obtain

\[
N_\Gamma(X,Y)
=4P_V[X,Y].
\]

For connection curvature

\[
\Omega_Q=dQ+\frac12[Q,Q],
\]

horizontal arguments satisfy

\[
\Omega_Q(X,Y)=-Q([X,Y]),
\]

hence

\[
\boxed{
N_\Gamma(X,Y)
=-4K\Omega_Q(X,Y).
}
\]

Status: `PROVED_HERE`.

Therefore, for the strategy in which **the same field of reflections `Gamma=2KQ-I` is required to be the differential of a finite local product reflection throughout a patch**, flatness/involutivity of the horizontal distribution is necessary.

A curved functional connection does not invalidate the linear reflection at one point, but it makes its finite extension path-dependent unless additional structure is supplied.

This is exactly where history/path ordering, multiple local slices, or transition data can enter.

### External benchmark

Gomes and Riello, *The Observer's Ghost: a field-space connection-form and its application to gauge theories and general relativity*, JHEP 05 (2017) 017, arXiv:1608.08226, explicitly emphasize field-dependent gauge transformations and non-vanishing functional curvature, including the global role of Gribov obstructions.

This is `KNOWN_THEOREM` / external field-space geometry context, not `SOURCE_JANUS`.

---

## 9. Global versus local verdict

The new picture is now sharper.

### Local spatial kinematics

\[
\boxed{\texttt{PASS}}
\]

A local finite-derivative parent with auxiliary second-class variables can reproduce the pseudodifferential gauge-even / physical-odd reflection after reduction, with no extra propagating gravitational pair.

This is the first explicit realization in the project of the previously conjectured mechanism

\[
\text{local parent}
\longrightarrow
\text{differential second-class constraints}
\longrightarrow
\text{nonlocal reduced readout}.
\]

### HDA descriptor structure

\[
\boxed{\texttt{PASS on a normalized-clock gauge slice}}
\]

The state-dependent deformation map cancels the full inverse-metric structure-function mismatch for arbitrary spatial `q_+-q_-` on that slice.

### Full scalar/Hamiltonian closure

\[
\boxed{\texttt{OPEN}}
\]

The missing task is still to produce the actual parent scalar generator and prove that the complete gravity + two matter constraint system realizes the required anchor action and closes before gauge fixing.

### Global readout

\[
\boxed{\texttt{OPEN / likely patchwise}}
\]

A global single-valued flat slice is not expected generically in gravitational field space.  A mathematically honest completion may therefore require an atlas of local readout charts with transition data rather than one global formula.

---

## 10. DOF count of the present spatial skeleton

At the spatial canonical level:

- parent `(h_ij,p^{ij})`: 12 phase dimensions per point;
- auxiliaries `(c,P_c),(X,P_X),(T,P_T)`: 20 phase dimensions per point;
- auxiliary second-class constraints: 20, removing the entire auxiliary phase space;
- one diagonal spatial Diff: 3 first-class generators, removing 6 parent phase dimensions.

Before imposing the scalar/Hamiltonian first-class constraint, this leaves

\[
12-6=6
\]

parent phase dimensions, i.e. three configuration DOF, exactly as expected before the GR scalar constraint removes the final non-TT pair.

If one scalar first-class constraint can be closed without creating another pair, the count becomes

\[
12-2\times4=4
\]

phase dimensions, i.e.

\[
\boxed{2\text{ gravitational configuration DOF}.}
\]

Status: `PROVED_HERE` as constraint counting conditional on independence/regularity of the stated blocks; scalar closure itself remains `CONJECTURE`/open.

---

## 11. Relation to matter minimality and source sign

Take a fundamental parent action of the schematic form

\[
S_{parent}
=S_G[h]
+S_m^+[q_+(h),\psi_+]
+S_m^-[q_-(c),\psi_-]
+S_{constraints}[h,c,X,T,\lambda].
\]

At fixed gravitational/readout fields, each matter variation is its standard own-sheet minimal variation.  The auxiliary constraint elimination may generate a nonlocal effective matter interaction afterward, but this does not fall under the fundamental-direct-cross-matter no-go.

After reduction `c=Gamma h`, the linearized parent source variation is

\[
\langle T_+,\delta h\rangle
+\langle T_-,\Gamma\delta h\rangle.
\]

For a source covector annihilating gauge directions,

\[
T_-\circ K=0,
\]

the already kernel-checked reflection theorem gives

\[
T_-\circ\Gamma=-T_-,
\]

hence

\[
\boxed{T_+-T_-}
\]

on the parent physical tangent.

Status: `PROVED_HERE` at linear source level, with the abstract reflection/source theorem Lean kernel-checked.

---

## 12. What this changes in the research frontier

The old question

> can a local parent ever reduce to the nonlocal gauge reflection required by Janus grading?

now has a constructive answer:

\[
\boxed{\text{yes, at linearized spatial level, by local differential second-class constraints.}}
\]

The sharper P0 is therefore:

1. promote the spatial auxiliary system to a consistent ADM/Cartan parent including lapse/normal data;
2. replace the gauge-slice normalized clock by a full off-slice/state-dependent deformation map or prove that local gauge completion suffices;
3. compute the complete scalar-scalar bracket including matter response and auxiliary Dirac corrections;
4. test whether the one remaining scalar first-class generator closes without a new physical scalar/vector pair.

If this fails, the failure should now be localized in the **normal/refoliation sector**, not in the spatial gauge-even / TT-odd reconstruction.

---

## Claim-status summary

- `PROVED_HERE`: `LK=Delta I` for the chosen flat York/de Donder operators.
- `PROVED_HERE`: the local constraints `(chi,psi)` solve uniquely to `c=Gamma h` on the declared inverse-Laplacian patch.
- `PROVED_HERE`: the local parent constraints are invariant under one diagonal linearized spatial Diff with `delta X=xi`.
- `PROVED_HERE`: the auxiliary Jacobian is invertible modewise for nonzero Laplacian modes, so the auxiliary block carries no new physical pair.
- `PROVED_HERE`: the York clock can be localized by `(P_T, Delta T+p/2)` as a second-class auxiliary pair.
- `PROVED_HERE`: `Phi(N,V)=(N,V+N(q_-^{-1}-q_+^{-1})dT)` exactly repairs the HDA descriptor structure-function mismatch on a normalized-clock slice, for arbitrary spatial metric difference.
- `KNOWN_THEOREM`: local slices for the Diff action on Riemannian metrics exist under the standard Ebin-Palais hypotheses; symmetric/stabilizer points require separate care.
- `PROVED_HERE`: a local physical-slice involution lifts to a Diff-equivariant gauge-even / physical-odd readout.
- `PROVED_HERE`: the preferred exponential pair is precisely such a physical-superspace reflection in the chosen chart.
- `PROVED_HERE`: for `Gamma=2KQ-I`, the horizontal Nijenhuis tensor is `N_Gamma=-4K Omega_Q`; connection curvature obstructs integrating that same reflection field as a flat product reflection throughout a patch.
- `KNOWN_THEOREM`: field-dependent diffeomorphisms and non-flat functional connections are standard structures in canonical/covariant gravity; Lee-Wald (1990) and Gomes-Riello (2017) are external benchmarks.
- `CONJECTURE`: the present localized spatial parent admits a full nonlinear one-scalar-constraint ADM/Cartan completion with two own-sheet minimal matter sectors and no extra gravitational DOF.

## References used for external mathematical context

- D. G. Ebin, *The manifold of Riemannian metrics*, Proc. Symp. Pure Math. 15 (1970), 11-40. `KNOWN_THEOREM` context for the local slice.
- J. Isenberg and J. E. Marsden, *A slice theorem for the space of solutions of Einstein's equations*, Phys. Rep. 89 (1982) 179-222. `KNOWN_THEOREM` context for spacetime-Diff slices on solution space.
- J. Lee and R. M. Wald, *Local symmetries and constraints*, J. Math. Phys. 31 (1990) 725-743. `KNOWN_THEOREM` context: nonspatial diffeomorphisms in GR that project to canonical phase space are field dependent.
- H. Gomes and A. Riello, *The Observer's Ghost: a field-space connection-form and its application to gauge theories and general relativity*, JHEP 05 (2017) 017, arXiv:1608.08226. `KNOWN_THEOREM` context for functional connections, field-dependent gauge transformations and functional curvature.
