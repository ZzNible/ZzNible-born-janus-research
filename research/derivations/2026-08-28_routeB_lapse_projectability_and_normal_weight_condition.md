# Route-B lapse projectability: bare nonlocal geometric-K readout fails, and a normal-weight completion is mandatory

Date: 2026-08-28

## 1. Purpose

The preceding matter-degree pass refuted the **strict additive canonical Route A**

\[
C=C_G+C_+[z,m_+]+C_-[z,m_-]
\]

as a complete scalar generator once the common momentum-dependent readout has

\[
G_{3,pp}\neq0.
\]

The remaining obvious minimal alternative is Route B: interpret the momentum-dependent common readout as a function of the **geometric normal velocity / extrinsic curvature**, perform the Legendre transform, and use the forced source-quadratic Legendre term.

This note tests that minimal Route B before attempting detailed coefficient matching.

The result is a sharp negative statement:

> a bare spatially nonlocal geometric-K readout, with no explicit normal/lapse/frame completion, generically destroys local lapse projectability. The Legendre transform contains ratios of the lapse at different spatial points and is not affine in an arbitrary lapse field.

For the hard `G3` readout this obstruction is present because `G3_pp` is spatially pseudodifferential/nonlocal.

A second result gives the minimal repair condition:

> the velocity derivative of a nonlocal readout must acquire an explicit lapse-weight conjugation, at leading order
>
> \[
> B_N=M_N^{-1}\,\bar B\,M_N,
> \]
>
> or a geometrically equivalent descriptor/frame transport.

Thus a bare Route B is refuted, but a **normal-redressed/projectable Route B** remains open. This brings Route A and Route B to the same real frontier: constructing one admissible parent normal moment map.

## 2. Geometric normal velocity

Suppress shifts temporarily; their state-dependent transport is a separate spatial-Diff block already controlled on the regular patch.

Let the gravitational configuration be `q^A(x)` and define the geometric normal velocity

\[
\boxed{
u^A(x):=\frac{\dot q^A(x)}{N(x)}}
\]

(up to the conventional factor `2` and the standard subtraction of `L_{N^i}q`).

The vacuum quadratic kinetic Lagrangian can be written schematically as

\[
\boxed{
L_G
=\frac12\int d^3y\,N(y)\,
\nu^A(y)\,\mathsf M_{AB}(y)\,\nu^B(y)
+\cdots
}
\]

on a regular block.

Status: `KNOWN_THEOREM` / standard ADM Legendre structure, with normalization suppressed.

The vacuum momentum is therefore local in the normal velocity,

\[
\boxed{
p_A=\mathsf M_{AB}\nu^B.}
\]

## 3. Nonlocal common readout

Let the common nonlinear spatial readout be

\[
K^a(x)=K^a[q,p]
\]

and reinterpret it geometrically by replacing `p=M nu`.

Its derivative with respect to the normal velocity is the kernel

\[
\boxed{
B^a{}_A(x,y)
:=\frac{\delta K^a(x)}{\delta\nu^A(y)}.
}
\]

For the hard Born-Janus candidate

\[
K^a=\frac{\delta G_3}{\delta p_a},
\]

so on the regular TT block

\[
\boxed{
B\sim G_{3,pp}\,\mathsf M.
}
\]

Status: `PROVED_HERE` by the chain rule.

The earlier Holst/projectability pass established that the hard `G3` normal-form kernel is instantaneous in time but **spatially pseudodifferential**, with Fourier denominators

\[
\Omega_{123}=\sigma_1|k_1|+\sigma_2|k_2|+\sigma_3|k_3|.
\]

Hence `G3_pp`, and therefore `B`, is generically not supported only on `x=y`.

Status: prior `PROVED_HERE` on the nonresonant hard sector.

## 4. Matter response to the common readout

At first order in the metric response, write the common matter contribution as

\[
\boxed{
L_m^{(K)}[N]
=\int d^3x\,N(x)\,S_a(x)K^a(x),
}
\]

where, in the orientation-neutral notation,

\[
S_a=\Pi_{+a}+\chi\Pi_{-a}.
\]

The exact sign convention is irrelevant to the lapse-projectability argument.

Status: `PROVED_HERE` as the response-linear expansion.

Because

\[
\frac{\delta\nu^A(y)}{\delta\dot q^B(z)}
=\frac{1}{N(y)}\delta^A_B\delta(y,z),
\]

the matter-induced shift of the momentum is

\[
\boxed{
\mathfrak a_A(y;N)
=\frac1{N(y)}
\int d^3x\,N(x)\,
S_a(x)B^a{}_A(x,y).
}
\]

Status: `PROVED_HERE` by direct functional differentiation.

This formula is the key test.

## 5. Local readout: lapse cancels

If the velocity derivative is ultralocal,

\[
B^a{}_A(x,y)
=b^a{}_A(x)\delta(x,y),
\]

then

\[
\boxed{
\mathfrak a_A(y;N)
=S_a(y)b^a{}_A(y),
}
\]

and all lapse factors cancel.

The subsequent Legendre transform has the ordinary ADM form

\[
H[N]=\int d^3x\,N(x)\mathcal C(x).
\]

Status: `PROVED_HERE`.

This is why a local dependence on extrinsic curvature does not automatically destroy lapse linearity.

## 6. Nonlocal readout: lapse ratios survive

For a genuinely nonlocal kernel the momentum reaction is instead

\[
\mathfrak a_A(y;N)
=\int d^3x\,
\frac{N(x)}{N(y)}
S_a(x)B^a{}_A(x,y).
\]

Thus it depends on the **spatial profile of the lapse** rather than only on the canonical data.

Status: `PROVED_HERE`.

Expanding the Legendre transform around the vacuum map gives the forced quadratic term

\[
\boxed{
H_{Leg}^{(2)}[N]
=\frac12\int d^3y\,N(y)\,
\mathfrak a_A(y;N)
(\mathsf M^{-1})^{AB}(y)
\mathfrak a_B(y;N)
}
\]

up to the fixed ADM normalization.

Status: `PROVED_HERE` by the same regular Legendre expansion used in the previous Route-B note.

Substituting the nonlocal reaction yields

\[
\boxed{
\begin{aligned}
H_{Leg}^{(2)}[N]
=\frac12\int d^3x\,d^3x'\,d^3y\,
\frac{N(x)N(x')}{N(y)}\;
&S_a(x)B^a{}_A(x,y)\\
&\times(\mathsf M^{-1})^{AB}(y)
B^b{}_B(x',y)S_b(x').
\end{aligned}
}
\]

Status: `PROVED_HERE`.

Under a **global** rescaling `N -> lambda N` this expression is homogeneous of degree one, but for a spatially varying lapse it is not an affine functional of `N`.

This distinction is essential: global time-reparametrization homogeneity is weaker than local refoliation invariance.

## 7. Explicit two-support counterexample

Take a kernel with one off-diagonal matrix element connecting two disjoint small regions `U_1` and `U_2`, and choose the source support in `U_1` while the velocity index is supported in `U_2`.

Then a nonzero contribution to the Legendre term has the schematic dependence

\[
\boxed{
H_{Leg}^{(2)}[N]\supset
c\,\frac{N_1^2}{N_2},
\qquad c\neq0,
}
\]

where `N_1,N_2` are approximately constant lapse values on the two supports.

Its Hessian in lapse space is nonzero:

\[
\boxed{
\frac{\partial^2}{\partial N_1^2}
\left(c\frac{N_1^2}{N_2}\right)
=\frac{2c}{N_2}\neq0.
}
\]

Status: `PROVED_HERE`.

Therefore a generic off-diagonal `B(x,y)` makes the canonical Hamiltonian non-affine in the local lapse.

## 8. Why this is a scalar-constraint obstruction

For an ordinary Diff-invariant metric theory in ADM form, lapse and shift are nondynamical multipliers of first-class Hamiltonian and momentum constraints. In particular the canonical action is affine in the lapse,

\[
\boxed{
H[N]=\int N\mathcal C,
}
\]

before gauge fixing.

Status: `KNOWN_THEOREM` / Dirac-ADM formulation of generally covariant metric dynamics.

If the canonical Hamiltonian instead contains generic terms such as

\[
\frac{N(x)N(x')}{N(y)},
\]

variation with respect to `N(y)` does not impose one lapse-independent local scalar constraint; it generically determines or constrains the lapse profile itself.

Status: `PROVED_HERE` as a Dirac-Bergmann consequence of non-affine multiplier dependence.

Thus the bare nonlocal geometric-K completion is not a projectable one-scalar-constraint parent.

## 9. Application to the hard G3 Route B

Since the hard `G3_pp` kernel is spatially pseudodifferential, the induced velocity kernel

\[
B\sim G_{3,pp}\mathsf M
\]

has off-diagonal spatial support.

Therefore the Route-B construction

\[
\boxed{
\text{physical spatial readout}
=\mathscr E[q,K_{geom}]
}
\]

with no explicit lapse/normal/frame redressing generically produces the non-affine lapse structure derived above.

Hence the **bare Route B** is

\[
\boxed{\texttt{REFUTED}}
\]

as a locally refoliation-projectable completion of the hard nonlocal `G3` readout.

Scope of the refutation:

1. spatially nonlocal `D_{K_geom}K`;
2. arbitrary spatially varying lapse;
3. no explicit lapse/normal/embedding dependence in the nonlocal readout kernel;
4. no additional auxiliary normal-frame variables whose elimination restores affine lapse dependence.

This does not refute a normal-redressed Route B.

## 10. Independent check: the pure-TT Legendre square cannot cancel the leading scalar residue

Even if one freezes the lapse to a convenient profile and temporarily ignores Section 9, the earlier unreduced flat benchmark gives

\[
\boxed{
\{C_H^{(1)}[N],H_{Leg,\times}^{TT}[M]\}=0
}
\]

for a Legendre term constructed only from TT variables.

The reason is the orthogonality

\[
\int
(\partial_i\partial_jN-\delta_{ij}\Delta N)
Y_{TT}^{ij}=0.
\]

Status: prior `PROVED_HERE`.

But the cross-Hessian residue

\[
\mathcal R_{G_{pp}}[N,M]
\]

is generically nonzero.

Therefore the pure hard-TT Legendre square is not the missing scalar completion even before the lapse-projectability problem is considered.

Status: `PROVED_HERE`.

Route B needs scalar/normal/off-section information absent from the reduced TT `G3` data.

## 11. Minimal normal-weight condition for a nonlocal rescue

The momentum shift

\[
\mathfrak a_A(y;N)
=\frac1{N(y)}
\int N(x)S_a(x)B_N^a{}_A(x,y)
\]

will be independent of the arbitrary lapse profile for **all** source responses `S` if, at leading order, there exists an `N`-independent kernel `\bar B` such that

\[
\boxed{
\frac{N(x)}{N(y)}B_N(x,y)=\bar B(x,y).
}
\]

Equivalently,

\[
\boxed{
B_N(x,y)
=\frac{N(y)}{N(x)}\bar B(x,y).
}
\]

In operator notation, with `M_N` multiplication by the lapse,

\[
\boxed{
B_N=M_N^{-1}\bar B\,M_N.
}
\]

Status: `PROVED_HERE` as a sufficient condition, and necessary pointwise for arbitrary independent source profiles on every kernel support component in this response-linear benchmark.

This is a nontrivial normal-weight covariance law. A lapse-independent nonlocal kernel cannot satisfy it for arbitrary `N` unless its off-diagonal support vanishes.

Status: `PROVED_HERE`.

## 12. Infinitesimal form and relation to the previous commutator residue

Write

\[
N=1+n,
\qquad |n|\ll1.
\]

Then

\[
B_N
=(1-n)\bar B(1+n)+O(n^2),
\]

so

\[
\boxed{
\delta_n B
=[\bar B,n].
}
\]

Status: `PROVED_HERE`.

For the hard readout `\bar B\sim G_{3,pp}`, this is exactly the algebraic type already seen in the leading scalar residue, whose operator core is

\[
\boxed{
N\,G_{3,pp}\,M
-M\,G_{3,pp}\,N.
}
\]

Status: `PROVED_HERE` as a structural identification.

This does **not** yet prove that the normal-weight completion cancels the full scalar bracket: the branch lapse/normal readout, source responses and off-section scalar/longitudinal variables must all be varied consistently. But it shows that the projectability repair is not unrelated to the previous FP clock repair; both are controlled by commutators of the nonlocal readout kernel with local normal weights.

Status of the proposed full identification: `CONJECTURE`.

## 13. Architectural consequence

We now have two precise minimal failures:

### Strict canonical Route A

\[
C=C_G+C_+[z,m_+]+C_-[z,m_-]
\]

with no mixed constraint completion is `REFUTED` by independent matter-degree grading.

### Bare geometric Route B

A spatially nonlocal `K_geom` readout with no lapse/normal/frame completion is `REFUTED` by local lapse non-projectability, and its pure-TT Legendre square cannot cancel the leading scalar residue.

Therefore the actual remaining route is not meaningfully “A versus B” at this stage. Both require a common extra object:

\[
\boxed{
\text{a projectable normal/lapse/frame completion of the nonlocal readout.}
}
\]

It must:

1. keep exactly one gravitational canonical pair;
2. preserve affine lapse/shift dependence after the full Legendre transform;
3. produce the required source-bilinear off-section scalar terms;
4. reduce on the physical gauge section to matter-independent readout metrics `g_\pm=E_\pm[z]`;
5. implement the opposite normal orientation character between sheets;
6. satisfy the state-dependent geometric pull-over identities.

Status: `PROVED_HERE` as the minimal requirement set following from the two no-go results.

## 14. New strongest local falsifier

The next calculation should no longer start from another arbitrary clock counterterm.

Instead construct the **normal-weighted extension** of the hard readout derivative,

\[
B_N=M_N^{-1}\bar B M_N
\]

as the leading candidate, combine it with the proper-future branch-normal character and the geometric state-dependent pull-over, and then derive the complete source-quadratic canonical scalar by Legendre transformation.

The decisive test is whether that construction simultaneously gives:

\[
\boxed{
\delta_N^2H_{can}=0
}
\]

(affine lapse projectability) and

\[
\boxed{
\{C[N],C[M]\}
=D[\beta(N,M)]+G[\lambda(N,M)]
}
\]

through the known `G3_pp`, `omega` and mixed York orders.

If the same normal-weighted extension achieves both without new canonical data, it would be the first genuinely parent-level Route-A/B bridge found in the project.

If it cannot, the remaining one-phase-space completion class becomes much narrower.