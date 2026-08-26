# Linear SVT / JSG grading operator — 2026-08-26

## Goal

Construct the linear seed `J1 = I - 2 P_-` for the preferred **two-reconstruction / one-phase-space** architecture, separating:

- diagonal gauge directions;
- scalar/Newtonian constrained observables;
- vector/angular-momentum constrained/boundary observables;
- radiative TT observables;
- asymptotic Poincare charges.

The result is a block grading, not a full antipode. The most important structural point is that scalar/vector sectors are constraints or boundary data in GR, not extra bulk graviton DOF.

---

## 1. Linear SVT decomposition around Minkowski

Use signature `(-+++)` and write the metric perturbation as

\[
ds^2=-(1+2\phi)dt^2
+2(\partial_i B+S_i)dt\,dx^i
+\left[(1-2\psi)\delta_{ij}+2\partial_i\partial_j E
+2\partial_{(i}F_{j)}+h^{TT}_{ij}\right]dx^i dx^j,
\]

with

\[
\partial^iS_i=0,
\qquad
\partial^iF_i=0,
\]

\[
\partial^ih^{TT}_{ij}=0,
\qquad
\delta^{ij}h^{TT}_{ij}=0.
\]

For an infinitesimal diagonal diffeomorphism with scalar/vector parameters `T,L,L_i^T`, the standard flat-background Bardeen combinations may be chosen as

\[
\boxed{\Phi_B=\phi+\partial_t(B-\dot E),}
\]

\[
\boxed{\Psi_B=\psi,}
\]

and a transverse vector invariant

\[
\boxed{V_i=S_i-\dot F_i}
\]

(up to the sign convention chosen for the active/passive gauge parameter). `hTT` is already invariant.

The gauge variables can be represented by combinations such as `E`, `F_i` and `B-\dot E` before forming the invariants.

Status: `KNOWN_THEOREM` (linear SVT/Bardeen decomposition; exact signs depend on the declared diffeomorphism convention).

---

## 2. Physical DOF count in linear GR

On Minkowski, after Hamiltonian and momentum constraints and gauge quotient:

- the scalar Bardeen potentials are constrained by matter/boundary data;
- the transverse vector invariant is constrained/non-radiative in vacuum;
- the only local propagating gravitational DOF are the two components of `hTT`.

Therefore assigning different sheet characters to scalar/vector charge sectors does **not** introduce new local gravitational canonical pairs.

Status: `KNOWN_THEOREM`.

---

## 3. Diagonal gauge block must be even

For the two equivariant reconstructions

\[
g_\pm=\mathscr E_\pm[z],
\]

with a common vacuum `gbar`, the previous fiber-Z2 pass proved

\[
Dg_{+,0}[R_0(\xi)]
=Dg_{-,0}[R_0(\xi)]
=\mathcal L_\xi\bar g.
\]

Thus the character on the gauge block is necessarily

\[
\boxed{\chi_{gauge}=+1.}
\]

Status: `PROVED_HERE`.

---

## 4. Scalar/Newtonian block

In Newtonian gauge for a static weak source,

\[
B=E=0,
\qquad
\Phi_B=\phi,
\qquad
\Psi_B=\psi.
\]

The established Janus weak-field benchmark is

\[
\Phi_-=-\Phi_+,
\]

with the same opposite-sign gravitoelectric response producing like-like attraction and unlike repulsion.

For the standard no-anisotropic-stress static GR benchmark, `Phi_B=Psi_B` (up to signature/convention), hence both scalar potentials flip together.

Accordingly define the scalar character

\[
\boxed{\chi_S=-1}
\]

on the **Newtonian gravitoelectric scalar subspace**.

Status:

- `PROVED_HERE` for the toy one-graviton Newtonian response `Delta Phi = 4 pi G(rho_+ - rho_-)`;
- `CONJECTURE` for extending `chi_S=-1` to the full scalar Bardeen sector with arbitrary relativistic matter/anisotropic stress.

The scalar block remains constraint-driven, not a new propagating mode.

---

## 5. Vector / gravitomagnetic block

The gauge-invariant transverse vector `V_i` is non-radiative in vacuum and is sourced by transverse momentum/current and boundary angular momentum.

For the stationary Kerr benchmark, the asymptotic gravitomagnetic field is linear in angular momentum,

\[
h_{0i}^{(J)}\sim \frac{(\mathbf J\times\mathbf x)_i}{r^3}
\]

(up to normalization/sign convention).

The established Kerr/JSG grading is

\[
\boxed{M\mapsto-M,\qquad J\mapsto J.}
\]

Therefore the **stationary angular-momentum vector/charge subspace** must have

\[
\boxed{\chi_V=+1.}
\]

Status: `PROVED_HERE` for the stationary Kerr/angular-momentum benchmark; extending this to every constrained vector perturbation is `CONJECTURE`.

This immediately predicts that the scalar and stationary gravitomagnetic sectors cannot be assigned the same Janus sign.

---

## 6. Radiative tensor block

For nonzero spatial momentum, the TT projector is

\[
P^{TT}_{ij,kl}(\mathbf k)
=\frac12\left(\theta_{ik}\theta_{jl}+\theta_{il}\theta_{jk}-\theta_{ij}\theta_{kl}\right),
\]

\[
\theta_{ij}=\delta_{ij}-\frac{k_i k_j}{|\mathbf k|^2}.
\]

The radiative benchmark used throughout the recent perturbative passes assigns

\[
\boxed{h^{TT}_-=-h^{TT}_+.}
\]

Thus

\[
\boxed{\chi_T=-1}
\]

for the chosen linear radiative sheet grading.

Status: `CONJECTURE` as a Born-Janus completion choice. It is compatible with the 1PM one-graviton source structure and with the local Kerr/Teukolsky sheet benchmarks, but it is **not** a statement already established in the published Janus corpus.

The hard five-graviton no-go forbids promoting this linear character into an exact stationary parent phase-space symmetry; it does not forbid using it as the tangent of the second reconstruction map.

---

## 7. Asymptotic charge block

The JSG coadjoint grading supplies an independent boundary/charge decomposition:

\[
\boxed{P^\mu\mapsto-P^\mu,}
\]

\[
\boxed{J^{\mu\nu}\mapsto J^{\mu\nu}.}
\]

Hence define

\[
\boxed{\chi_{P}=-1,\qquad \chi_{J}=+1.}
\]

for the asymptotic Poincare charges.

Status: `SOURCE_JANUS` for the JSG coadjoint character; its realization by the reconstructed gravitational fields is an open completion problem.

Important: `J^{0i}` (boost/center-of-mass generators) belongs to the even Lorentz-charge block in the JSG grading, not to the odd four-momentum block.

---

## 8. Linear character operator

At the level of gauge + Dirac/boundary observables, the natural block character is therefore

\[
\boxed{
J_1
=+I_{\mathcal G}
\oplus(-I)_S
\oplus(+I)_V
\oplus(-I)_T
\oplus(-I)_{P^\mu}
\oplus(+I)_{J^{\mu\nu}},
}
\]

with the caveats that the full scalar and vector extensions, and the radiative tensor assignment, are completion choices where marked above.

Equivalently

\[
\boxed{J_1=I-2P_-}
\]

with

\[
\boxed{
P_-
=P_S+P_T+P_{P}
}
\]

on the currently chosen odd blocks, while

\[
P_-|_{\mathcal G}=0,
\qquad
P_-|_V=0,
\qquad
P_-|_{J}=0.
\]

The projectors here act on **different strata** (bulk radiative, constrained scalar/vector, asymptotic charges); they are not to be naively added as one local tensor operator before a matching prescription is specified.

Status: `CONJECTURE` as the full global grading operator, assembled from the `PROVED_HERE`/`SOURCE_JANUS` block benchmarks above.

---

## 9. Explicit bulk ADM seed

For nonzero spatial momentum, a useful linear bulk seed is

\[
\boxed{
P_-^{bulk}=P_S^{GI}+P^{TT},
}

where `P_S^GI` is the gauge-invariant scalar projector defined by the Bardeen/York decomposition and `PTT` is the radiative projector.

Then

\[
\boxed{
h_-^{bulk}=h_+^{bulk}-2P_-^{bulk}h_+^{bulk}}
\]

while the pure gauge and constrained stationary vector pieces are left with the same sign.

Because both `P_S^GI` and `PTT` require inverse spatial operators after gauge reduction (e.g. `Delta^{-1}` or `|D|^{-2}`), the linear reconstruction is pseudodifferential/nonlocal on a Cauchy slice.

Status: `CONJECTURE` as the full bulk seed; the necessity of nonlocal projectors after reduced gauge decomposition is `PROVED_HERE`/`KNOWN_THEOREM`.

---

## 10. Linear source implications

Using the exact common/relative chain rule,

\[
\mathcal J_z
=\frac12(DC)^\dagger(\Pi_++\Pi_-)
+\frac12(DR)^\dagger(\Pi_+-\Pi_-),
\]

one obtains at linear order:

- on odd relative blocks (`S`, chosen `TT`, four-momentum charge): the gravitational parent sees a **difference-type** source;
- on even common blocks (gauge, stationary `J`/vector): the reconstruction responds with an **even/common** character.

This does **not** mean one can simply replace every component of `T_-` by a sign-flipped copy of `T_+`; the scalar/vector/tensor projections of stress-energy, and orientation of the associated charges, must be performed consistently.

Status: `PROVED_HERE` structurally; detailed vector/scalar matter coefficients remain `OPEN`.

---

## 11. Important new prediction / falsifier

If the JSG/Kerr grading and the one-phase-space fiber architecture are both correct, then the weak-field response cannot be described by a single universal sheet sign multiplying the entire linear metric perturbation.

Instead:

\[
\boxed{\text{gravitoelectric mass sector: odd}}
\]

while

\[
\boxed{\text{stationary gravitomagnetic angular-momentum sector: even}.}
\]

This is directly testable in the linearized Kerr/Lense-Thirring limit and supplies a stronger benchmark than the static Newtonian limit alone.

Status: `PROVED_HERE` as a consequence of combining the established Kerr map `(M,J)->(-M,J)` with the SVT/charge decomposition.

---

## 12. Next nonlinear step

The linear grading is now sufficiently explicit to define the next calculation.

Construct the second-order reconstructions

\[
C=\bar g+c_1+\frac12c_2+\cdots,
\qquad
R=r_1+\frac12r_2+\cdots
\]

such that:

1. `r1` is the block-graded gauge-invariant field above;
2. `r2` obeys
   \[
   r_2' = r_2+2\mathcal L_{\xi_1}r_1;
   \]
3. `c2` contains the already-derived scalar/longitudinal constraint response plus the forced TT normal-form piece;
4. stationary Kerr expanded to second order obeys the exact `(M,J)->(-M,J)` benchmark;
5. no new homogeneous TT/vector/scalar Cauchy pair is introduced.

Then insert these jets into the single parent scalar constraint and calculate the first nontrivial HDA closure terms.
