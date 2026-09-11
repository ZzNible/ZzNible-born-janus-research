# Janus dust/radiation source factor as an isotropic normal readout Jacobian — 30-iteration pass

**Date:** 2026-09-11

## Executive result

The 2021 Janus preprint uses common-time FLRW metrics with unit temporal coefficients, while its cross-source factors satisfy

\[
V_{dust}=1,
\qquad
V_{rad}=\frac ba
\]

for the plus equation (and reciprocally on the minus side).  The previous project audit correctly concluded that `V=b/a` is **not** the physical lapse ratio in that displayed gauge; it is a target factor in the cross-source pull-over.

This pass derives the most general **matter-independent, homogeneous-isotropic, linear chain-rule source map** compatible with both published endpoints.

Let

\[
x:=\frac ba.
\]

At fixed gravitational/readout state, a matter-independent metric reconstruction produces a source map linear in the own-sheet stress tensor:

\[
T_-\longmapsto (Dg_-)^\dagger T_-.
\]

After factoring the four-volume ratio `J_4=x^3`, isotropy implies that its scalar/normal projection on a comoving perfect fluid can only be of the form

\[
\boxed{
\Upsilon[T]
=A(x)\,\rho+B(x)\,p.
}
\]

There are only two scalar stress invariants in the homogeneous isotropic sector: the normal energy density `rho` and the spatial trace `3p`.

The Janus dust endpoint fixes

\[
A=1.
\]

The radiation endpoint `p=rho/3`, `Upsilon_rad=x rho` then fixes

\[
B=3(x-1).
\]

Hence the unique universal isotropic linear source map matching **both** source-audited endpoints is

\[
\boxed{
\Upsilon[T]
=\rho+3\left(\frac ba-1\right)p.
}
\]

For a constant equation of state `p=w rho`, this predicts

\[
\boxed{
\Upsilon_w^{chain}
=1+3w\left(\frac ba-1\right).
}
\]

This exactly gives `1` for dust and `b/a` for radiation.

It also corrects an earlier extrapolation.  The algebraic source-collapse target

\[
\left(\frac ba\right)^{3w}
\]

agrees with the two special endpoints `w=0,1/3`, but for generic `w` it is **not** affine in `w`.  A fixed matter-independent linear stress pullback cannot produce that power law for a continuum of equations of state unless `a=b` or the reconstruction/source map itself becomes matter/EOS dependent.

Therefore:

\[
\boxed{
\texttt{REFUTED: }\Upsilon_w=(b/a)^{3w}
\texttt{ is the universal matter-independent chain-rule prediction for arbitrary }w.
}
\]

Only the dust and radiation values remain Janus source benchmarks; the universal one-parent linear extension through perfect-fluid stress space is the affine formula above.

A concrete off-shell normal readout derivative realizing this source map can be written.  In the convention

\[
\delta S_m
=\frac12\int\sqrt{-g_-}\,T_-^{\mu\nu}\delta g^-_{\mu\nu},
\]

choose a parent normal/lapse variation `delta n` whose minus-readout response on the homogeneous section is

\[
\boxed{
\delta_n g^-_{00}=-2\,\delta n,
\qquad
\delta_n g^-_{ij}=2\left(1-\frac ba\right)\delta n\,g^-_{ij},
\qquad
\delta_n g^-_{0i}=0.
}
\]

Then the induced Hamiltonian/source coefficient is proportional to

\[
\rho-3\left(1-\frac ba\right)p
=\rho+3\left(\frac ba-1\right)p.
\]

Thus the published radiation factor can coexist with **unit physical lapse values** on the solution: what is nontrivial is the **off-shell normal Jacobian of the readout**, not the on-shell lapse ratio.

This turns the radiation benchmark into a precise geometric boundary condition for the one-parent completion:

\[
\boxed{
J_4^{-1}\Pi_{normal}(Dg_-)^\dagger T_-
=\rho+3(x-1)p
}
\]

on the homogeneous isotropic source sector, with the overall Janus orientation sign handled separately.

In inverse/dynamic-soldering language, for spatial FLRW blocks `g_+=a^2 gamma`, `g_-=b^2 gamma`, the positive spatial soldering scalar is `s_s=ab`.  Under the sufficient representative above, at fixed `a` under the parent normal multiplier variation,

\[
\boxed{
\delta_n\log s_s
=1-\frac ba.
}
\]

Therefore the dust/radiation source laws provide an explicit **constraint-normal soldering derivative target** which was not determined by on-shell FLRW histories, inverse-soldering kinematics, or local nonzero-mode HDA closure.

This is exactly the kind of extra physical datum needed after the new theorem that local HDA does not select the physical/off-shell readout jets.

One important limitation remains.  The regular York/full-FP construction proved in the local HDA program uses a fixed nonzero-mode/boundary prescription.  The exactly homogeneous FLRW sector is a global/zero-spatial-momentum sector and its normal gauge normalization is not fixed by those nonzero-mode theorems alone.  The radiation target must therefore be imposed/tested in the **homogeneous/global normal extension**, not inferred by continuity from the local `k != 0` projector.

This means the old open quantity `upsilon_1^ref` should be reformulated: the correct test is to construct the independently normalized homogeneous normal extension and determine whether its isotropic adjoint Jacobian has the pressure coefficient required above.  Simply applying the local `Delta^{-1}` York formula at `k=0` is not legitimate.

---

## Iteration 1 — Source-audited Janus endpoints

The 2021 Janus construction gives, in the common-time FLRW sector,

\[
\boxed{\Upsilon_{dust}=1,\qquad\Upsilon_{rad}=x=b/a.}
\]

Here `Upsilon` denotes the scalar remaining after the four-volume ratio `J_4=x^3` is factored from the plus cross source.

**Status:** `SOURCE_JANUS` for `V_dust=1,V_rad=b/a`; the source-map dictionary is previous `PROVED_HERE`.

---

## Iteration 2 — Keep the published lapse statement separate

The displayed FLRW metrics use one chronological marker and unit lapse magnitude on both sheets.

Therefore

\[
\boxed{|N_-|/|N_+|=1}
\]

in that solution gauge.

**Status:** previous `PROVED_HERE` from the `SOURCE_JANUS` metric ansatz.

Thus `Upsilon_rad=x` is not an on-shell physical lapse ratio.

---

## Iteration 3 — Chain-rule linearity

For a matter-independent reconstruction

\[
g_-=g_-[z],
\]

the variational cross-source operator is

\[
\boxed{\mathcal J_z=(Dg_-[z])^\dagger.}
\]

At fixed `z`, `mathcal J_z` is linear in the source covector/stress tensor.

**Status:** `PROVED_HERE` / Fréchet chain rule.

---

## Iteration 4 — Homogeneous isotropy reduces the scalar source space to two coefficients

A comoving perfect fluid has

\[
T^{\mu\nu}=\rho n^\mu n^\nu+p q^{\mu\nu}.
\]

Any homogeneous-isotropic scalar linear functional of `T` is therefore

\[
\boxed{A\rho+Bp.}
\]

**Status:** `PROVED_HERE` by the `O(3)` isotropy decomposition.

---

## Iteration 5 — Dust fixes the normal coefficient

For dust `p=0` and the source target is `Upsilon=1`.

Therefore

\[
\boxed{A=1.}
\]

**Status:** `PROVED_HERE` from the `SOURCE_JANUS` dust endpoint.

---

## Iteration 6 — Radiation fixes the pressure coefficient

For radiation

\[
p=\rho/3
\]

and the source target is `x rho`.

Thus

\[
\rho+\frac{B}{3}\rho=x\rho,
\]

so

\[
\boxed{B=3(x-1).}
\]

**Status:** `PROVED_HERE` from the `SOURCE_JANUS` radiation endpoint.

---

## Iteration 7 — Unique universal isotropic source map

Combining Iterations 5–6,

\[
\boxed{
\Upsilon[T]=\rho+3(x-1)p.}
\]

**Status:** `PROVED_HERE` under matter-independent linearity and homogeneous isotropy.

This is unique on the perfect-fluid scalar subspace.

---

## Iteration 8 — Universal constant-`w` prediction

For

\[
p=w\rho,
\]

one obtains

\[
\boxed{
\Upsilon_w^{chain}=1+3w(x-1).}
\]

**Status:** `PROVED_HERE` under the same assumptions.

---

## Iteration 9 — Check the two source-audited endpoints

For `w=0`,

\[
\Upsilon_0=1.
\]

For `w=1/3`,

\[
\Upsilon_{1/3}=1+(x-1)=x.
\]

**Status:** `PROVED_HERE`.

Thus one single matter-independent tensor source map can reproduce both published endpoints; no EOS-switching metric law is mathematically required by those two cases.

---

## Iteration 10 — Compare with the old barotropic source-collapse power law

The previous algebraic collapse target was

\[
\Upsilon_w^{pow}=x^{3w}.
\]

For generic `x != 1`, this is nonlinear in `w`, whereas a fixed linear stress map is affine in `w`.

Therefore equality for a continuum of `w` would require an EOS-dependent source map or a degenerate special case.

**Status:** `PROVED_HERE`.

---

## Iteration 11 — Explicit refutation of the universal power-law interpretation

For example at `w=1`,

\[
\Upsilon_1^{chain}=3x-2,
\qquad
\Upsilon_1^{pow}=x^3.
\]

Their difference is

\[
x^3-3x+2=(x-1)^2(x+2),
\]

which is nonzero for generic positive `x !=1`.

Thus

\[
\boxed{
\texttt{REFUTED: }x^{3w}\texttt{ is forced by a universal matter-independent linear chain-rule map for arbitrary }w.
}
\]

**Status:** `REFUTED`.

Only `w=0,1/3` are currently source-audited Janus endpoints.

---

## Iteration 12 — Why the old extrapolation looked natural

Write

\[
x=1+\delta.
\]

Then

\[
x^{3w}=1+3w\delta+\frac{3w(3w-1)}2\delta^2+\cdots,
\]

while

\[
\Upsilon_w^{chain}=1+3w\delta.
\]

They agree to first order for every `w`, and agree exactly at the special exponents `3w=0,1` corresponding to dust and radiation.

**Status:** `PROVED_HERE`.

This explains why the previous two-endpoint interpolation could not reveal the distinction.

---

## Iteration 13 — Parameterize an isotropic off-shell normal metric Jacobian

At the homogeneous section and in the common unit-lapse gauge, let a parent scalar/lapse variation `delta n` induce

\[
\delta_n g^-_{00}=-2A\delta n,
\]

\[
\delta_n g^-_{ij}=2C\delta n\,g^-_{ij},
\]

\[
\delta_ng^-_{0i}=0.
\]

**Status:** definition of the most general diagonal/isotropic representative relevant to the scalar source projection.

---

## Iteration 14 — Contract with perfect-fluid stress

Using

\[
\delta S_m
=\frac12\int\sqrt{-g_-}\,T^{\mu\nu}\delta g^-_{\mu\nu},
\]

with `T^{00}=rho` and `T^{ij}=p g^{-ij}` at unit lapse, one gets

\[
\frac{\delta S_m}{\delta n}
\propto
-A\rho+3Cp.
\]

The canonical Hamiltonian/source coefficient has the opposite sign,

\[
\boxed{\mathcal H_{source}\propto A\rho-3Cp.}
\]

**Status:** `PROVED_HERE` in the displayed stress convention.

---

## Iteration 15 — Representative matching both Janus endpoints

Set

\[
\boxed{A=1,\qquad C=1-x.}
\]

Then

\[
A\rho-3Cp
=\rho+3(x-1)p.
\]

Thus the off-shell derivative

\[
\boxed{
\delta_n g^-_{00}=-2\delta n,
\qquad
\delta_n g^-_{ij}=2(1-x)\delta n\,g^-_{ij}
}
\]

is one explicit isotropic Jacobian representative producing the required chain-rule source factor.

**Status:** `PROVED_HERE` as a sufficient representative, not yet derived from the reference-leaf geometry.

---

## Iteration 16 — Unit physical lapse and nontrivial lapse Jacobian are distinct notions

The background/on-shell values may satisfy

\[
N_+=N_-=1,
\]

while the derivative of the full readout under an off-shell parent normal variation is nontrivial.

Therefore the source factor can arise from the off-shell tensor Jacobian without contradicting the published common-time unit-lapse ansatz.

**Status:** `PROVED_HERE` conceptual distinction.

---

## Iteration 17 — Pressure sensitivity is the missing datum

Dust has `p=0`, so it detects only the temporal coefficient `A`.

Radiation has `p=rho/3`, so it additionally detects the isotropic spatial response `C`.

Thus the radiation benchmark is precisely a measurement of the **constraint-normal spatial trace of the readout Jacobian**.

**Status:** `PROVED_HERE`.

---

## Iteration 18 — First-order symmetric-sheet target

On the symmetric branch

\[
x=\frac ba=1-2\epsilon r+O(\epsilon^2).
\]

Then

\[
C=1-x=2\epsilon r+O(\epsilon^2).
\]

The radiation source coefficient becomes

\[
\Upsilon_{rad}=1-2\epsilon r+O(\epsilon^2),
\]

so

\[
\boxed{\upsilon_1=-2r.}
\]

**Status:** `PROVED_HERE`, recovering the previous target with its correct interpretation.

---

## Iteration 19 — Tensor form of the isotropic target

Let `n_-` be the unit normal and `q_-` the spatial projector.  Up to the conventional sign relating a lapse variation to `delta g_00`, the required normal readout differential has the isotropic decomposition

\[
\boxed{
D_ng_-
\sim -2n_-\otimes n_- +2(1-x)q_-.
}
\]

**Status:** `PROVED_HERE` as the representative form of Iteration 15.

This equation is a direct geometric target for an explicit 4D readout map.

---

## Iteration 20 — Dynamic-soldering translation

For spatial FLRW blocks

\[
g_+^{sp}=a^2\gamma,
\qquad
g_-^{sp}=b^2\gamma,
\]

the positive spatial inverse-soldering relation

\[
g_-^{sp}=s_{sp}^T(g_+^{sp})^{-1}s_{sp}
\]

gives

\[
\boxed{s_{sp}=ab\,\gamma}
\]

in the isotropic scalar sector.

**Status:** `PROVED_HERE`.

---

## Iteration 21 — Source law becomes a normal derivative of the soldering

At fixed plus spatial scale `a` under the off-shell normal multiplier variation of Iteration 15,

\[
\delta_n\log b=C\delta n=(1-x)\delta n.
\]

Since `s_sp=ab`,

\[
\boxed{
\delta_n\log s_{sp}
=(1-x)\delta n.
}
\]

Equivalently,

\[
\boxed{D_n\log s_{sp}=1-b/a.}
\]

**Status:** `PROVED_HERE` for this sufficient isotropic representative.

Thus the published source law can act as a boundary condition on the **dynamic soldering normal jet**.

---

## Iteration 22 — This is not fixed by inverse-soldering kinematics

The identity

\[
g_-=s^Tg_+^{-1}s
\]

fixes the relation among simultaneous variations of `g_+,g_-,s`, but without an independent rule for `D_ns` it does not determine the normal source Jacobian.

**Status:** previous/current `PROVED_HERE`.

Therefore the radiation factor supplies genuinely additional information rather than rephrasing inverse-soldering.

---

## Iteration 23 — This is also not fixed by the local HDA theorem

The new exact equivariant-graph theorem shows that local HDA closure can extend arbitrary physical-slice data by a flat vertical connection.

Hence it cannot by itself select the homogeneous normal source coefficient `C=1-x`.

**Status:** previous/current `PROVED_HERE`.

---

## Iteration 24 — Homogeneous sector versus the stored nonzero-mode FP patch

The local York/CMC projector calculations used a fixed nonzero-spatial-mode/elliptic inverse prescription around the local perturbative patch.

The exactly homogeneous FLRW mode belongs to the spatial zero-mode/global sector.  One may have a separate homogeneous lapse/CMC normalization depending on the background, but it is **not determined by simply substituting `k=0` into the nonzero-mode `Delta^{-1}` formulas**.

**Status:** `PROVED_HERE` scope statement.

---

## Iteration 25 — Correction to the old `upsilon_1^ref` task

The old task asked for `upsilon_1^ref` from the local reference-leaf adjoint readout as though the homogeneous coefficient were already inside the same nonzero-mode inverse-FP operator.

That is too quick.

The correct task is:

1. choose an independently normalized homogeneous/global normal section;
2. derive its off-shell normal readout Jacobian;
3. only then compare its isotropic pressure coefficient with `C=1-x`.

**Status:** `PROVED_HERE` methodological correction.

---

## Iteration 26 — Sharp homogeneous falsifier

Once a homogeneous normal extension is fixed independently of the Janus target, compute

\[
\mathcal J_{hom}[T]=A\rho+Bp.
\]

The strict one-parent matter-independent source law passes both dust and radiation iff

\[
\boxed{A=1,\qquad B=3(x-1).}
\]

A different pair is a direct homogeneous source-law no-go for that chosen normal extension.

**Status:** `PROVED_HERE` falsification criterion.

---

## Iteration 27 — Minimal escape if it fails

If the independently fixed homogeneous extension fails the target, the minimal assumptions that can be changed are now explicit:

- modify the homogeneous/global normal section/soldering derivative;
- allow the physical readout/source map to depend on additional matter data;
- add a direct cross-matter term;
- abandon exact matching to the published Janus radiation factor.

The project discipline prefers testing the first option before enlarging the matter sector.

**Status:** research decision / logical alternatives.

---

## Iteration 28 — New prediction for a third equation of state

If the same matter-independent isotropic chain-rule map is retained, a perfect fluid with any other constant `w` predicts

\[
\boxed{
\Upsilon_w=1+3w(x-1).
}
\]

For stiff matter `w=1`,

\[
\boxed{\Upsilon_{stiff}=3x-2.}
\]

This is a genuine Born--Janus completion prediction, not a published Janus result.

**Status:** `CONJECTURE` as a physical extension; algebraic consequence of the source-map assumptions is `PROVED_HERE`.

---

## Iteration 29 — Why this is useful for physical predictivity

The local HDA program left the normal/cubic physical reconstruction underdetermined.  Dust and radiation together now determine two independent isotropic components of the homogeneous source Jacobian.

Thus source-law data can constrain a piece of the readout that local gauge consistency cannot.

**Status:** `PROVED_HERE`.

This is the first clean example of the new research hierarchy:

\[
\boxed{
\text{HDA ensures consistency; source laws select physical/off-shell readout data.}
}
\]

---

## Iteration 30 — Updated next calculation

Construct a homogeneous/global normal section independent of the target factor, preferably using a compact-volume/CMC or source-volume clock with fixed normalization.  Derive

\[
D_ng_-|_{hom}
\]

and test whether its isotropic decomposition gives

\[
\boxed{
D_ng_-\sim-2n_-n_-+2(1-b/a)q_-.
}
\]

If yes, the one-parent chain-rule reproduces the published dust/radiation source pair without an EOS-dependent metric reconstruction.

If no, the failure is a precise homogeneous no-go for that normal extension even though the local nonzero-mode HDA remains consistent.

---

# Status summary

## `SOURCE_JANUS`

- In the 2021 common-time FLRW construction, dust uses `V=1` and radiation uses `V=b/a` in the plus cross source; reciprocal `W` on the minus side.
- The displayed physical FLRW lapse magnitudes are equal/unit in that source gauge.

## `PROVED_HERE`

- A matter-independent homogeneous-isotropic linear stress pullback has scalar form `A rho+B p`.
- Matching dust and radiation uniquely gives `Upsilon[T]=rho+3(b/a-1)p` on the perfect-fluid scalar subspace.
- Therefore the universal constant-`w` chain-rule prediction is `1+3w(b/a-1)`.
- One sufficient off-shell metric-Jacobian representative is `delta g^-_00=-2 delta n`, `delta g^-_ij=2(1-b/a)delta n g^-_ij`.
- In the isotropic inverse-soldering block this corresponds to `D_n log s_sp=1-b/a`.
- The exactly homogeneous mode requires an independently normalized global/zero-mode section and cannot be obtained by naively applying the nonzero-mode `Delta^-1` York formulas at `k=0`.

## `REFUTED`

- `Upsilon_w=(b/a)^(3w)` is a universal matter-independent chain-rule prediction for arbitrary `w`.  It is only an algebraic source-collapse interpolation that happens to agree exactly at `w=0,1/3`.
- The old task “evaluate the nonzero-mode York/FP readout at `k=0` to obtain the homogeneous radiation coefficient” is not a legitimate calculation.

## `CONJECTURE`

- An independently selected homogeneous/global normal section can realize the target normal Jacobian without matter-dependent readout dynamics.
- If retained, the universal chain-rule extension predicts `Upsilon_stiff=3b/a-2` for `w=1`; this is not a Janus-published claim.

## `OPEN`

- Construct and test the homogeneous/global normal section.
- Determine whether the dynamic soldering normal derivative `D_n log s_sp=1-b/a` follows from a more intrinsic Born/JSG/volume principle rather than being imposed from the source benchmark.
- Test whether the same normal source map is compatible with strong-field/Kerr and boundary sectors.
