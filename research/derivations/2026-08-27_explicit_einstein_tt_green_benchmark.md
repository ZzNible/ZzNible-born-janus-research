# Explicit Einstein quadratic TT Green benchmark for two non-collinear waves

Date: 2026-08-27

## 1. Purpose

The oriented Green decomposition predicted that, at quadratic order in the hard radiative sector, the causal relative piece

\[
R_2^{TT}=\frac12(G_R-G_A)S_2^{TT}
\]

should vanish on real three-wave resonance, while the common part

\[
C_2^{TT}=\frac12(G_R+G_A)S_2^{TT}
\]

should reproduce the nonresonant forced `1/D` graph.

This note performs an explicit Einstein calculation for a non-collinear pair of TT plane waves and then proves the hard quadratic support statement for arbitrary real TT wave packets.

## 2. Conventions and input waves

Use Minkowski signature

\[
\eta_{\mu\nu}=\mathrm{diag}(-1,1,1,1)
\]

and phases `exp(i k_mu x^mu)`.

Take two future-directed null wavevectors with equal positive frequency `k>0`:

\[
k_1^\mu=k(1,0,0,1),
\qquad
k_2^\mu=k(1,1,0,0).
\]

Their covectors are

\[
k_{1\mu}=k(-1,0,0,1),
\qquad
k_{2\mu}=k(-1,1,0,0).
\]

Choose spatial TT polarizations

\[
e_1=\mathrm{diag}(1,-1,0),
\qquad
 e_2=\mathrm{diag}(0,1,-1).
\]

Both are tracefree and transverse to their own spatial wavevectors.

Define

\[
h^{(1)}_{ij}=e_{1ij}e^{ik_1\cdot x},
\qquad
h^{(2)}_{ij}=e_{2ij}e^{ik_2\cdot x},
\]

with all time components zero.

Status: `PROVED_HERE` for the TT conditions by direct contraction.

## 3. Output momentum is off shell

The mixed quadratic mode carries

\[
K^\mu=k_1^\mu+k_2^\mu=k(2,1,0,1).
\]

Hence

\[
K^2=-4k^2+2k^2=-2k^2,
\]

or, for the wave-operator symbol

\[
D:=\Omega^2-|\mathbf K|^2,
\]

\[
\boxed{D=2k^2\neq0.}
\]

Status: `PROVED_HERE`.

Thus the non-collinear mixed mode is nonresonant.

## 4. Full mixed quadratic Einstein tensor

Expand the exact Einstein tensor to second order around Minkowski and retain the coefficient bilinear in `h^(1)` and `h^(2)` at Fourier momentum `K`.

A direct tensor calculation gives

\[
\boxed{
G^{(2)}_{\mu\nu}\big|_{12}
=k^2
\begin{pmatrix}
\tfrac34&-\tfrac34&0&-\tfrac34\\
-\tfrac34&\tfrac74&0&-\tfrac14\\
0&0&-\tfrac54&0\\
-\tfrac34&-\tfrac14&0&\tfrac74
\end{pmatrix}
 e^{iK\cdot x}
}
\]

for unit wave amplitudes and the perturbative convention used here.

Status: `PROVED_HERE` by explicit symbolic expansion of the Christoffel, Ricci and Einstein tensors through the mixed quadratic coefficient.

The result obeys the second-order background conservation identity

\[
\boxed{K^\mu G^{(2)}_{\mu\nu}\big|_{12}=0.}
\]

Status: `PROVED_HERE` by direct contraction.

This is the expected second-order Bianchi consequence because each first-order mode separately solves the linear vacuum equations.

## 5. Nonzero TT projection of the full Einstein source

The output spatial momentum is

\[
\mathbf K=k(1,0,1).
\]

Let

\[
P_{ij}=\delta_{ij}-\hat K_i\hat K_j
\]

and use the standard spatial TT projector

\[
S_{ij}^{TT}
=P_i{}^kP_j{}^lS_{kl}
-\frac12P_{ij}P^{kl}S_{kl}.
\]

Applying it to the **full** mixed spatial Einstein tensor gives

\[
\boxed{
\left(G^{(2)}_{ij}\big|_{12}\right)^{TT}
=k^2
\begin{pmatrix}
\tfrac{13}{16}&0&-\tfrac{13}{16}\\
0&-\tfrac{13}{8}&0\\
-\tfrac{13}{16}&0&\tfrac{13}{16}
\end{pmatrix}
 e^{iK\cdot x}
\neq0.
}
\]

Status: `PROVED_HERE`.

This improves the earlier `KK/pp`-term benchmark: the nonzero result now holds after summing the complete mixed quadratic Einstein tensor, so it cannot be dismissed as a cancellation among omitted quadratic terms.

## 6. Forced TT particular solution

In harmonic gauge, on the TT block,

\[
G^{(1)}_{ij}[c^{TT}]
=-\frac12\Box c^{TT}_{ij}
\]

with the sign convention above.

The second-order vacuum equation is

\[
G^{(1)}[c]+G^{(2)}[h,h]=0.
\]

For this output mode, `Box -> D=2k^2`, so

\[
\boxed{
c_{12}^{TT}
=\frac{2}{D}\left(G^{(2)}_{ij}\big|_{12}\right)^{TT}
}
\]

under the present perturbative convention.

Since `D=2k^2`,

\[
\boxed{
c_{12}^{TT}
=
\begin{pmatrix}
\tfrac{13}{16}&0&-\tfrac{13}{16}\\
0&-\tfrac{13}{8}&0\\
-\tfrac{13}{16}&0&\tfrac{13}{16}
\end{pmatrix}
 e^{iK\cdot x}
}
\]

for unit amplitudes.

Status: `PROVED_HERE` in the stated gauge/convention.

Thus the hard non-collinear common TT forcing is explicitly nonzero and finite.

## 7. General real quadratic support theorem

Let `p` and `q` be real null four-momenta appearing in the Fourier decomposition of a real linear TT solution. A quadratic mixed source has output momentum

\[
K=p+q.
\]

If the causal propagator contributes, then its support requires

\[
K^2=0.
\]

Since

\[
K^2=2p\cdot q
\]

for `p^2=q^2=0`, the condition `K^2=0` implies

\[
p\cdot q=0.
\]

For nonzero real null vectors in 3+1 Minkowski space this forces `p` and `q` to be collinear/proportional.

Status: `KNOWN_THEOREM` / elementary null-cone geometry; application here is `PROVED_HERE`.

The project result `BJ-C055` established that the real quadratic TT cross-source vanishes on this collinear radiative resonance (equivalently it carries the appropriate `1-c^2` zero).

Therefore, for regular real TT wave packets away from the zero-mode corner,

\[
\boxed{
(G_R-G_A)S_2^{TT}=0.
}
\]

Hence

\[
\boxed{
R_2^{TT}=0
}
\]

for the entire hard nonzero real quadratic radiative sector.

Status: `PROVED_HERE` by combining Green support with BJ-C055.

## 8. Retarded and advanced forced solutions coincide at hard 2PM

Since

\[
(G_R-G_A)S_2^{TT}=0,
\]

one has

\[
\boxed{
G_R S_2^{TT}=G_A S_2^{TT}=G_S S_2^{TT}
}
\]

on the hard nonzero quadratic real TT sector.

Status: `PROVED_HERE`.

Thus opposite time orientation is **not yet dynamically active in the hard TT sector at 2PM**: the retarded and advanced particular solutions coincide on this special source class. The oriented distinction first becomes relevant when a genuine on-shell nonlinear source survives.

The `K=0`/soft/charge/memory corner remains separate.

## 9. Removal of the apparent real resonance pole

For two signed null frequencies write

\[
p^0=s_1\omega_1,
\qquad
q^0=s_2\omega_2,
\qquad
s_a=\pm1,
\]

and let `c=hat p · hat q` denote the spatial directional cosine.

The output wave symbol is

\[
\boxed{
D=2\omega_1\omega_2(s_1s_2-c).
}
\]

Real resonance occurs at

\[
c=s_1s_2.
\]

The quadratic TT source has the real resonant zero recorded in BJ-C055, schematically

\[
S_2^{TT}\propto(1-c^2)\,\mathcal N.
\]

Near either real nonzero resonance, `1-c^2` contains the same linear factor that vanishes in `D`. Therefore the ratio

\[
\frac{S_2^{TT}}{D}
\]

has no physical simple pole there for regular polarizations.

Status: `PROVED_HERE` at the level of the universal resonance factor; the remaining kernel is still generally pseudodifferential/nonlocal, consistently with BJ-C058.

This sharpens BJ-C059: the `1/D` graph is nonlocal but its hard **real three-wave resonance is removable**.

## 10. Fold parity

Under the antichronous sheet exchange, the linear physical perturbation is odd,

\[
h\mapsto-h,
\]

while the quadratic Einstein source is even,

\[
\boxed{S_2[-h,-h]=S_2[h,h].}
\]

Status: `PROVED_HERE` by bilinearity.

Time reversal exchanges the Green operators,

\[
G_R\leftrightarrow G_A.
\]

Therefore

\[
\boxed{C_2=G_S S_2\ \text{is sheet-even},}
\]

and

\[
\boxed{R_2=G_C S_2\ \text{is sheet-odd}.}
\]

Status: `PROVED_HERE`.

At hard real 2PM, `R_2^{TT}=0`, so the explicit forced TT correction is purely common/even, exactly matching the previously derived nonlinear Weyl parity benchmark.

## 11. Synthesis with the instantaneous graph and five-wave no-go

At hard 2PM:

\[
\boxed{
\text{no real on-shell quadratic TT source}
\Rightarrow
\text{retarded}=\text{advanced}
\Rightarrow
\text{instantaneous pseudodifferential common graph exists}.
}
\]

This is the same regime in which the project successfully constructed the nonresonant `F_2^{TT}` graph.

At higher order, the project already has real non-collinear hard resonances and a nonzero five-graviton amplitude. Therefore one should expect a genuinely nonzero causal-propagator piece at some higher order.

Status: `CONJECTURE` for the first explicit nonzero order of the Born-Janus relative Green response; existence of the relevant hard scattering obstruction is already `PROVED_HERE`/`KNOWN_THEOREM` in the stationary-symmetry analysis.

This suggests a coherent division of labor:

- low hard orders without real resonance admit an instantaneous pseudodifferential forced graph;
- when genuine on-shell nonlinear radiation appears, the oriented history-level `G_R/G_A` completion supplies a source-determined homogeneous relative field instead of demanding a stationary phase-space involution.

Status: `CONJECTURE` as an all-order completion strategy.

## 12. Next falsifier

The next decisive step is to identify the **first nonlinear order with nonzero real on-shell source in the oriented common/relative recursion**, rather than infer it only from scattering. The five-graviton sector is the natural target because the project already has an explicit nonzero real MHV benchmark there.

If the corresponding causal relative response cannot be made compatible with the deck/JSG grading and one-parent Noether identities, the oriented Green route fails at the first genuinely radiative nonlinear order.
