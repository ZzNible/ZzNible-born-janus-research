# Normal-weight integrability obstruction and an explicit Einstein `G_{3,ppp}` hard channel

Date: 2026-08-28

## 1. Purpose

The preceding Route-B projectability pass showed that a **bare** spatially nonlocal geometric-`K` readout produces local lapse ratios and is not an affine ADM scalar generator. It then introduced the simple normal-weight law

\[
B_N=M_N^{-1}\bar B M_N,
\]

for the velocity derivative of the readout as a sufficient way to make the matter-induced momentum reaction lapse-profile independent.

This note asks the next necessary question:

> can that normal-weighted derivative actually be integrated to a smooth readout functional `K_N[q,nu]` when the common Einstein readout is nonlinear in the normal velocity?

The answer is **no for the simple conjugation law in the explicit hard Einstein TT channel tested below**.

There are three results.

1. A general velocity-space integrability lemma shows that the simple law `B_N=M_N^{-1} bar B M_N` can be the derivative of a readout for arbitrary local lapse only if the second velocity derivative of that readout is supported on coincident velocity points.
2. The already-computed exact Einstein TT kernels imply an explicit nonzero and spatially nonlocal `p-p` Hessian of the common 2PM readout; equivalently `G_{3,ppp}` is nonzero in that hard channel.
3. Therefore the **simple normal-weighted readout rescue is refuted** for that channel.

A correction is also required: the simple conjugation law is sufficient for a lapse-independent momentum reaction, but it is not the most general algebraic way an affine source-quadratic Legendre form might arise. A more general orthogonal/frame factor remains open and becomes the new normal-frame problem.

## 2. Setup

Let

\[
K_N^a(x;q,\nu)
\]

be an off-section readout depending on the geometric normal velocity `nu^A(y)` and possibly explicitly on the lapse `N` through normal/frame redressing.

Define

\[
\boxed{
B_N^a{}_A(x,y)
:=\frac{\delta K_N^a(x)}{\delta\nu^A(y)}.
}
\]

The preceding lapse-projectability benchmark considered the matter response

\[
L_m^{(K)}[N]
=\int d^3x\,N(x)S_a(x)K_N^a(x)
\]

and found the induced momentum shift

\[
\boxed{
\mathfrak a_A(y;N)
=\frac1{N(y)}
\int d^3x\,N(x)S_a(x)B_N^a{}_A(x,y).
}
\]

Status: prior `PROVED_HERE`.

If one demands that `mathfrak a` itself be independent of the arbitrary lapse profile for every independent source response `S`, then pointwise on the kernel support

\[
\boxed{
B_N^a{}_A(x,y)
=\frac{N(y)}{N(x)}\bar B^a{}_A(x,y).
}
\]

Equivalently,

\[
\boxed{
B_N=M_N^{-1}\bar B M_N.
}
\]

Status: prior `PROVED_HERE` as a sufficient condition and as the condition for **lapse-independent momentum reaction** in that benchmark.

## 3. Integrability lemma for the simple normal-weight law

For a `C^2` readout `K_N`, mixed functional derivatives with respect to the velocity coordinates commute:

\[
\boxed{
\frac{\delta B_N^a{}_A(x,y)}{\delta\nu^B(z)}
=
\frac{\delta B_N^a{}_B(x,z)}{\delta\nu^A(y)}.
}
\]

Status: `KNOWN_THEOREM` / symmetry of the second Fréchet derivative on a smooth patch.

Substitute

\[
B_N^a{}_A(x,y)
=\frac{N(y)}{N(x)}\bar B^a{}_A(x,y).
\]

Then

\[
\frac{N(y)}{N(x)}
\frac{\delta\bar B^a{}_A(x,y)}{\delta\nu^B(z)}
=
\frac{N(z)}{N(x)}
\frac{\delta\bar B^a{}_B(x,z)}{\delta\nu^A(y)}.
\]

At `N=1`, `bar B` is itself the derivative of the physical readout, so its second velocity derivative is symmetric. Define

\[
\boxed{
\mathcal H^a{}_{AB}(x;y,z)
:=
\frac{\delta\bar B^a{}_A(x,y)}{\delta\nu^B(z)}
=
\frac{\delta\bar B^a{}_B(x,z)}{\delta\nu^A(y)}.
}
\]

The arbitrary-lapse integrability condition becomes

\[
\boxed{
[N(y)-N(z)]\,
\mathcal H^a{}_{AB}(x;y,z)=0
}
\]

for every lapse `N` on the regular patch.

Therefore

\[
\boxed{
\operatorname{supp}_{y,z}\mathcal H
\subseteq\{y=z\}.
}
\]

Status: `PROVED_HERE`.

Interpretation:

> the simple normal-weight conjugation can be integrated to a smooth velocity-space readout for arbitrary local lapse only if the readout has no genuinely nonlocal **nonlinear** dependence on the normal velocity.

Spatial nonlocality that is only linear in `nu` is not excluded because then `mathcal H=0`.

Status: `PROVED_HERE`.

## 4. Corollary for the `G_3` common readout

On the hard TT block,

\[
\boxed{
K^A=\frac{\delta G_3}{\delta p_A}.
}
\]

With the local vacuum Legendre map `p=M nu`,

\[
\bar B\sim G_{3,pp}M
\]

and therefore

\[
\boxed{
\mathcal H
\sim G_{3,ppp}\,M\,M
}
\]

up to the local canonical normalization.

Status: `PROVED_HERE` by the chain rule.

Hence an off-diagonal hard kernel

\[
G_{3,ppp}(x;y,z)\neq0,
\qquad y\neq z,
\]

is a direct obstruction to integrating the simple normal-weight law.

The previous project notes had not yet established whether the actual Einstein `G_3` possesses such a channel. The explicit TT kernel calculated on 2026-08-26 now allows that question to be answered.

## 5. Exact Einstein TT benchmark

Use the explicit two-wave TT reconstruction already proved in

`2026-08-26_explicit_tt_normal_form_kernel.md`.

Let the two input spatial frequencies be

\[
p=|\mathbf k_1|,
\qquad
q=|\mathbf k_2|,
\qquad
c=\cos\theta,
\]

and

\[
L^2=p^2+q^2+2pqc.
\]

For the symmetric polarization channel

\[
\times\times\rightarrow +,
\]

the equal-frequency-sign and opposite-frequency-sign kernels are

\[
\boxed{
F_e
:=F_{\times\times\to+}^{(+)}
=\frac{(1+c)(2cpq+2p^2+pq+2q^2)}{2L^2},
}
\]

\[
\boxed{
F_o
:=F_{\times\times\to+}^{(-)}
=\frac{(c-1)(2cpq+2p^2-pq+2q^2)}{2L^2}.
}
\]

Status: prior `PROVED_HERE`.

For this symmetric channel, simultaneous reversal of both free frequency signs leaves the real quadratic Einstein coefficient unchanged, while reversing only one sign gives the opposite-sign kernel. Thus

\[
F_{--}=F_{++}=F_e,
\qquad
F_{-+}=F_{+-}=F_o
\]

for the real bilinear reconstruction.

Status: `PROVED_HERE` from the real time-reversal symmetry of the quadratic Einstein equation in this channel.

## 6. Convert the exact frequency-sign kernel to canonical `(Q,P)` variables

For each input oscillator use

\[
\boxed{
a_{\sigma r}
=\frac{\omega_r Q_r+i\sigma P_r}{\sqrt{2\omega_r}},
\qquad \sigma=\pm1.
}
\]

The contribution of the four frequency-sign sectors to the output common readout is

\[
K_{out}
\supset
F_e(a_{+1}a_{+2}+a_{-1}a_{-2})
+F_o(a_{+1}a_{-2}+a_{-1}a_{+2}).
\]

Direct expansion gives

\[
a_{+1}a_{+2}+a_{-1}a_{-2}
=\sqrt{pq}\,Q_1Q_2
-\frac{P_1P_2}{\sqrt{pq}},
\]

\[
a_{+1}a_{-2}+a_{-1}a_{+2}
=\sqrt{pq}\,Q_1Q_2
+\frac{P_1P_2}{\sqrt{pq}}.
\]

Therefore

\[
\boxed{
K_{out}
\supset
\sqrt{pq}(F_e+F_o)Q_1Q_2
+\frac{F_o-F_e}{\sqrt{pq}}P_1P_2.
}
\]

Status: `PROVED_HERE`.

The exact difference is

\[
\boxed{
F_o-F_e
=-\frac{2p^2+3cpq+2q^2}{L^2}.
}
\]

Hence the canonical momentum-momentum coefficient is

\[
\boxed{
C_{PP}(p,q,c)
=-\frac{2p^2+3cpq+2q^2}{L^2\sqrt{pq}}.
}
\]

Status: `PROVED_HERE`.

The global normalization convention of the earlier `F_2` note multiplies this entire expression uniformly and is irrelevant to its nonvanishing.

## 7. Concrete hard nonzero witness

Choose

\[
p=q=k>0,
\qquad
c=0.
\]

Then

\[
L^2=2k^2,
\qquad
F_e=\frac54,
\qquad
F_o=-\frac34.
\]

Thus

\[
\boxed{
K_{out}
\supset
\frac{k}{2}Q_1Q_2
-\frac{2}{k}P_1P_2
}
\]

up to the common overall normalization.

In particular,

\[
\boxed{
\frac{\partial^2K_{out}}
{\partial P_1\partial P_2}
=-\frac{2}{k}\neq0.
}
\]

Status: `PROVED_HERE`.

Since the configuration component of the canonical invariant graph is

\[
K=G_{3,p},
\]

this gives

\[
\boxed{
G_{3,p_{out}p_1p_2}\neq0
}
\]

in an explicit noncollinear hard Einstein TT channel.

Status: `PROVED_HERE` using the prior canonical-graph identification.

This closes the previously open question whether `G_{3,ppp}` can be assumed absent in the actual hard Einstein reconstruction: it cannot.

## 8. The velocity Hessian is genuinely nonlocal in the input points

If the second velocity derivative were supported only on coincident input points,

\[
\mathcal H(x;y,z)
\propto\delta(y-z),
\]

then on a translation-invariant background its Fourier symbol could depend on the output momentum and local tensor contractions, but not on an independent partition of the output into two separated input momenta in the way found above.

The coefficient

\[
C_{PP}(p,q,c)
=-\frac{2p^2+3cpq+2q^2}
{(p^2+q^2+2pqc)\sqrt{pq}}
\]

depends separately on `p`, `q` and `c`, not only on the output magnitude `L`.

Therefore the corresponding two-input Hessian is not supported only on `y=z`.

Status: `PROVED_HERE` on the hard translation-invariant TT benchmark.

Equivalently,

\[
\boxed{
\exists\;x,y,z,\quad y\neq z:\quad
G_{3,ppp}(x;y,z)\neq0
}
\]

in the distributional kernel sense on this hard sector.

## 9. No-go for the simple normal-weighted readout rescue

Section 3 proved that the simple projectability law

\[
B_N=M_N^{-1}\bar B M_N
\]

is integrable for arbitrary local lapse only if the second velocity derivative is input-diagonal.

Sections 7-8 prove that the hard Einstein common readout has a nonzero off-diagonal second velocity derivative.

Therefore the class

\[
\boxed{
\begin{gathered}
K_N[q,\nu]\ \text{smooth readout functional},\\
D_\nu K_N=M_N^{-1}(D_\nu K)M_N,\\
K_{N=1}=K,\\
\text{no auxiliary normal/frame variable}
\end{gathered}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

for the explicit hard Einstein TT channel.

Status: `PROVED_HERE` for the no-go under the displayed assumptions.

This is a stronger result than the preceding bare-Route-B lapse no-go: even the simplest lapse-weighted repair of the nonlocal derivative cannot be integrated to a genuine smooth geometric readout.

## 10. Correction to the previous wording: simple conjugation is not the most general affine rescue

The previous note described

\[
B_N=M_N^{-1}\bar B M_N
\]

as the minimal normal-weight condition. That remains correct if one specifically requires the **momentum reaction itself** to be lapse-profile independent.

However the stronger wording that every affine source-quadratic Legendre completion must have exactly this form was too strong.

The Legendre contribution depends quadratically on `B_N`. In a finite-dimensional notation with unit kinetic metric for clarity,

\[
Q_N
=N B_NN^{-1}B_N^TN.
\]

The simple conjugation gives

\[
Q_N=\bar B N\bar B^T,
\]

which is affine in `N`.

But the same quadratic form is preserved by the more general factorization

\[
\boxed{
B_N
=N^{-1}\bar B N^{1/2}O_NN^{1/2},
\qquad
O_NO_N^T=I,
}
\]

whenever the indicated inverses/ranks are regular. With a nontrivial kinetic metric this becomes the corresponding weighted-orthogonal factorization.

Status: `PROVED_HERE` as an algebraic family of square roots producing the same affine quadratic form.

Therefore the claim

> `B_N=M_N^{-1} bar B M_N` is the unique possible affine-lapse completion

is

\[
\boxed{\texttt{REFUTED}.}
\]

No earlier claim that it is a **sufficient** completion is affected.

## 11. Infinitesimal normal-frame freedom

Write

\[
N=1+n,
\qquad
O_N=I+\Theta_n+O(n^2),
\qquad
\Theta_n^T=-\Theta_n.
\]

Then

\[
\boxed{
\delta_nB
=[\bar B,n]+\bar B\Theta_n.
}
\]

Status: `PROVED_HERE` in the unit kinetic metric notation.

The first term is the simple normal-weight commutator already identified with the scalar-bracket kernel. The second term is a genuine velocity-fiber/frame rotation.

For `B_N` to be the derivative of an actual readout, its velocity-space curl must vanish. Therefore `Theta_n` must satisfy

\[
\boxed{
\operatorname{Curl}_\nu(\bar B\Theta_n)
=-\operatorname{Curl}_\nu([\bar B,n]).
}
\]

Status: `PROVED_HERE` as the linearized integrability condition.

This is the first precise equation in the project for a possible **normal-frame connection** that could rescue lapse projectability without introducing a second gravitational kinetic pair.

Existence of a smooth `Theta_n` for the full Einstein kernel is `OPEN`.

## 12. Two-mode warning

For a projected quadratic velocity block

\[
K(v_1,v_2)=\alpha v_1v_2,
\qquad
\alpha\neq0,
\]

the Hessian is

\[
H=\alpha
\begin{pmatrix}
0&1\\
1&0
\end{pmatrix}.
\]

Let the local normal weights on the two input directions be

\[
D=\operatorname{diag}(n_1,n_2).
\]

At the vacuum point the simple weight produces the curl

\[
[D,H]
=\alpha(n_1-n_2)
\begin{pmatrix}
0&1\\
-1&0
\end{pmatrix}.
\]

The most general infinitesimal orthogonal rotation inside this two-dimensional velocity subspace is

\[
\Theta=\theta
\begin{pmatrix}
0&-1\\
1&0
\end{pmatrix}.
\]

Its algebraic contribution to the curl is controlled by

\[
\Theta H+H\Theta=0.
\]

Hence no smooth rotation confined to this two-mode subspace cancels the weight curl when `n_1\neq n_2`.

Status: `PROVED_HERE` for the finite two-mode truncation.

This is **not** yet a full Einstein no-go because in the complete field theory `Theta_n` may mix the chosen pair with additional velocity directions. The full operator-valued curl equation of Section 11 must be tested before promoting the obstruction.

Status of the full no-go: `CONJECTURE` / unresolved.

## 13. Architectural consequence

The surviving one-phase-space landscape is now narrower.

### Refuted

1. strict additive canonical Route A with no mixed scalar completion;
2. bare nonlocal geometric Route B with lapse-independent readout;
3. simple lapse-conjugated geometric Route B satisfying

   \[
   D_\nu K_N=M_N^{-1}(D_\nu K)M_N
   \]

   with no additional normal-frame structure.

### Still open

1. Route A with a genuine non-additive gauge/moment-map completion generated by the parent constraint structure;
2. Route B or a Route-A/B bridge with a determined auxiliary **normal-frame/connection** factor `O_N` that carries no independent canonical pair;
3. a first-order Cartan/Holst realization in which the connection/soldering variables generate exactly that frame reaction before reduction.

The source-dependent York-clock counterterms already found are compatible with item 1, but they do not by themselves construct the parent.

## 14. New strongest falsifier

The next calculation should solve or refute the operator equation

\[
\boxed{
\operatorname{Curl}_\nu(\bar B\Theta_n)
=-\operatorname{Curl}_\nu([\bar B,n])
}
\]

for the explicit Einstein hard-TT kernel, with

\[
\Theta_n^\dagger=-\Theta_n
\]

in the correct DeWitt kinetic metric and with the same normal orientation/pull-over used by the two sheets.

A smooth solution determined uniquely by the existing gravitational state would provide a concrete candidate normal-frame connection without a new canonical pair.

A proof that no such `Theta_n` exists even allowing all hard TT directions would be a substantially stronger no-go: it would eliminate the most obvious time-local one-phase-space normal-frame completion of the `G_3` readout.