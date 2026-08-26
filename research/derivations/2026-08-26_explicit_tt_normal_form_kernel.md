# Explicit TT normal-form kernel — 2026-08-26

## Goal

Continue the real-resonance pass by explicitly dividing the physical quadratic TT source by the linear wave denominator for two generic plane-wave directions. This does **not** construct the full covariant Born–Janus reconstruction; it provides an exact benchmark for the surviving pseudodifferential invariant-graph route.

Conventions: Minkowski signature `(-+++)`; input wavevectors

\[
\mathbf k_1=p\hat z,
\qquad
\mathbf k_2=q(\sin\theta,0,\cos\theta),
\qquad
c=\cos\theta,
\]

and

\[
L=|\mathbf k_1+\mathbf k_2|=\sqrt{p^2+q^2+2pqc}.
\]

The output TT basis is built from the plane orthogonal to `K=k1+k2`.

---

## 1. Linear operator normalization

For a TT output mode with frequency \(\Omega\) and spatial momentum \(\mathbf K\),

\[
G^{(1)}_{TT}[k]
=-\frac12D\,k^{TT},
\qquad
D=\Omega^2-|\mathbf K|^2
\]

in the chosen convention.

For the cross term of two first-order waves, the common equation is

\[
G^{(1)}[k_{12}]+G^{(2)}[h_1,h_2]=0.
\]

Therefore the TT normal-form coefficient is

\[
\boxed{
F_2^{TT}=\frac{2A^{TT}}{D},
}
\]

where \(A^{TT}\) is the projected coefficient of the quadratic Einstein cross source. An overall sign changes if `S2=-G^(2)` is used instead; only the kernel structure matters here.

---

## 2. Equal frequency signs

For \(\Omega=p+q\),

\[
D_+=2pq(1-c).
\]

The exact TT kernels in the chosen polarization basis are:

\[
\boxed{
F_{++\to+}^{(+)}
=-\frac{(1+c)P_+(p,q,c)}{4pqL^2},
}
\]

with

\[
\begin{aligned}
P_+={}&-c^2p^2q^2+2cp^3q+2cp^2q^2+2cpq^3\\
&+2p^4+2p^3q+5p^2q^2+2pq^3+2q^4,
\end{aligned}
\]

\[
\boxed{
F_{+\times\to\times}^{(+)}
=-\frac{(1+c)(2p^2+pq+q^2)}{2pL},
}
\]

\[
\boxed{
F_{\times+\to\times}^{(+)}
=-\frac{(1+c)(p^2+pq+2q^2)}{2qL},
}
\]

\[
\boxed{
F_{\times\times\to+}^{(+)}
=\frac{(1+c)(2cpq+2p^2+pq+2q^2)}{2L^2}.
}
\]

The apparent resonance denominator `1-c` has cancelled exactly.

At the collinear resonance \(c\to1\), with \(L\to p+q\):

\[
F_{++\to+}^{(+)}
\to
-\frac{(p^2+pq+q^2)^2}{pq(p+q)^2},
\]

\[
F_{+\times\to\times}^{(+)}
\to
-\frac{2p^2+pq+q^2}{p(p+q)},
\]

\[
F_{\times+\to\times}^{(+)}
\to
-\frac{p^2+pq+2q^2}{q(p+q)},
\]

\[
F_{\times\times\to+}^{(+)}
\to
\frac{2p^2+3pq+2q^2}{(p+q)^2}.
\]

Thus the nonzero real collinear resonance is removable in all four polarization channels.

Status: `PROVED_HERE` in this exact two-wave TT benchmark.

---

## 3. Opposite frequency signs

Take input frequencies \(+p\) and \(-q\). Then

\[
\Omega=p-q,
\qquad
D_-=-2pq(1+c).
\]

The exact kernels have the same structure with the other collinear factor cancelled:

\[
F_{++\to+}^{(-)}
=-\frac{(c-1)P_-(p,q,c)}{4pqL^2},
\]

\[
\begin{aligned}
P_-={}&-c^2p^2q^2+2cp^3q-2cp^2q^2+2cpq^3\\
&+2p^4-2p^3q+5p^2q^2-2pq^3+2q^4,
\end{aligned}
\]

\[
F_{+\times\to\times}^{(-)}
=-\frac{(c-1)(2p^2-pq+q^2)}{2pL},
\]

\[
F_{\times+\to\times}^{(-)}
=-\frac{(c-1)(p^2-pq+2q^2)}{2qL},
\]

\[
F_{\times\times\to+}^{(-)}
=\frac{(c-1)(2cpq+2p^2-pq+2q^2)}{2L^2}.
\]

For the nonzero collinear resonance `c=-1` with `p≠q`, these have finite limits involving `|p-q|`.

The only singular corner is simultaneously

\[
c=-1,
\qquad
p=q,
\]

for which

\[
\Omega=0,
\qquad
\mathbf K=0.
\]

This is precisely the DC/zero-mode sector separated in the previous pass.

Status: `PROVED_HERE` in this benchmark.

---

## 4. Pseudodifferential order

Under a common momentum rescaling

\[
(p,q)\mapsto(\lambda p,\lambda q),
\]

all four kernels above are homogeneous of degree zero:

\[
\boxed{
F_2^{TT}(\lambda k_1,\lambda k_2)=F_2^{TT}(k_1,k_2).
}
\]

Thus the surviving bilinear normal-form reconstruction is naturally an **order-zero bilinear pseudodifferential operator** in the radiative nonzero-momentum sector.

This is much milder than an inverse wave operator of net order `-2`: the two derivatives in the Einstein quadratic source cancel the two derivatives of the linear wave denominator. Nonlocality survives in the angular/projector and `|k|` dependence.

Status: `PROVED_HERE` for the TT kernel calculated here.

---

## 5. Infrared structure

Although the collinear resonance is removable, the explicit kernels contain factors such as

\[
\frac1p,
\qquad
\frac1q,
\qquad
\frac1L,
\qquad
\frac1{L^2}.
\]

Consequently the real danger is now **soft/zero momentum**, not finite-frequency three-wave resonance.

There are two distinct IR limits:

1. one input momentum soft, e.g. `p→0` or `q→0`;
2. mixed-frequency cancellation `K→0`, especially `p=q,c=-1`.

The latter is the backreaction/charge/memory sector and cannot be decided by the radiative TT projector.

Status: `PROVED_HERE` for the existence of these singular factors; whether they are physical, gauge, constraint-cancelled or integrable is `OPEN`.

---

## 6. Interpretation for Born–Janus

The explicit kernel sharpens the surviving architecture:

- **not** a pointwise or finite-jet relation between `g_+` and `g_-`;
- potentially an instantaneous map on the **full gravitational phase space** whose reduced TT representation is order-zero pseudodifferential;
- the apparent radiative real resonance obstruction is absent;
- the decisive obstruction moves to the soft/DC sector and to symplectic/HDA compatibility.

This is compatible with the earlier ADM observation that the common reconstruction depends on both configuration and momentum, and with the fact that solving gravitational constraints generally produces spatially nonlocal reduced variables.

It does not yet show that a local covariant parent exists.

---

## 7. Next tests

1. Reconstruct the canonical momentum partner `π_k` from `k=F2(q,p)` and test whether the graph is symplectic/anti-symplectic in the required oriented sense.
2. Compute the soft limits in gauge-invariant variables; compare with ADM charges and Bondi memory.
3. Determine whether the `1/p`, `1/q`, `1/L` singularities cancel once the full constrained (not TT-only) reconstruction is included.
4. Attempt to derive this order-zero reduced kernel from a local constrained parent, rather than inserting it as a nonlocal matter coupling.
