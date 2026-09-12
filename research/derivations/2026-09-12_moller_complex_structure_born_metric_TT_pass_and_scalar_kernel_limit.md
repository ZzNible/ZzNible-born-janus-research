# Moller complex structure, Born metric: hard-TT PASS and scalar-kernel limit

**Date:** 2026-09-12

## Executive result

The conditional Born-metric selector can be anchored non-arbitrarily on the hard TT fiber. The already-constructed cross-Moller deck supplies a natural way to transport an asymptotic free complex structure.

Let `(P_0,Omega_0)` be the free hard-TT asymptotic phase space with positive-frequency complex structure `J_0`, and let `W_sigma:P_0->P_sigma` be the symplectic Moller maps on a regular cosmological background. Define

\[
J_\sigma=W_\sigma J_0W_\sigma^{-1},\qquad
G_\sigma(u,v)=\Omega_\sigma(u,J_\sigma v).
\]

Then `J_sigma` is compatible and `G_sigma` is the transported positive hard-TT pairing whenever `G_0=Omega_0(.,J_0.)` is positive.

For the Janus hard-TT deck

\[
\mathcal J_{+-}=W_-R_0W_+^{-1},
\]

where the free anti-symplectic reflection `R_0` obeys `J_0R_0=-R_0J_0`, one gets

\[
J_-\mathcal J_{+-}=-\mathcal J_{+-}J_+,
\]

and therefore

\[
\boxed{G_-(\mathcal J_{+-}u,\mathcal J_{+-}v)=G_+(u,v).}
\]

So the existing hard-TT Moller deck is an isometry for a naturally transported Born/Kahler-type metric while remaining anti-symplectic. Status: `PROVED_HERE` under the standard asymptotic positive-frequency/Moller assumptions already used by the project.

However this construction only controls directions seen by the gravitational hard-TT differential `L`. Pure matter directions and constrained scalar directions lying in `ker L` are invisible to this metric-immersion condition. Therefore the TT Moller complex structure alone cannot select the hard-scalar reconstruction modulus `mu_S`.

\[
\boxed{\texttt{REFUTED: the hard-TT Moller/Born metric by itself selects the full scalar nonlinear readout.}}
\]

The minimal remaining route is a compatible **full coupled reduced** complex/para-complex structure (gravity + physical matter pairs + constraint normal bundle), or a different independent selector.
## 1. Free hard-TT complex structure

For each nonzero hard TT mode, use canonical coordinates `(Q,P)` with free oscillator frequency `omega>0`. In the convention

\[
\Omega_0((Q,P),(Q',P'))=Q P'-P Q',
\]

one compatible complex structure is

\[
\boxed{J_0(Q,P)=(-\omega^{-1}P,\omega Q).}
\]

It satisfies

\[
J_0^2=-I,
\qquad
\Omega_0(J_0u,J_0v)=\Omega_0(u,v).
\]

The associated bilinear form

\[
G_0(u,v)=\Omega_0(u,J_0v)
\]

is positive after the conventional overall sign choice on the physical TT oscillator space.

Status: `KNOWN_THEOREM` / standard compatible complex structure for linear oscillators.
## 2. Free Janus TT reflection anti-commutes with `J_0`

The established linear hard-TT grading may be represented mode by mode as

\[
R_0(Q,P)=(-Q,P)
\]

up to the fixed spatial/helicity unitary map already carried in the project notation.

It is anti-symplectic:

\[
R_0^*\Omega_0=-\Omega_0.
\]

Direct substitution gives

\[
J_0R_0(Q,P)=(-\omega^{-1}P,-\omega Q)
\]

and

\[
-R_0J_0(Q,P)=(-\omega^{-1}P,-\omega Q).
\]

Therefore

\[
\boxed{J_0R_0=-R_0J_0.}
\]

Status: `PROVED_HERE` in the displayed canonical TT convention. The same statement is basis-invariant under symplectic changes commuting with the free frequency operator.
## 3. Transport by the exact background-dependent Moller operators

On each regular hard-TT cosmological fiber, the project already constructed symplectic Moller maps

\[
W_\sigma:P_0\to P_\sigma,
\qquad W_\sigma^*\Omega_\sigma=\Omega_0.
\]

Define the transported complex structure

\[
\boxed{J_\sigma=W_\sigma J_0W_\sigma^{-1}.}
\]

Then

\[
J_\sigma^2=-I,
\qquad
\Omega_\sigma(J_\sigma u,J_\sigma v)=\Omega_\sigma(u,v).
\]

The associated metric is exactly the pushforward of `G_0`:

\[
\boxed{G_\sigma(W_\sigma u,W_\sigma v)=G_0(u,v).}
\]

Status: `PROVED_HERE` from symplectic conjugation.
## 4. The cross-Moller deck is a Born-metric isometry

The hard-TT sheet map is

\[
\mathcal J_{+-}=W_-R_0W_+^{-1}.
\]

Using `J_0R_0=-R_0J_0`,

\[
\begin{aligned}
J_-\mathcal J_{+-}
&=W_-J_0W_-^{-1}W_-R_0W_+^{-1}\\
&=W_-J_0R_0W_+^{-1}\\
&=-W_-R_0J_0W_+^{-1}\\
&=-\mathcal J_{+-}J_+.
\end{aligned}
\]

Therefore, because the deck is anti-symplectic,

\[
\begin{aligned}
G_-(\mathcal J u,\mathcal J v)
&=\Omega_-(\mathcal Ju,J_-\mathcal Jv)\\
&=-\Omega_-(\mathcal Ju,\mathcal J J_+v)\\
&=\Omega_+(u,J_+v)\\
&=G_+(u,v).
\end{aligned}
\]

Hence

\[
\boxed{\mathcal J_{+-}^*G_-=G_+.}
\]

Status: `PROVED_HERE`.
## 5. What this does and does not select

The previous normal-graph theorem uses an isometric-immersion condition to eliminate tangential common acceleration on directions visible to the readout differential `L`.

For the hard gravitational TT block, the transported `G_sigma` supplies exactly such a nondegenerate pairing. Therefore the Moller/Born structure gives an independently anchored realization of the selector hypothesis on this block.

Status: `PROVED_HERE` conditionally on the asymptotic complex structure and regular Moller operators.

But if a reduced direction `u` obeys

\[
Lu=0,
\]

then

\[
G_A(\mathcal B_2(u,v),Lw)
\]

contains no information when all relevant tangent images vanish. Pure matter tangents are of this type for a matter-independent gravitational reconstruction at first order. The constrained scalar metric response is then obtained from the normal constraint solve, not from an independent scalar graviton tangent.

Consequently the hard-TT compatible metric does not determine all matter-dressed scalar components of `B_2`, nor does it by itself select the chart coefficient called `mu_S` in the reduced scalar benchmark.

Status: `PROVED_HERE` as a kernel statement.
## 6. Consequence for OQ-057/OQ-058

The Born-metric route therefore splits into two levels.

### Level A — hard gravitational fiber

The asymptotic positive-frequency complex structure plus Moller transport gives a concrete compatible metric and makes the cross-sheet TT deck an isometry. This is a genuine PASS and is not an arbitrary new local coefficient.

### Level B — coupled scalar reconstruction

To select the remaining scalar/matter-dressed normal response, one needs either:

1. a compatible complex/para-complex structure on the **full coupled reduced phase space**, including the independent physical matter pairs and the constraint normal bundle;
2. a source-target variational/extremality principle that fixes the same adjoint normal graph;
3. a boundary/global principle that fixes the residual scalar module without fitting stability by hand.

Merely extending `J_0` by an arbitrary compatible complex structure on the matter sector would shift the predictivity problem to the choice of that structure. Therefore such an extension counts as a selector only if it is fixed independently by the matter action, asymptotic state/boundary conditions, or Souriau/Born geometry.

Status: `PROVED_HERE` as a logical selector criterion; existence of a preferred full coupled structure is `OPEN`.

---

## Status summary

- `KNOWN_THEOREM`: a positive-frequency oscillator complex structure is symplectically compatible and induces a positive metric on the physical oscillator phase space.
- `PROVED_HERE`: the free Janus TT reflection `R_0(Q,P)=(-Q,P)` anti-commutes with `J_0`.
- `PROVED_HERE`: Moller transport defines compatible `J_sigma` and `G_sigma` on each regular hard-TT fiber.
- `PROVED_HERE`: the cross-Moller Janus deck is anti-symplectic and simultaneously an isometry of the transported Born metric.
- `PROVED_HERE`: the hard-TT metric-immersion principle cannot constrain reduced directions in `ker L`, including pure matter first-order directions.
- `REFUTED`: the hard-TT Moller/Born metric by itself selects the full hard-scalar nonlinear readout.
- `OPEN`: derive a non-arbitrary compatible structure on the full coupled reduced gravity+matter/constraint bundle and test whether it selects the healthy scalar normal graph.
