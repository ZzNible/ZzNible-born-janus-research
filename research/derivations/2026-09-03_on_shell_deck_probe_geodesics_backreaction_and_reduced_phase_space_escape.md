# On-shell deck probe geodesics, backreaction obstruction, and reduced-phase-space escape

**Date:** 2026-09-03

## Executive result

This pass tests the current Fork D directly:

> Can the second physical metric exist only after reduction / on the solution space and still support the Janus statement that minus matter follows its own geodesics?

The answer splits sharply between **probe motion** and **backreaction**.

1. **Probe theorem:** if an on-shell/history-dependent deck metric `g_-[z]` is held fixed while varying the minus matter variables, then ordinary minimal matter equations are obtained exactly. For a point particle, the worldline is an exact geodesic of `g_-`. History dependence in the gravitational argument does not by itself create a fifth force.

2. **Backreaction obstruction:** if `g_-` is defined only on the gravitational solution space, its differential is defined only on tangent linearized solutions. The parent gravitational Euler equation requires its derivative on arbitrary ambient variations. Therefore the minus stress source is not uniquely defined. Two ambient extensions agreeing on all solutions differ by a conormal term and produce different gravitational source equations.

3. **No contradiction with the probe theorem:** the ambiguity is invisible when varying the particle/matter field at fixed geometry; it appears only when varying the gravitational variables.

4. **Reduced-phase-space escape:** one can in principle define a fully reduced nonlocal theory in which the physical gravitational DOF are canonical variables and both `g_+` and `g_-` are reconstructed from them. Then the matter equations remain exactly minimal and the chain-rule backreaction is well defined on the reduced phase space. However the local Diff/HDA parent is no longer automatic; reconstructing such a parent is precisely the obstruction encountered in the earlier HDA no-go results.

Thus Fork D is **not merely a solution-generating curiosity**: it can support exact probe geodesics. But an on-shell deck alone is **not yet a complete coupled Janus theory**. It must be upgraded either to a fully reduced nonlocal variational theory or to an off-shell parent readout, and the latter route is where the local HDA obstructions recur.

---

## 1. Setup

Let `X_G` be an ambient gravitational history space and let

\[
\boxed{\mathrm{Sol}_G\subset X_G}
\]

be the solution space of the chosen one-parent gravitational problem in a fixed physical patch, modulo whatever boundary/gauge representative has been selected.

Assume there is an on-shell deck

\[
\boxed{\mathscr J:\mathrm{Sol}_G\to\mathrm{Met}(M)}
\]

and define

\[
\boxed{g_-[z]=\mathscr J[z]}
\]

for `z in Sol_G`.

This section does **not** assume that `mathscr J` already possesses an ambient off-shell extension to all of `X_G`.

---

## 2. Exact point-particle probe geodesic theorem

Take a minus-sector point particle of mass `m` with action

\[
\boxed{
S_p[x;z]
=-m\int d\lambda\,
\sqrt{-g^-_{\mu\nu}[z](x)\dot x^\mu\dot x^\nu}.
}
\]

When varying `x^mu(lambda)` at fixed gravitational history `z`, the metric `g_-[z]` is fixed.

The Euler-Lagrange equation is therefore the standard geodesic equation

\[
\boxed{
\ddot x^\mu
+\Gamma^\mu_{\alpha\beta}[g_-]\dot x^\alpha\dot x^\beta
=f(\lambda)\dot x^\mu,
}
\]

where the last term is the usual non-affine reparametrization term. In affine parametrization,

\[
\boxed{
\ddot x^\mu
+\Gamma^\mu_{\alpha\beta}[g_-]\dot x^\alpha\dot x^\beta
=0.
}
\]

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}
\]

with the application to an on-shell/history-dependent gravitational readout `PROVED_HERE`.

The key point is that no variation of the gravitational argument occurs in this probe variation.

Therefore:

\[
\boxed{
\texttt{REFUTED: gravitational history dependence of }g_-\texttt{ by itself necessarily produces a fifth force on a probe particle.}
}
\]

---

## 3. Field-theory version

Let a minus scalar field have the ordinary minimal action

\[
\boxed{
S_-[\psi_-;z]
=-\frac12\int d^4x\sqrt{|g_-|}
\left(g_-^{\mu\nu}\partial_\mu\psi_-\partial_\nu\psi_-+m^2\psi_-^2\right).
}
\]

Again vary `psi_-` at fixed `z`. Since `g_-[z]` is matter-independent in this variation,

\[
\boxed{
(\Box_{g_-}-m^2)\psi_-=0.
}
\]

Status: `PROVED_HERE`.

In the geometric-optics/WKB limit, the eikonal satisfies

\[
\boxed{g_-^{\mu\nu}k_\mu k_\nu=-m^2}
\]

and the rays follow the corresponding `g_-` geodesics.

Status: `KNOWN_THEOREM` / application `PROVED_HERE`.

Hence a history-dependent but matter-independent readout preserves own-sheet minimal propagation exactly at the probe level.

---

## 4. Where the problem actually enters: varying gravity

For a genuine coupled theory, the minus matter must backreact on the parent gravitational variables.

If an ambient differentiable readout existed, the variation would be

\[
\boxed{
\delta_z S_-
=\frac12\int d^4x\sqrt{|g_-|}\,T_-^{\mu\nu}\delta g^-_{\mu\nu}
}
\]

with

\[
\boxed{\delta g_-=D\mathscr J_z[\delta z].}
\]

Then the parent source would be

\[
\boxed{
J_-
=(D\mathscr J_z)^\dagger T_-.
}
\]

Status: `PROVED_HERE`.

But if `mathscr J` is defined only on `Sol_G`, then

\[
\boxed{
D\mathscr J_z:T_z\mathrm{Sol}_G\to T_{g_-}\mathrm{Met}(M)
}
\]

exists only on tangent linearized solutions.

A parent Euler-Lagrange equation, by contrast, is obtained from arbitrary compactly supported ambient variations

\[
\delta z\in T_zX_G.
\]

Therefore the on-shell derivative is insufficient to define the parent gravitational source.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 5. Conormal ambiguity theorem

Assume locally that the gravitational solution space is regular and can be represented as

\[
\boxed{\mathrm{Sol}_G=\{z:\mathcal E[z]=0\}.}
\]

Let `J_0` and `J_1` be two ambient extensions of the same on-shell deck. Then

\[
\boxed{J_1-J_0=0\quad\text{on }\mathrm{Sol}_G.}
\]

At a regular solution their differential difference annihilates all tangent linearized solutions:

\[
\boxed{
D(J_1-J_0)_z[\delta z]=0
\quad\forall\delta z\in T_z\mathrm{Sol}_G.
}
\]

Thus the difference lies in the conormal space

\[
\boxed{N_z^*\mathrm{Sol}_G.}
\]

Status: `KNOWN_THEOREM` / regular-submanifold fact.

Locally, the conormal is generated by the adjoint linearized residuals, so schematically

\[
\boxed{
D J_1-D J_0
=A\,D\mathcal E
}
\]

for an appropriate operator `A`.

Status: `PROVED_HERE` in the regular local representation.

The corresponding minus gravitational sources differ by

\[
\boxed{
\Delta J_-
=(D\mathcal E)^\dagger A^\dagger T_-.
}
\]

Status: `PROVED_HERE`.

Therefore two theories can have exactly the same on-shell deck metric and exactly the same probe geodesics while possessing different gravitational backreaction equations.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 6. Probe geodesics do not determine the gravitational source

Sections 2–5 imply the separation

\[
\boxed{
\text{worldline/matter variation at fixed }z
\neq
\text{gravitational variation at fixed matter}.
}
\]

The first requires only the value of `g_-[z]` on the chosen solution.

The second requires an ambient derivative of the readout.

Status: `PROVED_HERE`.

Consequently:

\[
\boxed{
\text{exact own-sheet probe geodesics are compatible with an underdetermined backreaction law.}
}
\]

Status: `PROVED_HERE`.

This is why a successful geodesic benchmark cannot by itself establish a completed Janus field theory.

---

## 7. Matter-dependent deck and genuine fifth-force terms

Suppose instead that the physical readout depends directly on a dynamical matter functional,

\[
\boxed{g_-=g_-[z,Q[\psi_-]].}
\]

Then variation of the minus matter field gives

\[
\delta_{\psi_-}S_-
=
\left.\delta_{\psi_-}S_-\right|_{g_-\,fixed}
+
\frac12\left\langle T_-,
\frac{\partial g_-}{\partial Q}\,DQ[\delta\psi_-]
\right\rangle.
\]

Status: `PROVED_HERE`.

The second term is a nonminimal self-coupling and generically modifies the minimal matter equation / geodesic limit.

Status: `PROVED_HERE` generically.

Exception: if `Q` is a superselected external label held fixed under the allowed local matter variations, the extra term can vanish. But then `Q` is not functioning as an ordinary dynamical matter variable in the variational problem.

Status: `PROVED_HERE`.

Thus the earlier matter-charge route `D=-\kappa P/3` is not automatically fatal for probes, but treating `P` as an actual varied matter momentum makes strict minimality non-generic.

---

## 8. Integrating out gravity: self-force is not the same as failure of minimal coupling

Even in ordinary GR, integrating out the gravitational field to obtain a worldline-only effective action generates nonlocal self-interaction terms at finite mass ratio.

Status: `KNOWN_THEOREM`.

The same is true here. If the parent gravitational variables are solved as functionals of the matter histories and substituted back,

\[
\boxed{z=z_*[\psi_+,\psi_-],}
\]

then

\[
S_{eff}[\psi_+,\psi_-]
=S[z_*[\psi],\psi]
\]

is generally nonlocal and its finite-backreaction equations contain self-force/radiation-reaction corrections.

Status: `KNOWN_THEOREM` / application.

This does **not** contradict exact geodesic motion in the strict probe limit.

Status: `PROVED_HERE`.

Therefore any claimed “fifth force” must be distinguished from ordinary gravitational self-force induced after integrating out the field.

---

## 9. Fully reduced phase-space escape

There is one mathematically coherent way to avoid the ambient-extension ambiguity altogether: work directly on the reduced physical phase space.

Let

\[
\boxed{(\mathcal P_{red},\Omega_{red})}
\]

be the physical gravitational phase space after constraints and gauge have been solved.

Suppose two metric reconstructions are defined as functions of the reduced gravitational state,

\[
\boxed{g_+=\mathscr E_+[y],\qquad g_-=\mathscr E_-[y],\qquad y\in\mathcal P_{red}.}
\]

Then an ordinary reduced Hamiltonian/action can be written schematically as

\[
\boxed{
S_{red}
=S_G^{red}[y]
+S_m^+[\mathscr E_+[y],\psi_+]
+S_m^-[\mathscr E_-[y],\psi_-].
}
\]

Status: `CONJECTURE` as an architecture; the variation statements below are exact if such an action exists.

Now `D\mathscr E_\pm` is defined on all physical gravitational variations `delta y`, so the chain-rule source is unambiguous on `P_red`.

Status: `PROVED_HERE`.

Variation of each matter sector at fixed `y` remains exactly minimal, hence own-sheet geodesics are preserved.

Status: `PROVED_HERE`.

Thus a **reduced nonlocal Born-Janus theory** is not ruled out by the probe/backreaction argument.

---

## 10. Cost of the reduced escape

The reduced construction solves the conormal ambiguity by removing the constraint-normal directions entirely.

But it no longer automatically provides:

- a local spacetime action;
- a manifest parent Diff/Lorentz symmetry;
- a local hypersurface-deformation algebra;
- a standard local Cauchy formulation;
- an obvious covariant quantization.

Status: `PROVED_HERE` as a structural statement.

To claim equivalence to a local covariant parent theory, one would have to construct a lift whose constraints close.

Status: `PROVED_HERE`.

The earlier first-gradient cone theorem and 2PM mixed-stress theorem show that precisely this local lift is obstructed for the tested regular matter-independent classes.

Status: previously `PROVED_HERE` / relevant lifts `REFUTED`.

Therefore the reduced theory is a **genuine remaining mathematical escape**, but not yet a completion of the original local Cartan/Holst target.

Status: `CONJECTURE`.

---

## 11. Solution-space / reduced-phase-space distinction

For a well-posed gauge theory, covariant solution space modulo gauge and canonical reduced phase space are locally equivalent descriptions of the physical DOF once boundary data are specified.

Status: `KNOWN_THEOREM` under the usual regularity assumptions.

However there is a crucial difference for the present problem:

- an **on-shell deck value** gives only `g_-(y)` at the physical state;
- a **differentiable reduced reconstruction** gives `g_-(y)` on an open neighborhood in `P_red` and therefore its physical derivative.

Status: `PROVED_HERE`.

Thus upgrading Fork D from “solution-generating map” to a coupled reduced theory requires more than assigning a partner metric to each isolated solution. It requires a smooth reconstruction over an open physical phase-space patch.

Status: `PROVED_HERE`.

---

## 12. A useful falsifier for the deck branch

Let the on-shell deck be known on a family of physical solutions. Vary the physical boundary/scattering data within that family.

If the resulting map

\[
\boxed{y\mapsto g_-[y]}
\]

fails to be single-valued or differentiable on an open reduced physical patch, then the reduced Born-Janus action of Section 9 cannot exist in the ordinary variational sense.

Status: `PROVED_HERE`.

If it is smooth, the next object to compute is its reduced derivative

\[
\boxed{D\mathscr E_-:T_y\mathcal P_{red}\to T_{g_-}\mathrm{Met}(M).}
\]

That derivative predicts the physical chain-rule source without choosing an ambient constraint-normal extension.

Status: `PROVED_HERE`.

This gives a concrete constructive target.

---

## 13. Application to the exact radiation fold

For the reduced canonical radiation benchmark, the physical pair is

\[
\boxed{(D,\tau)}
\]

with

\[
\Omega_{red}=-\frac3\kappa dD\wedge d\tau.
\]

The sheet involution is

\[
\boxed{(D,\tau)\mapsto(-D,\tau).}
\]

Status: `PROVED_HERE`.

The corresponding homogeneous metric reconstruction is

\[
\boxed{q_\pm(t;D,c)= (t-c)^2\pm D,}
\]

with `c` a gauge/boundary synchronization parameter rather than the conjugate physical phase.

Status: `PROVED_HERE`.

Hence the radiation family **does** define a smooth physical deck in the charge direction.

Status: `PROVED_HERE`.

But to produce a fully reduced coupled theory one must specify how the relational phase `tau` and the inhomogeneous graviton modes enter the metric reconstruction. The homogeneous formula alone is insufficient.

Status: `PROVED_HERE`.

---

## 14. Relation to the historical two-geodesic claim

The Janus phenomenological requirement that positive and negative sectors follow the geodesics of their respective metrics can therefore survive in two logically distinct senses:

### Probe/on-shell sense

Given a solved pair `(g_+,g_-)`, each matter probe is minimally propagated in its assigned metric.

Status: `PROVED_HERE` as a mathematically consistent construction.

### Fundamental coupled-action sense

Both sectors arise from one variational theory and their stresses backreact consistently through the parent constraints.

Status: **not established** by an on-shell deck alone.

A smooth reduced action could realize it (`CONJECTURE`), whereas a regular local parent lift is obstructed in the classes already tested (`REFUTED` for those classes).

This distinction should be kept explicit in all future claims.

---

## 15. Result of the Fork D test

Fork D asked whether an on-shell/reduced second metric is merely a solution-generating map with no matter-sector dynamics.

The answer is:

\[
\boxed{\text{No at probe level: it supports exact own-sheet geodesics.}}
\]

Status: `PROVED_HERE`.

But:

\[
\boxed{\text{Yes as a warning for backreaction: an on-shell value alone is not a complete coupled theory.}}
\]

Status: `PROVED_HERE`.

The minimal upgrade required is

\[
\boxed{
\text{on-shell deck}
\longrightarrow
\text{smooth reconstruction on an open reduced physical phase space}.
}
\]

Status: `PROVED_HERE` as a requirement for an ordinary reduced variational theory.

---

## 16. Architectural consequence

The no-go accumulation suggests splitting the project into two layers:

\[
\boxed{
\textbf{Layer I: reduced Born-Janus geometry}
}
\]

with one physical gravitational phase space and an anti-symplectic/boundary deck defining two metric reconstructions over the reduced physical state space;

and

\[
\boxed{
\textbf{Layer II: local covariant lift problem}
}
\]

asking whether Layer I admits a Cartan/Holst parent with one HDA and two independent minimal matter sectors.

Status: `CONJECTURE` as the proposed research architecture.

Layer I may be mathematically coherent even if Layer II has a no-go.

This distinction could be useful to Jean-Pierre Petit because it separates:

- what is required for two-sheet classical phenomenology and exact probe geodesics;
- what is additionally required for a fundamental local field theory.

---

## 17. Next decisive calculation

The next constructive test should be performed directly on **reduced physical perturbation data**, not on another ambient local ansatz.

Use the hard Moller construction plus the radiation zero-mode charge as two known patches and ask whether they can be assembled into a single differentiable reduced reconstruction

\[
\boxed{
\mathscr E_-:\mathcal P_{red}^{grav}\to\mathrm{Met}(M)
}
\]

with:

1. odd hard graviton tangent;
2. even gauge/frame directions after reconstruction;
3. exact radiation charge fold on the zero mode;
4. Kerr grading `(M,J)->(-M,J)` on the stationary asymptotic sector;
5. no second independent homogeneous/TT canonical pair.

If these sectoral differentials are incompatible on overlaps, Layer I itself fails.

If they are compatible, one obtains a genuine reduced Born-Janus geometry even if the later local covariant lift remains impossible.

That overlap/integrability test is now the cleanest positive construction target.