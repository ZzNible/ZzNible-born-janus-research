# `O_3` translation cohomology separation + exact geometric reconstruction — 30-iteration pass

**Date:** 2026-09-11

## Executive result

A previous audit correctly demoted the same-base Fourier triangle test because its independence from the automatic Jacobi/Chevalley–Eilenberg condition had not been proved. This pass resolves that point.

Work in the reduced translation-module model already used after the known HDA/Diff descriptor terms have been subtracted. Let

\[
(\rho_n F)(k)=F(k+n)
\]

and let a descriptor-dependent one-cochain be `c(n;k)`. Its CE coboundary is

\[
\boxed{
(dc)(n,m;k)=c(m;k+n)-c(n;k+m).
}
\]

Choose in one momentum dimension

\[
\boxed{c(n;k)=n k^2.}
\]

Then

\[
\boxed{
R(n,m;k):=(dc)(n,m;k)
=(m-n)(k^2-nm).
}
\]

Because `R=dc`,

\[
\boxed{dR=d^2c=0,}
\]

so it obeys the shifted CE/Jacobi identity exactly. But its same-base triangle defect is

\[
\boxed{
\begin{aligned}
T(n,m,\ell;k)
&:=R(n,m;k)+R(m,\ell;k)+R(\ell,n;k)\\
&=-(\ell-m)(\ell-n)(m-n),
\end{aligned}}
\]

which is nonzero for generic lapse momenta. Its base-shift defect is also nonzero:

\[
\boxed{
R(n+r,m+r;k)-R(n,m;k+r)
=-r(m-n)(2k+m+n+2r).
}
\]

Therefore:

\[
\boxed{
\texttt{PROVED\_HERE: CE/Jacobi closedness does not imply the same-base triangle or base-shift identities, even in the scalar translation module.}
}
\]

This repairs the previous epistemic gap.

The pass also proves a converse theorem. For an antisymmetric residual `R(n,m;k)`, the pair of identities

\[
\boxed{
R(n,m;k)+R(m,\ell;k)+R(\ell,n;k)=0
}
\]

and

\[
\boxed{
R(n+r,m+r;k)=R(n,m;k+r)
}
\]

is sufficient to reconstruct a one-slot geometric potential

\[
\boxed{
R(n,m;k)=b(k+m)-b(k+n).
}
\]

Indeed one may take

\[
\boxed{b(x)=b(0)+R(0,x;0).}
\]

The additive constant is exactly the HDA-invisible multiplication/ultralocal modulus.

Hence, **after all admissible descriptor-dependent exact pieces have genuinely been subtracted**, the triangle + base-shift pair is not merely a heuristic diagnostic: it is a necessary-and-sufficient reconstruction criterion for the one-slot translation-covariant readout potential on the tested orbit.

This does not yet compute the physical GR/Holst `R_known^(3)`. It does, however, sharpen the test it must pass and identifies explicitly why descriptor subtraction must be completed before calling a triangle failure a no-go.

---

# Iteration 1 — Keep the reduced translation module explicit

The model is the same reduced Fourier module used in the previous `O_3` audit:

\[
(\rho_nF)(k)=F(k+n).
\]

The lapse descriptors are represented by momentum shifts. This is not a replacement for full HDA; it is the residual module after known Diff/structure-function terms are removed.

**Status:** previous `PROVED_HERE` model definition.

---

# Iteration 2 — CE one-cochains

Let a one-cochain be a function

\[
c:n\mapsto c(n;k)
\]

valued in the translation module.

For an abelian descriptor algebra its CE differential is

\[
\boxed{
(dc)(n,m;k)=\rho_n c(m;k)-\rho_m c(n;k)
=c(m;k+n)-c(n;k+m).
}
\]

**Status:** `KNOWN_THEOREM` + explicit application.

---

# Iteration 3 — Descriptor-independent one-cochains reproduce the readout image

Take

\[
c_b(n;k)=b(k)
\]

independent of the descriptor `n`. Then

\[
(dc_b)(n,m;k)=b(k+n)-b(k+m).
\]

Up to the sign convention used for `R_b`, this is precisely

\[
\boxed{R_b(n,m;k)=b(k+m)-b(k+n).}
\]

**Status:** `PROVED_HERE`.

Thus the physical readout image is a strict subclass of generic CE-exact two-cochains.

---

# Iteration 4 — Why vanishing CE cohomology would not be enough

Even if the full translation module had trivial higher CE cohomology, that would show only

\[
R=dc
\]

for some descriptor-dependent `c(n;k)`.

The readout problem requires the much smaller subclass with `c` descriptor-independent.

**Status:** `PROVED_HERE` logical distinction.

---

# Iteration 5 — Search for an exact but non-readout cocycle

Choose one momentum dimension and define

\[
\boxed{c(n;k)=nk^2.}
\]

This is smooth, polynomial and descriptor-dependent.

**Status:** test definition.

---

# Iteration 6 — Compute its CE coboundary

By direct substitution,

\[
\begin{aligned}
R(n,m;k)
&=m(k+n)^2-n(k+m)^2\\
&=(m-n)k^2+mn(n-m).
\end{aligned}
\]

Therefore

\[
\boxed{R(n,m;k)=(m-n)(k^2-nm).}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 7 — Antisymmetry

Exchange `n` and `m`:

\[
R(m,n;k)=-(m-n)(k^2-nm)=-R(n,m;k).
\]

**Status:** `PROVED_HERE`.

---

# Iteration 8 — CE/Jacobi closedness is exact

Because `R=dc`, the CE identity gives

\[
\boxed{dR=d^2c=0.}
\]

For completeness, in the explicit shifted convention,

\[
R(n,m;k+\ell)-R(\ell,m;k+n)+R(\ell,n;k+m)=0.
\]

Direct polynomial expansion cancels identically.

**Status:** `KNOWN_THEOREM` (`d^2=0`) + `PROVED_HERE` explicit check.

---

# Iteration 9 — Same-base triangle

Define

\[
T=R(n,m;k)+R(m,\ell;k)+R(\ell,n;k).
\]

The `k^2` terms telescope, but the descriptor-dependent quadratic terms do not.

One finds

\[
\boxed{T=-(\ell-m)(\ell-n)(m-n).}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 10 — Generic failure

For example `(n,m,ell)=(0,1,2)` gives

\[
T=-2\neq0.
\]

Hence this CE-closed cocycle cannot be represented as one same-base node-potential difference.

**Status:** `PROVED_HERE`.

---

# Iteration 11 — Base-shift test

The one-slot readout image obeys

\[
R_b(n+r,m+r;k)=R_b(n,m;k+r).
\]

For the exact cocycle above,

\[
\boxed{
R(n+r,m+r;k)-R(n,m;k+r)
=-r(m-n)(2k+m+n+2r).
}
\]

**Status:** `PROVED_HERE`.

It also fails generically.

---

# Iteration 12 — Separation theorem

We now have an explicit object satisfying

\[
\boxed{dR=0}
\]

while violating both geometric-image diagnostics.

Therefore

\[
\boxed{
\text{Jacobi-allowed cocycles}
\supsetneq
\text{one-slot readout-potential image}
}
\]

already in the scalar translation module.

**Status:** `PROVED_HERE`.

---

# Iteration 13 — Scope of the separation theorem

The result does **not** say that the actual gravitational residual has this form. It proves only that the geometric image condition is genuinely stronger than automatic CE/Jacobi closedness.

**Status:** `PROVED_HERE` scope control.

---

# Iteration 14 — Why descriptor subtraction is essential

The witness is itself a CE coboundary generated by a descriptor-dependent one-cochain.

Therefore if the completion class still permits an unfixed descriptor correction of this type, a triangle failure could be removed by that descriptor channel rather than by `B_3`.

**Status:** `PROVED_HERE`.

Thus the no-go logic must remain:

\[
\boxed{
\text{first subtract/fix allowed descriptor/full-FP pieces, then test the readout residual.}
}
\]

---

# Iteration 15 — State the reconstruction problem cleanly

Assume from now on that `R(n,m;k)` is the residual assigned specifically to the configuration-only cubic readout slot after all other allowed `O_3` channels are fixed/subtracted.

We seek one function `b` such that

\[
\boxed{R(n,m;k)=b(k+m)-b(k+n).}
\]

**Status:** problem statement.

---

# Iteration 16 — Necessity of the triangle

If such a `b` exists,

\[
R(n,m;k)+R(m,\ell;k)+R(\ell,n;k)=0
\]

by telescoping.

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 17 — Necessity of base-shift covariance

Likewise

\[
\begin{aligned}
R(n+r,m+r;k)
&=b(k+m+r)-b(k+n+r)\\
&=R(n,m;k+r).
\end{aligned}
\]

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 18 — Construct a candidate potential from one base point

Assume triangle + base-shift. Choose the additive normalization `b(0)` arbitrarily and define

\[
\boxed{b(x)=b(0)+R(0,x;0).}
\]

**Status:** definition.

---

# Iteration 19 — Use the triangle at base `k=0`

Apply the same-base triangle to `(0,a,b)`:

\[
R(0,a;0)+R(a,b;0)+R(b,0;0)=0.
\]

Using antisymmetry,

\[
\boxed{R(a,b;0)=R(0,b;0)-R(0,a;0).}
\]

Therefore

\[
\boxed{R(a,b;0)=b(b)-b(a).}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 20 — Use base shift to recover arbitrary `k`

Take `a=n+k`, `b=m+k`. The base-shift identity with reference base zero gives

\[
\boxed{R(n,m;k)=R(n+k,m+k;0).}
\]

Hence

\[
R(n,m;k)=b(k+m)-b(k+n).
\]

**Status:** `PROVED_HERE`.

---

# Iteration 21 — Necessary-and-sufficient theorem

Combining Iterations 16–20:

\[
\boxed{
\begin{array}{c}
R\text{ antisymmetric}\cr
+\text{same-base triangle}\cr
+\text{base-shift covariance}
\end{array}
\iff
\exists b:\ R(n,m;k)=b(k+m)-b(k+n)
}
\]

on the tested translation orbit.

**Status:** `PROVED_HERE`.

---

# Iteration 22 — Additive modulus

The reconstruction uses `b(0)` arbitrarily. Replacing

\[
b\mapsto b+c
\]

leaves all differences unchanged.

Thus the kernel is precisely the additive multiplication/ultralocal component in this one-slot scalarized momentum structure.

**Status:** `PROVED_HERE`.

---

# Iteration 23 — Tensor-valued extension

All arguments above are linear in the target vector space. Therefore they extend componentwise to tensor-valued `R` and `b` for each fixed choice of the two spectator field momenta/polarizations.

**Status:** `PROVED_HERE`.

Total Fréchet symmetry across the three field slots remains an additional test.

---

# Iteration 24 — Higher-dimensional momentum space

The explicit separation witness was one-dimensional. Any full `d`-dimensional translation module contains restrictions to collinear momentum lines.

Therefore a putative theorem “Jacobi implies triangle/base-shift for all momenta” would restrict to the false one-dimensional statement.

**Status:** `PROVED_HERE` logical embedding.

This establishes independence in the general translation-module setting, though not the detailed tensor representation of the actual ADM/Holst residual.

---

# Iteration 25 — Relation to the direct linear reconstruction protocol

For a finite sampled graph of lapse momenta, triangle closure reconstructs node values `b(k+n_a)` up to one additive constant at each fixed base `k`.

The base-shift identity is exactly the gluing condition that identifies those fixed-`k` node potentials as translates of one global symbol `b`.

**Status:** `PROVED_HERE`.

---

# Iteration 26 — Sharpen the numerical/symbol test

A practical future calculation of `R_known^(3)` should therefore test in this order:

1. antisymmetry / Jacobi as implementation controls;
2. same-base graph-cycle closure at each `k`;
3. base-shift gluing across `k`;
4. total cross-slot Fréchet symmetry;
5. `Psi^0` order/radial constraints.

Only steps 2–5 are geometric-image selectors after the non-readout channels are fixed.

**Status:** `PROVED_HERE` protocol consequence.

---

# Iteration 27 — Rehabilitate but qualify the triangle falsifier

The previous audit was right not to call triangle failure decisive before proving independence. That independence is now proved in the reduced translation module.

Hence triangle failure **is** a genuine falsifier of the one-slot cubic readout image **provided** descriptor/full-FP freedom has already been fixed/subtracted.

**Status:** `PROVED_HERE` with explicit condition.

---

# Iteration 28 — What is still not proved

We have not shown that the coefficient-complete gravitational `R_known^(3)` is free of unfixed descriptor-dependent one-cochain pieces.

Nor have we computed its tensor symbol.

**Status:** `OPEN`.

---

# Iteration 29 — Immediate algebraic target

The first coefficient-complete calculation should output two separately labeled objects:

\[
\boxed{R_{desc}^{(3)}}
\]

and

\[
\boxed{R_{readout}^{(3)}.}
\]

Then only the second is tested against the theorem above.

**Status:** `CONJECTURE` as the clean decomposition of the remaining explicit calculation, consistent with the existing architecture.

---

# Iteration 30 — Net result

The `O_3` frontier is sharper than before:

\[
\boxed{
\text{Jacobi closedness}
\not\Rightarrow
\text{geometric readout range}.
}
\]

And on the reduced one-slot translation orbit:

\[
\boxed{
\text{triangle + base-shift}
\iff
\text{one translation-covariant potential }b
}
\]

up to the additive ultralocal modulus.

This converts a previously cautious diagnostic into a theorem with an explicit separation witness, while preserving the crucial warning that descriptor-dependent exact pieces must be removed first.

---

## Status ledger

### `PROVED_HERE`

- The CE-exact cocycle generated by `c(n;k)=nk^2` is `R=(m-n)(k^2-nm)` and is Jacobi closed.
- Its same-base triangle defect is `-(ell-m)(ell-n)(m-n)` and is generically nonzero.
- Its base-shift defect is `-r(m-n)(2k+m+n+2r)` and is generically nonzero.
- Therefore CE/Jacobi closedness does not imply the geometric one-slot readout identities.
- Triangle + base-shift are necessary and sufficient for reconstruction `R=b(k+m)-b(k+n)` on the tested translation orbit.
- One may reconstruct `b(x)=b(0)+R(0,x;0)`; `b(0)` is the additive invisible modulus.

### `REFUTED`

- “The same-base triangle might be automatically implied by CE/Jacobi in the reduced scalar translation module.”
- “CE exactness is sufficient for membership in the descriptor-independent readout-potential image.”

### `KNOWN_THEOREM`

- `d^2=0` in the CE complex.

### `OPEN`

- The coefficient-complete tensor-valued `R_known^(3)` after exact descriptor/full-FP subtraction.
- Whether the physical gravitational residual passes triangle, base-shift, cross-slot symmetry and `Psi^0` symbol constraints.
