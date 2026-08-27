# NSF v2 correction and the only Born-Janus structure it genuinely suggests: a fiber character on the future/past i0 pair

Date: 2026-08-27

## 1. Purpose

This note corrects the previous external cross-check against Kozameh–Depaola arXiv:2605.19764v2 and extracts only what the primary v2 source genuinely supports.

The important correction is conceptual:

\[
\boxed{\text{advanced reconstruction and retarded reconstruction in NSF describe the same GR metric.}}
\]

Therefore their pairing cannot by itself be the Born-Janus two-metric reconstruction. To obtain two physical readouts, Born-Janus would need an additional nontrivial action in the readout fiber.

## 2. What the v2 NSF paper actually supports

The primary v2 paper constructs third-order null-surface gravitational quantities by comparing future and past null-surface reconstructions. Its matching relation uses antipodal identification between future and past celestial data.

Status: `KNOWN_THEOREM` as a source-derived GR result.

The future/past contributions carry opposite boundary prescriptions and are combined into principal-value structures.

Status: `KNOWN_THEOREM` as a source-derived GR result.

The source explicitly treats the two reconstructions as reconstructions of the same spacetime metric, not as two physical metrics.

Status: `KNOWN_THEOREM` as a source-derived GR result.

The paper also fixes the homogeneous ambiguity by its matching prescription rather than adding an arbitrary independent homogeneous radiative solution.

Status: `KNOWN_THEOREM` as a source-derived GR result.

## 3. What the v2 paper does NOT support

The previous project note over-attributed a four-graviton tree amplitude formula to the third-order `delta a_3 delta a_3` sector of this paper. In the v2 source, that connected sector is classified as one-loop topology.

Status: `REFUTED` as a claim about this source.

Therefore the source cannot be used as the primary citation for

\[
\mathcal M_4\propto \frac{s^3}{tu}
\]

in the way previously stated.

The nonzero Einstein four-graviton tree amplitude remains `KNOWN_THEOREM` from independent amplitude theory, but not from this specific source attribution.

## 4. The denominator mismatch

The project Green decomposition used a spacetime hyperbolic Green operator with wave symbol

\[
D(k)=0
\]

on the characteristic cone, leading to

\[
G_S\sim \operatorname{PV}\frac1D,
\qquad
G_C\sim \delta(D).
\]

The NSF paired-cone denominators are instead affine null-generator denominators of the form

\[
\ell^-(z')\cdot K
\]

with opposite `i0` prescriptions.

Therefore the identification

\[
\boxed{\text{NSF paired-cone kernel}=G_S/G_C\text{ of the full spacetime wave operator}}
\]

is `REFUTED` as an exact statement.

The weaker structural comparison—opposite boundary prescriptions paired by future/past matching and yielding a principal-value object—remains valid.

Status: `PROVED_HERE` as a comparison of mathematical structure.

## 5. Same-geometry matching creates a new no-go for a naive Born-Janus import

Let

\[
\mathcal R_A[z],\qquad \mathcal R_R[z]
\]

be the advanced and retarded NSF reconstructions of one GR solution datum `z` after the paper's matching condition is imposed.

The source-derived statement is

\[
\boxed{\mathcal R_A[z]=\mathcal R_R[z]=g[z]}
\]

as reconstructions of the same spacetime metric, modulo the representation/coordinate maps used by the formalism.

Status: `KNOWN_THEOREM` in the scope of the NSF matching construction.

Therefore the naive Born-Janus ansatz

\[
g_+=\mathcal R_R[z],
\qquad
g_-=\tau^*\mathcal R_A[z]
\]

with no additional fiber transformation reduces to a pure deck/isometric reconstruction class.

But the project already proved that a pure deck gives only isometric readouts and is insufficient to generate the Janus physical sign structure.

Hence

\[
\boxed{\text{NSF future/past matching alone is insufficient as a Born-Janus completion.}}
\]

Status: `PROVED_HERE` by combining the source's same-metric statement with project no-go NG-022.

## 6. Minimal surviving import: add a nontrivial fiber character

The mathematically honest way to reuse the NSF future/past machinery is not to identify its two reconstructions with `g_+` and `g_-` directly, but to compose one branch with a nontrivial fiber map

\[
\boxed{\mathcal J_{fib}:\mathrm{Met}\to\mathrm{Met}}
\]

covering the deck/antipodal map.

Candidate structure:

\[
\boxed{
g_+[z]=\mathcal R_R[z],}
\]

\[
\boxed{g_-[z]=\mathcal J_{fib}[\tau^*\mathcal R_A[z]].}
\]

Since `\mathcal R_A` and `\mathcal R_R` describe the same underlying GR solution after matching, all physical Janus distinction must then reside in `\mathcal J_{fib}`.

Status: `PROVED_HERE` as a logical necessity for this import route.

The existence of a suitable nonlinear `\mathcal J_{fib}` with one gravitational phase space is `CONJECTURE`.

## 7. Linearized constraint on the fiber map

On the physical radiative Janus tangent we require

\[
D\mathcal J_{fib}|_0=-I
\]

while on pure gauge directions the one-parent Diff requirement gives the same gauge tangent on both readouts.

Therefore `D\mathcal J_{fib}` cannot be a full `-I` on the whole metric tangent space. It must distinguish physical odd directions from gauge directions.

Status: `PROVED_HERE` from prior project results BJ-C019/BJ-C077-style gauge covariance constraints.

This immediately rules out using the antipodal map itself as the entire fiber transformation.

Status: `REFUTED` for "antipodal map alone supplies the Janus sign".

## 8. The i0 pair admits a natural even/odd fiber weighting

The future/past NSF kernels use opposite prescriptions. Abstractly denote them

\[
K_+=\frac1{x+i0},
\qquad
K_-=\frac1{x-i0}.
\]

Then

\[
\boxed{K_{even}:=\frac12(K_++K_-)=\operatorname{PV}\frac1x,}
\]

\[
\boxed{K_{odd}:=\frac12(K_+-K_-)=-i\pi\delta(x).}
\]

Status: `KNOWN_THEOREM` (Sokhotski–Plemelj).

A nontrivial fiber character `chi=\pm1` can weight the matched future/past pair as

\[
\boxed{K_\chi:=\frac12(K_++\chi K_-).}
\]

Thus

\[
\chi=+1\Rightarrow K_\chi=\operatorname{PV}(1/x),
\]

\[
\chi=-1\Rightarrow K_\chi=-i\pi\delta(x).
\]

Status: `PROVED_HERE`.

This supplies a clean mathematical mechanism by which a fiber parity can exchange whether a given component is reconstructed from the principal-value/off-shell part or from the boundary/on-shell part.

## 9. Potential Born-Janus grading rule

Let the physical tangent decompose into fiber-character blocks

\[
\mathcal V=\mathcal V_{even}\oplus\mathcal V_{odd}.
\]

A candidate two-sheet reconstruction could assign

\[
\boxed{\chi=+1\ \text{to common/even blocks},}
\]

\[
\boxed{\chi=-1\ \text{to relative/odd blocks}.}
\]

Then the paired future/past kernel naturally produces different distributional components on the two blocks.

Status: `CONJECTURE` as a Born-Janus nonlinear reconstruction rule.

This is substantially more precise than the loose statement "advanced/retarded equals Janus" because it identifies exactly where the extra Janus structure must live: **in the fiber character multiplying the matched future/past pair**.

## 10. Relation to JSG grading

The project source review of JSG gives

\[
P^\mu\ \text{odd under PT},
\qquad
J^{\mu\nu}\ \text{even under PT}.
\]

Status: `SOURCE_JANUS`.

This suggests, but does not prove, that the nonlinear fiber character should be tied to the JSG/PT grading rather than chosen arbitrarily component by component.

Status: `CONJECTURE`.

A viable `\mathcal J_{fib}` must therefore pass simultaneously:

- physical linear odd tangent;
- identical gauge tangent;
- JSG asymptotic charge grading;
- Kerr `M->-M`, `J->J` benchmark;
- nonlinear common TT forcing;
- one-parent Diff/Lorentz equivariance.

## 11. Stronger interpretation of the NSF cross-check

The correct lesson from the NSF paper is not

> ordinary GR already has two physical advanced/retarded metrics.

That statement is `REFUTED`.

The correct lesson is:

\[
\boxed{\text{ordinary GR already provides a technically mature future/past matched reconstruction skeleton}.}
\]

Status: `KNOWN_THEOREM` in the source's own formalism.

Born-Janus would have to add a **new fiber/readout grading** on top of that skeleton while preserving the one underlying gravitational content.

Status: `PROVED_HERE` as the minimal logical requirement for this route.

## 12. Consequence for the oriented Green program

The history-level idea itself survives, but in a refined form:

\[
\boxed{\text{same parent GR solution / scattering datum}}
\]

feeds

\[
\boxed{\text{future/past matched reconstruction skeleton}}
\]

and only then a

\[
\boxed{\text{nontrivial Born-Janus fiber map}}
\]

produces the two physical readouts.

The pure retarded/advanced split alone is insufficient.

Status: `PROVED_HERE`.

## 13. New falsifier

The next calculation should not attempt another generic amplitude extraction from the NSF source. It should instead take one explicit NSF future/past pair with denominators

\[
(\ell\cdot K+i0)^{-1},
\qquad
(\ell\cdot K-i0)^{-1}
\]

and insert a candidate Born-Janus fiber sign `chi` determined from the linear/JSG grading.

Then test whether the resulting reconstructed physical block simultaneously:

1. has the required odd Janus linear tangent;
2. preserves the same gauge tangent;
3. does not cancel the standard GR hard amplitude on the parent physical sector;
4. produces no second independent radiative datum;
5. remains compatible with the common 2PM TT parity.

If no single geometrically meaningful fiber character can satisfy these conditions, the NSF-inspired history-level route is `REFUTED`.
