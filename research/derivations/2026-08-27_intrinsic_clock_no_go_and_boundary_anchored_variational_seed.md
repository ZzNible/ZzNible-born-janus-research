# Intrinsic-clock no-go around Minkowski and a boundary-anchored variational seed

Date: 2026-08-27

## 1. Purpose

The reduced theory has now passed two local consistency tests on a regular York patch:

- the nonzero-radiative common TT graph is canonical, `F2=X_G3`;
- the scalar/longitudinal constraints solve elliptically for arbitrary nearby independent `+/-` matter data without introducing an extra local gravitational pair or a matter-identification constraint.

The next question is whether these reduced ingredients can come from **one variational Diff/Lorentz-equivariant parent readout**.

A tempting route is to reinterpret the York/spatial clocks used in the Faddeev-Popov construction as four intrinsic spacetime scalar coordinates, use them to define a preferred foliation/section, and then covariantize the pseudodifferential `G3` readout on those slices.

This route fails at the Minkowski background for a simple symmetry reason. The failure is useful because it identifies the minimal extra ingredient needed by the surviving construction: a **boundary/asymptotic anchor** (or some other structure that breaks the background translation degeneracy), not a new local propagating field.

The second half of this note then gives a local boundary-anchored readout bundle and a formal first-order variational seed.

## 2. No-go theorem for pure-gravity intrinsic scalar coordinates on Minkowski

Let

\[
X^A[g],\qquad A=0,1,2,3,
\]

be scalar functionals of the metric intended to define intrinsic spacetime coordinates. Assume:

1. `X^A` are Diff-natural/equivariant scalars:

   \[
   X^A[\phi^*g]=\phi^*X^A[g];
   \]

2. no external point-dependent background structure is supplied;
3. the construction is defined at the Minkowski metric `eta` and respects its translation isometries.

For every translation `tau_a`,

\[
\tau_a^*\eta=\eta.
\]

Naturality gives

\[
X^A[\eta]
=X^A[\tau_a^*\eta]
=\tau_a^*X^A[\eta].
\]

Thus `X^A[eta]` is invariant under every translation. Hence each `X^A[eta]` is constant on Minkowski spacetime:

\[
\boxed{dX^A[\eta]=0.}
\]

Therefore

\[
\boxed{
\det(\partial_\mu X^A[\eta])=0.
}
\]

Status: `PROVED_HERE`.

So four Diff-natural pure-gravity scalar functionals cannot provide a nondegenerate intrinsic coordinate chart at the exactly homogeneous Minkowski background unless some additional structure breaks translation invariance.

This argument does **not** require finite-jet locality. It also applies to translation-invariant nonlocal functionals evaluated on exact Minkowski, provided no boundary condition or external anchor singles out points.

Status: `PROVED_HERE`.

## 3. Consequence for the York/FP clocks

The project clocks

\[
T\sim\Delta^{-1}\pi,
\qquad
X_i\sim\Delta^{-1}(\partial^jh_{ij}-\tfrac12\partial_i h)
\]

satisfy useful gauge-orbit normalization properties such as

\[
R_NT=N,
\qquad
R_vX_i=v_i
\]

on the perturbative gauge slice.

Status: prior `PROVED_HERE`.

But they vanish on the Minkowski background and do not have a nondegenerate spacetime Jacobian there. Their role is therefore that of **phase-space gauge coordinates / section functions**, not ordinary scalar reference fields with a regular background gradient.

Status: `PROVED_HERE`.

Consequently the naive identification

\[
\boxed{
\text{York/FP clocks}\equiv\text{four regular intrinsic spacetime scalar coordinates around Minkowski}
}
\]

is

\[
\boxed{\texttt{REFUTED}.}
\]

This is a genuine obstruction to the simplest manifestly covariantization of the reduced `G3` kernel.

## 4. Minimal ways around the intrinsic-clock no-go

At least one of the assumptions in Section 2 must be relaxed. The minimal possibilities are:

1. **boundary/asymptotic anchor:** impose gauge/coordinate boundary conditions relative to a chosen asymptotic frame;
2. **matter reference fields:** use material clocks/rods with nondegenerate gradients;
3. **additional background structure:** provide a nondynamical frame/soldering datum;
4. **singular/nonanalytic construction:** use a functional not regular at Minkowski.

Status: `PROVED_HERE` as the logical exhaustion of the assumptions used in Section 2.

For the present Born-Janus program, option 1 is the minimal surviving route because:

- it adds no local propagating DOF;
- asymptotic orientation/deck data are already required by the JSG/BMS sector;
- matter clocks would entangle the definition of the geometry with one matter sector and threaten the desired kinematic independence;
- a fixed local background tensor would weaken the one-parent geometric interpretation.

Status: `CONJECTURE` as the preferred architectural choice, not a theorem.

## 5. Boundary-trivial gauge group and local section

Consider an asymptotically-flat patch and let

\[
\mathcal G_0
\]

be the group of Diff/Lorentz gauge transformations that approach the identity in the chosen asymptotic frame. Asymptotic Poincare/BMS transformations are then not gauge transformations in `G_0`; they act on physical charges/boundary data.

Choose a regular local gauge section `Sigma` using York/spatial/Lorentz gauge conditions with boundary conditions fixed by the asymptotic frame.

On a regular patch, every field configuration `Phi` near `Sigma` has a unique local decomposition

\[
\boxed{
\Phi=\gamma[\Phi]\cdot\widehat\Phi,
\qquad
\widehat\Phi\in\Sigma,
\qquad
\gamma[\Phi]\in\mathcal G_0.
}
\]

Status: `KNOWN_THEOREM` locally for a regular gauge slice/principal-bundle chart; global Gribov issues are excluded.

For `u in G_0`, uniqueness gives

\[
\boxed{
\widehat{(u\cdot\Phi)}=\widehat\Phi,
\qquad
\gamma[u\cdot\Phi]=u\,\gamma[\Phi].
}
\]

Status: `PROVED_HERE` from the local section decomposition.

## 6. Hatted physical readouts on the section

On the gauge section, split the reduced physical gravitational perturbation into the odd first-order block and the common nonlinear block.

Write schematically

\[
\widehat g_+
=\bar g+H_1+C_{2,H}^{dyn}+O(3),
\]

\[
\widehat g_-
=\bar g-H_1+C_{2,H}^{dyn}+O(3),
\]

where:

- `H1` contains the physical first-order horizontal perturbation; on the York-reduced constraint surface its scalar/longitudinal pieces are the elliptically reconstructed fields and its radiative piece is the TT datum;
- the known radiative TT part of the common correction is

  \[
  \boxed{C_{2,H}^{TT}=K_2^{TT}=\frac{\delta G_3}{\delta p_{TT}};}
  \]

- no independent homogeneous common TT datum is introduced.

Status: prior `PROVED_HERE` for the TT block and reduced scalar/longitudinal reconstruction; the full off-shell section functional `C_{2,H}^{dyn}` beyond the computed blocks remains `CONJECTURE`.

## 7. Exact local equivariant redressing under boundary-trivial gauge transformations

Define the two spacetime/coframe metric readouts off the section by using the **same** gauge redressing:

\[
\boxed{
\mathscr E_\sigma[\Phi]
:=\gamma[\Phi]\cdot\widehat{\mathscr E}_\sigma[\widehat\Phi],
\qquad \sigma=\pm.
}
\]

For metric readouts, the group action is pullback by the corresponding Diff; for coframes it also includes the diagonal Lorentz action.

Using Section 5,

\[
\begin{aligned}
\mathscr E_\sigma[u\cdot\Phi]
&=\gamma[u\cdot\Phi]\cdot
\widehat{\mathscr E}_\sigma[\widehat{(u\cdot\Phi)}]\\
&=(u\gamma[\Phi])\cdot
\widehat{\mathscr E}_\sigma[\widehat\Phi]\\
&=u\cdot\mathscr E_\sigma[\Phi].
\end{aligned}
\]

Hence

\[
\boxed{
\mathscr E_\sigma[u\cdot\Phi]
=u\cdot\mathscr E_\sigma[\Phi].
}
\]

Status: `PROVED_HERE` locally on the regular boundary-anchored gauge bundle.

Thus one diagonal Diff/Lorentz acts on both physical readouts. No `Diff_+ x Diff_-` is introduced.

## 8. Linear tangent grading follows automatically

At the background section, decompose an infinitesimal perturbation as

\[
\delta\Phi=\delta\Phi_V+\delta\Phi_H.
\]

For a vertical/gauge perturbation, `delta hat Phi=0` and the variation is entirely in `gamma`. Therefore both readouts have the same tangent:

\[
\boxed{
D\mathscr E_+[\delta\Phi_V]
=D\mathscr E_-[\delta\Phi_V].
}
\]

For a horizontal perturbation, `delta gamma=0` and the hatted readouts are odd at first order:

\[
\boxed{
D\mathscr E_+[\delta\Phi_H]
=-D\mathscr E_-[\delta\Phi_H].
}
\]

Hence the linear grading is exactly

\[
\boxed{
\Gamma=P_V-P_H=2P_V-I.
}
\]

Status: `PROVED_HERE`.

This recovers the required one-Diff `+1` on gauge directions and Janus `-1` on physical horizontal directions without a scalar global antipode.

## 9. Source chain rule from one variational coupling

Consider the formal action seed

\[
\boxed{
S_{seed}[\Phi,\psi_+,\psi_-]
=S_{Holst/GR}[\Phi]
+S_m^+[\mathscr E_+[\Phi],\psi_+]
+S_m^-[\mathscr E_-[\Phi],\psi_-].
}
\]

This is not claimed to be the final nonlinear theory; it is the minimal variational seed associated with the boundary-anchored readout construction.

Varying the parent gravitational variables gives

\[
\boxed{
\delta_\Phi S_m
=\frac12\left\langle
(D\mathscr E_+)^\dagger\Pi_+
+(D\mathscr E_-)^\dagger\Pi_-,
\delta\Phi
\right\rangle.
}
\]

Status: `PROVED_HERE` by the chain rule.

On a horizontal physical perturbation at the background,

\[
D\mathscr E_-=-D\mathscr E_+,
\]

so

\[
\boxed{
\delta_HS_m
\propto
\langle D\mathscr E_+^\dagger(\Pi_+-\Pi_-),\delta\Phi_H\rangle.
}
\]

Status: `PROVED_HERE`.

On a vertical gauge perturbation, the two Jacobians have the same sign. The corresponding source is the sum, but on matter shell the simultaneous metric+matter gauge variation is the standard Noether-trivial direction modulo boundary terms.

Status: `KNOWN_THEOREM` + prior project `PROVED_HERE` co-dressing result.

Thus the same variational action naturally gives:

\[
\boxed{
\text{physical horizontal source difference}
\quad+\quad
\text{gauge-direction sum/Noether identity}.
}
\]

No wrong-sign matter kinetic term is required.

## 10. Why first-order Cartan/Holst is the natural host

The reduced `G3` common TT readout depends on the gravitational momentum/extrinsic curvature. In metric second-order language this would make the physical readout velocity-dependent.

In a first-order Holst/Ashtekar-Barbero chart,

\[
K_a{}^i=\frac{A_a{}^i-\Gamma_a{}^i[E]}{\gamma}
\]

is an algebraic function of the canonical connection and triad.

Therefore a time-local pseudodifferential readout

\[
\mathscr E_\sigma[E,A]
\]

can depend on the information represented by `K` without introducing a second time derivative or a second spin-2 kinetic pair.

Status: `PROVED_HERE` as a kinematic first-order observation.

This does not by itself prove that the full readout is Lorentz-covariant; the section/redressing must be implemented in the diagonal Lorentz bundle as in Section 7.

## 11. What Diff/Lorentz equivariance buys at the action level

If the readouts are genuine spacetime Diff/Lorentz-equivariant functionals of the first-order fields and the two matter fields are co-transformed in the standard way, then each matter action is invariant under the same boundary-trivial diagonal gauge transformation.

Therefore the total seed action satisfies the corresponding Noether identities.

Status: `KNOWN_THEOREM` / Noether second theorem.

This gives the Bianchi/source compatibility without inserting separate cross-source conservation laws by hand.

However one must distinguish **covariant action invariance** from a completed canonical scalar algebra. To conclude that the ADM/Holst canonical decomposition has the desired single first-class scalar constraint one must still establish:

1. time-local/projectable dependence of the boundary-anchored readout on the first-order fields;
2. absence of hidden higher-time-derivative dependence in the gauge-section map;
3. regularity of the Legendre map after matter coupling;
4. the explicit Dirac-Bergmann constraint analysis.

Status: `OPEN`.

## 12. The remaining action-level obstruction is now sharper

The local section/redressing theorem proves that **gauge equivariance itself is not the missing ingredient** once a boundary anchor and a regular gauge slice are admitted.

The unresolved issue is the stronger one:

\[
\boxed{
\text{Can the hatted pseudodifferential dynamical map containing }G_3
\text{ be realized as a time-local first-order functional of }(E,A)
\text{ on the boundary-anchored foliation?}
}
\]

If yes, `S_seed` is a genuine first-order variational candidate through the computed orders.

If no, then the surviving reduced `G3` reconstruction would require history/boundary dependence not representable by a standard first-order parent Hamiltonian, providing a precise classical no-go.

Status: `CONJECTURE` / current frontier.

## 13. Important global price of the boundary anchor

The construction is not fully background-free in the strong sense of possessing no global reference data. It uses an asymptotic frame/time orientation to define the gauge section and inverse elliptic operators.

Status: `PROVED_HERE`.

This is compatible with the existing project architecture in which:

- the deck/PT operation is global;
- asymptotic Poincare charges carry the JSG `P odd / J even` grading;
- zero/soft modes already require separate boundary data.

But the same construction does not automatically apply to compact cosmologies with no asymptotic boundary. Those require another global anchoring mechanism.

Status: `PROVED_HERE` as a limitation.

## 14. New narrowed architecture

The strongest surviving classical architecture can now be stated more precisely:

\[
\boxed{
\text{one local Holst/GR kinetic core}
+\text{two boundary-anchored nonlocal equivariant readouts}
+\text{two independent matter sectors}
}
\]

with

\[
\boxed{
D\mathscr E_-|_V=+D\mathscr E_+|_V,
\qquad
D\mathscr E_-|_H=-D\mathscr E_+|_H,
}
\]

and

\[
\boxed{
C_{2,H}^{TT}=\frac{\delta G_3}{\delta p_{TT}}.
}
\]

The boundary anchor is not a second graviton and carries no local canonical pair.

Status: `CONJECTURE` as a complete theory; the displayed local ingredients are `PROVED_HERE` in their respective perturbative sectors.

## 15. Immediate next falsifier

The next calculation should attack **time-local first-order projectability** directly.

Take the explicit TT kernel `G3` and rewrite it in an Ashtekar-Barbero/Holst chart using

\[
p_{TT}\leftrightarrow K_{TT}\leftrightarrow (A-\Gamma[E])_{TT}.
\]

Then test whether the boundary-anchored bilinear operator `K2(E,A)`:

1. is instantaneous on one selected slice;
2. uses only spatial inverse elliptic/pseudodifferential operators;
3. contains no inverse time derivative / retarded history operator;
4. has a well-defined functional derivative with respect to `A` and `E`;
5. yields a regular first-order presymplectic/Legendre map when inserted in the two matter readouts.

A failure at item 3 or 5 would be a strong no-go for the minimal first-order variational parent. A pass would produce the first concrete action-level candidate worth presenting to Jean-Pierre Petit.
