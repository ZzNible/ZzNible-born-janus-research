# Open questions

**Mise à jour : 2026-09-11**

## P0-A — coefficient-complete `O_3` local consistency

### OQ-001 — Compute the actual `Q_1Q_2P_3` residual

The local HDA passes through `O_2` in the declared one-parent class. The first genuinely unclosed coefficient is

\[
\boxed{R_{known}^{(3)}=-[C_1,C_2]_{def}|_{Q_1Q_2P_3}.}
\]

The calculation must output separately

\[
R_{raw}^{(3)},
\quad
R_{HDA/Diff}^{(3)},
\quad
R_{desc}^{(3)},
\quad
R_{vert}^{(3)},
\quad
R_{red}^{(3)}.
\]

The `Q^3` benchmark is not decisive; the correct nonblind channel is `Q^2P`.

### OQ-002 — Fix the descriptor/full-FP cubic contribution independently

The newest cohomology pass proves that a residual can be CE/Jacobi closed and even CE exact while lying outside the descriptor-independent cubic readout image.

Therefore the descriptor/full-FP/source-target one-cochain cannot be tuned after seeing the residual. Its cubic jet must be computed from the independently chosen York/FP/source-target geometry.

**Falsification relevance:** without this subtraction, failure of the readout triangle/base-shift test is not yet a no-go because an allowed descriptor contribution may still be missing.

### OQ-003 — Relative geometric obstruction class

The correct cubic obstruction is

\[
\boxed{
[R_3]_{geom}\in
Z^2_{CE}/(d\mathcal D_{desc}^{(3)}+d\mathcal D_{read}^{(3)}+\mathcal I_{vert}).
}
\]

Determine whether the actual ADM/Holst+two-KG residual has zero class.

### OQ-004 — Exact one-slot Fourier reconstruction

After descriptor/vertical subtraction, test

\[
\boxed{R_{red}(n,m;k)=b(k+m)-b(k+n).}
\]

On a connected translation orbit, same-base triangle plus base-shift covariance are now `PROVED_HERE` necessary and sufficient for existence of the one-slot potential `b`.

Then impose cross-slot Schwarz symmetry so all slot reconstructions come from one genuine symmetric third Fréchet derivative.

### OQ-005 — `Psi^0` angular Hodge prefilter

For the homogeneous order-zero principal symbol, extract the tangent one-form `beta` on the momentum sphere.

Test

\[
\boxed{d_{S^2}\beta=0.}
\]

A nonzero coexact Hodge component is an immediate no-go for the declared classical `Psi^0` cubic readout class.

If the principal test passes, perform the full finite-difference/subprincipal reconstruction.

---

## P0-B — nonlinear predictivity after an `O_3` PASS

### OQ-006 — Fix the ultralocal kernel physically

The HDA commutator selector cannot see the `k`-independent multiplication part of the cubic readout symbol.

At a flat isotropic point the pure `TTT->T` ultralocal equivariant channel is one-dimensional, but its raw coefficient is not invariant under arbitrary nonlinear canonical base reparametrizations.

Thus HDA closure alone cannot determine it.

### OQ-007 — Parent-metric/coframe anchoring

Define precisely the admissible category in which the parent spatial metric/coframe is a fixed geometric anchor rather than a freely reparametrized canonical coordinate.

This must be compatible with the one-parent Hamiltonian formulation and full FP gauge treatment.

### OQ-008 — Hard Weyl/radiative selector

For two anchored completions agreeing through `O_2`,

\[
\Delta C_W^{(3)}=C_W^{(1)}[\Delta h_3]
\]

is gauge-invariant under cubic-order diffeomorphisms preserving lower jets on the flat hard patch.

Compute the hard Møller/radiative target and infer the remaining scalar `c` from multiple nonblind probes.

**Decisive falsifier:** two admissible probes giving incompatible values of `c` refute the anchored one-parameter cubic completion.

### OQ-009 — Channels in the linearized-Weyl kernel

Weyl does not detect every possible cubic metric direction. Determine complementary anchored observables for trace/conformal or other kernel sectors if they survive the HDA quotient.

---

## P0-C — exact master existence

### OQ-010 — Restricted Maurer–Cartan/readout equation

The non-circular exact problem is

\[
\boxed{\mathcal M(\mathcal G(E))=0}
\]

or equivalently the coupled system

\[
\boxed{
\mathfrak F(E,c)=
\begin{pmatrix}
c-\mathcal G(E)\\
\delta_0c+\frac12[c,c]_{def}\\
\mathcal Q(E,c)
\end{pmatrix}=0.
}
\]

Establish or refute local existence with a gauge-fixed Kuranishi/IFT/Nash–Moser argument and explicit tame/Sobolev estimates.

### OQ-011 — Convergence versus formal solvability

Even a successful all-order formal recursion does not establish convergence. Determine the functional spaces, loss of derivatives and boundary conditions for which the reconstructed readout series is meaningful.

### OQ-012 — Exact 4D Cartan/Holst master action

Assemble in one coefficient-complete action:

- one parent `(e,omega)` gravity sector;
- two graph readouts `e_±[z]`;
- two own-sheet matter sectors;
- source-target embedding/localizer;
- zero-DOF compatibility sector;
- one parent Diff/Lorentz group.

Do not infer this action merely from separate local PASSes.

---

## P0-D — hard/global affine geometry

### OQ-013 — Directed Møller bi-connection beyond the local hard patch

On the local hard scattering patch the natural structure is

\[
(\mathcal P,\Omega,\nabla^{in})
\xrightarrow{J_{+-}}
(\mathcal P,\Omega,\nabla^{out}),
\]

with

\[
J_{+-}^*\Omega=-\Omega,
\qquad
J_{+-}^*\nabla^{out}=\nabla^{in}.
\]

Determine domain, zero-mode and boundary limitations, and whether this directed affine structure extends to the physical strata relevant to Janus.

### OQ-014 — Augmented canonical data chart

For a general equation+boundary chart

\[
\mathfrak E=(\mathcal E,\mathcal B),
\]

the induced affine connection is not automatically symplectic.

Compute

\[
\mathcal K^{\mathfrak E}=\nabla^{\mathfrak E}\Omega
\]

for an explicit coefficient-complete Born–Janus augmented chart and determine whether a genuinely canonical augmented data chart exists.

---

## P0-E — BMS/Wald–Zoupas boundary completion

### OQ-015 — Hard-soft-corner matching

The project already established that the hard radiative block is anti-Poisson while the minimal soft canonical block is Poisson. This refutes a uniform single-object symplectic/anti-symplectic map but not a source-target correspondence.

Construct an explicit extended BMS/Wald–Zoupas hard-soft-corner phase space and test whether the physical matching/memory submanifold is preserved.

### OQ-016 — Generic nonlinear boost/center-of-mass charge

The centered Kerr benchmark has vanishing boost charge. Compute the generic RT center-of-mass/boost transformation including subleading parity-sensitive coefficients.

### OQ-017 — NUT / dual / torsion boundary sectors

Test sectors where dual charges, torsion or nontrivial corner data can make Holst boundary terms physically relevant.

---

## P1 — Fermions and additional matter

### OQ-018 — Canonical Dirac/Holst HDA

The compatibility connection itself now passes: the spin-current-induced auxiliary `B` is algebraically reconstructed and introduces no second kinetic connection.

The open problem is the full fermionic Dirac-bracket scalar/HDA with two induced readouts and one parent Lorentz/Diff algebra.

### OQ-019 — Yang–Mills

Extend the one-parent/readout tests to Yang–Mills only after the fermionic canonical structure is under control.

---

## P1 — Strong field / global reduced geometry

### OQ-020 — Strong-field rank and branch structure

Test FP/localizer/compatibility rank, coframe invertibility, caustics and branch crossings on controlled Kerr/Schwarzschild strong-field patches.

### OQ-021 — Stratified/fibered Layer-I object

Construct or refute a global source-target groupoid over hard, soft, Coulomb, cosmological and boundary strata rather than assuming one uniform global symplectic character.

### OQ-022 — Source-foliation / Gribov transitions

Determine transition functions and possible Gribov-like failures between local York/FP sections.

---

## P1 — Relation to the published Janus corpus

### OQ-023 — Historical source laws as benchmarks

Compare the derived source map quantitatively with the published dust/radiation factors `V,W` in the exact conventions where they occur. Treat them as `SOURCE_JANUS` benchmarks, not axioms of the completion.

### OQ-024 — Published pull-over maps

Separate precisely which pull-overs/bivariations/conjugations are in Petit–Souriau–Janus publications from those introduced in this completion program.

---

## P2 — Do not reopen without an explicitly changed assumption

Already `REFUTED` in documented classes:

- two independent EH/GR kinetic spin-2 sectors without an explicit degeneracy mechanism;
- metric-only local natural antipode;
- inverse-soldering/positivity/deck as unique nonlinear dynamics;
- exact bivariation plus two generic vacuum Einstein constraints;
- regular finite-jet same-slice gauge-even/physical-odd lift;
- arbitrary horizontal momentum-dependent mixed-matter repair in the tested class;
- direct local cross-matter density preserving exact own-sheet matter independence;
- Bianchi/zero-divergence or FLRW closure alone as nonlinear selector;
- full linear antipode on parent gauge directions;
- stationary exact hard reversing symmetry after the five-graviton resonance test;
- second kinetic Lorentz connection merely because `e_- != e_+`;
- raw cubic HDA/Møller coefficient equality as coordinate-invariant selector;
- arbitrary invertible augmented residual+boundary chart as automatically canonical/symplectic Born connection;
- ordinary CE/Jacobi closedness as sufficient for the restricted cubic readout image.

---

## P3 — QFT

Paused as a completion claim. No classical PASS is promoted to vacuum stability, unitarity, positive-energy Hilbert-space or soft-graviton consistency.
