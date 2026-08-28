# Normal redressing master counterterm and York scalar/longitudinal verticality

Date: 2026-08-28

## 1. Purpose

The previous Route-A pass found two successive hard TT mutual-readout residues:

1. the leading cross Hessian `G_{3,pp}` at `O(epsilon mu_+ mu_-)`;
2. the next Poisson-curvature term

   \[
   \omega^{AB}=\{K^A,K^B\},
   \qquad
   K^A=\frac{\delta G_3}{\delta p_A},
   \]

   at `O(epsilon^2 mu_+ mu_-)`.

Both were cancelled by York-clock/FP terms. The outstanding architectural question was whether those source-dependent off-section terms are **forced by the one-parent normal redressing**, or whether they were merely repairs added after seeing the anomaly.

This note answers that question for the isolated hard TT common-readout channel.

The central result is a single master identity:

\[
\boxed{
\Delta_TK=-T\,\{K,C_m\}
}
\]

for the first normal gauge-unfixing/redressing correction. When the matter flow of `K` is evaluated one order further, it automatically contains **both** the old `G_{3,pp}` correction and the new `omega` correction.

Therefore the two previously written FP counterterms are not independent guesses: they are the first two terms in the same local normal-redressing expansion.

The second result is that the source dependence of the York scalar/longitudinal reconstruction enters the state-dependent pull-over only through the existing Diff/Gauss ideal. It cannot by itself create a new compact-support horizontal scalar constraint if the pull-over is the geometric algebroid morphism already constructed.

This is still not a proof of the complete scalar algebra. It removes two specific remaining ambiguities.

## 2. Local gauge-unfixing theorem used

On a regular gauge-fixing patch with gauge conditions `chi^alpha=0`, first-class constraints `C_alpha`, normalized constraints `bar C_alpha`, and FP matrix

\[
M^\alpha{}_\beta=\{\chi^\alpha,C_\beta\},
\]

the local complete-observable/gauge-unfixing extension of a section functional `f` begins as

\[
\boxed{
\mathcal I[f]
=f-\chi^\alpha\{f,\bar C_\alpha\}+O(\chi^2).
}
\]

The invariant map is a Poisson homomorphism to the reduced Dirac bracket weakly on the regular patch.

Primary references already used in the project:

- B. Dittrich, *Partial and Complete Observables for Hamiltonian Constrained Systems*, arXiv:gr-qc/0411013;
- B. Dittrich, *Partial and Complete Observables for Canonical General Relativity*, arXiv:gr-qc/0507106;
- J. M. Pons, D. C. Salisbury, K. A. Sundermeyer, *Gravitational observables, intrinsic coordinates, and canonical maps*, arXiv:0902.0401.

Status: `KNOWN_THEOREM`.

For the present normal block use the normalized York clock convention

\[
\boxed{
\{T,C_G[N]\}=N
}
\]

or equivalently

\[
\{C_G[N],T\}=-N.
\]

Status: prior `PROVED_HERE` on the nonzero-mode York patch.

## 3. Matter convention and the two response combinations

Use the convention-neutral parent matter scalar

\[
\boxed{
C_m[N]
=H_+[N;Q_+]
+\chi H_-[N;Q_-],
\qquad \chi^2=1.
}
\]

The proper-future convention is `chi=-1`; the folded convention is `chi=+1`.

On the reduced hard TT section keep only the already-established common 2PM readout,

\[
Q_+^A=q^A+K^A,
\qquad
Q_-^A=-q^A+K^A,
\]

with

\[
K^A=G_{3,p_A}.
\]

Define the metric responses

\[
\Pi_{\sigma A}:=\frac{\delta H_\sigma}{\delta Q_\sigma^A}
\]

and the two orientation-dependent combinations

\[
\boxed{
D_A:=\Pi_{+A}-\chi\Pi_{-A},
\qquad
S_A:=\Pi_{+A}+\chi\Pi_{-A}.
}
\]

The letters are only shorthand here:

- `D` multiplies the odd direct `q` derivative;
- `S` multiplies the common `K` derivative.

Status: `PROVED_HERE`.

## 4. Exact matter flow of the common readout through the next order

To the required response-linear order,

\[
\frac{\delta C_m[N]}{\delta p_C}
=K^B{}_{,p_C}\,N S_B,
\]

while

\[
\frac{\delta C_m[N]}{\delta q^C}
=N D_C+K^B{}_{,q^C}\,N S_B.
\]

Hence

\[
\begin{aligned}
\{K^A,C_m[N]\}
=&\;K^A{}_{,q^C}K^B{}_{,p_C}\,N S_B\\
&-K^A{}_{,p_C}\,N D_C\\
&-K^A{}_{,p_C}K^B{}_{,q^C}\,N S_B.
\end{aligned}
\]

Define

\[
K_p^{AC}:=K^A{}_{,p_C}=G_{3,p_Ap_C}
\]

and

\[
\boxed{
\omega^{AB}
:=K^A{}_{,q^C}K^B{}_{,p_C}
-K^A{}_{,p_C}K^B{}_{,q^C}
=\{K^A,K^B\}.
}
\]

Then

\[
\boxed{
\{K^A,C_m[N]\}
=-K_p^{AC}(N D_C)
+\omega^{AB}(N S_B)
}
\]

through the displayed order, with DeWitt integrations understood.

Status: `PROVED_HERE`.

This is the key identity. The `G_{3,pp}` and `G_3^2/G_{3,pq}` effects are consecutive terms of the **same matter normal flow of `K`**.

## 5. The master normal-redressing correction

The first complete-observable/gauge-unfixing correction of the common reduced functional is

\[
\boxed{
\Delta_TK
=-T\{K,C_m\}
}
\]

for the source-dependent part of the lower-order normal flow.

Using the previous section,

\[
\boxed{
\Delta_TK
=+T K_p D
-T\omega S
+\cdots.
}
\]

Status: `PROVED_HERE` on the regular York patch and at the displayed perturbative order.

The first term is exactly the previously derived orientation-neutral formula

\[
\Delta_TK\supset
T G_{3,pp}(\Pi_+-\chi\Pi_-).
\]

The second term is the previously missing next-order normal reaction

\[
\boxed{
\Delta_TK\supset
-T\omega(\Pi_++\chi\Pi_-).
}
\]

Thus the `omega` correction was not an independent new mechanism.

## 6. One master scalar counterterm generates both previous cancellations

The common readout enters the two matter scalars with response `S`. Therefore the scalar correction induced by the first normal redressing is simply

\[
\boxed{
C_{FP}^{(T)}[M]
=\langle M S,\Delta_TK\rangle
}
\]

through first order in the clock.

Substituting the master formula gives

\[
\boxed{
C_{FP}^{(T)}[M]
=\langle M S,TK_pD\rangle
-\langle M S,T\omega S\rangle
+\cdots.
}
\]

Status: `PROVED_HERE`.

### 6.1 Leading `G_{3,pp}` term

The cross-sector part of

\[
\langle M S,TK_pD\rangle
\]

is precisely the clock term whose antisymmetrized bracket with the linear gravitational scalar gives

\[
-2\chi X_{G_{pp}}[N,M],
\]

cancelling the naive mutual-readout residue

\[
+2\chi X_{G_{pp}}[N,M].
\]

Status: prior `PROVED_HERE`, now derived from the master formula.

### 6.2 Next `omega` term

Because `omega` is antisymmetric as a DeWitt kernel,

\[
\omega^{AB}(x,y)
=-\omega^{BA}(y,x),
\]

the cross-sector part of

\[
-\langle M S,T\omega S\rangle
\]

can be written

\[
\boxed{
C_{FP,\omega}^{(T)}[M]
=\chi\iint
[T(x)M(y)-M(x)T(y)]
\Pi_{+A}(x)\omega^{AB}(x,y)\Pi_{-B}(y).
}
\]

Status: `PROVED_HERE` by antisymmetrizing the kernel and expanding `S=Pi_++chi Pi_-`.

This is exactly the `Delta C_omega` term introduced in the preceding Poisson-curvature pass.

Therefore the old cancellation

\[
\mathcal R_\omega
+\mathcal R_{\omega,FP}=0
\]

is now seen to be **forced by the same normal redressing that produced the leading cross-Hessian cancellation**.

Status: `PROVED_HERE`.

## 7. Not an ad hoc matter-dependent physical metric

There are two equivalent local representations through first order in the gauge clock.

### Representation A — redressed readout

Use

\[
K\rightarrow K+\Delta_TK
\]

inside the matter Hamiltonians.

This makes the off-section expression of the reduced horizontal functional explicitly source dependent.

### Representation B — fixed gravitational readout plus scalar counterterm

Keep the physical reduced readout

\[
K=K[z]
\]

as a functional of the single gravitational canonical state and instead add

\[
C_{FP}^{(T)}
\]

to the off-section scalar generator.

Taylor expansion gives

\[
C_m[K+\Delta_TK]
=C_m[K]+C_{FP}^{(T)}+O(T^2),
\]

so the two representations agree to the displayed order.

Status: `PROVED_HERE`.

Consequently the required source-dependent normal correction does **not** force the on-section physical metric readout to become an independent functional of matter. It may be represented as an off-section constraint/gauge-completion term while preserving

\[
\boxed{
g_\pm=\mathscr E_\pm[z]}
\]

on the physical section.

Status: `PROVED_HERE` locally/perturbatively.

This removes the strongest form of the previous warning that the FP repair might automatically violate the one-gravitational-state architecture.

However it does **not** prove that a manifestly covariant projectable action generates this counterterm automatically. That action-level origin remains `CONJECTURE`.

## 8. Exactness / moment-map integrability of this isolated correction

At the tested order the counterterm is an explicit scalar functional on the existing phase space:

\[
C_{FP}^{(T)}[N]
=\text{functional of }(z,\psi_\pm,\pi_\pm),
\]

with no new canonical coordinate.

Therefore its contribution to the normal one-form is exact:

\[
\delta C_{FP}^{(T)}[N].
\]

There is no independent local integrability obstruction associated with the isolated `G_{pp}` or `omega` channels once the normal-redressing term is included.

Status: `PROVED_HERE`.

This is weaker than proving the full moment map because the other same-order sectors have not all been included.

## 9. York scalar/longitudinal reconstruction and descriptor dependence

On the regular York-reduced patch the scalar and longitudinal gravitational variables are solved as dependent functionals

\[
Y[x]=(\psi,W_i)=Y[h^{TT},p_{TT};\text{matter}_+,\text{matter}_-].
\]

At leading order,

\[
\Delta\psi=-\frac\kappa4\rho_{rel},
\qquad
\Delta_LW_i=\frac12j_i^{rel},
\]

with the appropriate orientation convention understood.

Status: prior `PROVED_HERE` for the regular nonzero-mode/asymptotically-flat solve.

The geometric descriptor map is

\[
\boxed{
\Phi_{-,z}=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.
}
\]

If `Y` is substituted into the branch frames/normals, `Phi_-` becomes matter dependent indirectly through the solved gravitational state.

This does **not** create a new gauge generator. The exact state-dependent algebroid identity is

\[
\boxed{
\Phi_-([u,v]_+)
=[\Phi_-u,\Phi_-v]_-
+(R_u\Phi_-)v-(R_v\Phi_-)u.
}
\]

Status: prior `PROVED_HERE` kinematically for the geometric pull-over.

The reaction terms contain all functional derivatives of `Phi_-`, including derivatives passing through

\[
Y=Y[\text{matter}_+,\text{matter}_-].
\]

In the canonical scalar bracket these descriptor-reaction terms multiply the already-existing spatial Diff/Gauss generators. Therefore they lie in the gauge ideal.

Status: `PROVED_HERE` conditional only on using the genuine geometric pull-over rather than freezing the descriptor map.

Thus the **matter dependence of the York scalar/longitudinal solution inside the pull-over cannot by itself produce a compact-support horizontal scalar anomaly**.

It can change the state-dependent coefficient of the parent Diff/Gauss term, which is expected.

## 10. Why freezing the York/pull-over dependence would give a false anomaly

Suppose one computes the branch matter scalar brackets using `q_+ != q_-` but freezes `Phi_-` as a state-independent descriptor identification.

Then the two branch structure functions differ and one obtains a mismatch proportional schematically to

\[
(q_-^{ij}-q_+^{ij})(N\partial_jM-M\partial_jN).
\]

Status: prior `PROVED_HERE` in the TT benchmark and equally present for scalar/conformal differences.

But differentiating the true geometric pull-over produces the missing reaction term

\[
(R_N\Phi_-)M-(R_M\Phi_-)N,
\]

which is precisely required by the algebroid identity.

Status: `PROVED_HERE`.

Therefore a scalar/longitudinal calculation that substitutes the elliptic York potentials into `q_\pm` while keeping the lapse/shift pull-over frozen is not a valid falsifier of the one-Diff architecture.

## 11. What remains genuinely open at the same order

The following are now separated.

### Removed as independent anomalies

1. leading `G_{3,pp}` mutual readout residue — repaired by the first term of the master normal redressing;
2. next `omega={K,K}` mutual residue — repaired by the second term of the same master normal redressing;
3. matter dependence of York scalar/longitudinal variables **inside the descriptor map** — contributes through the Diff/Gauss ideal when the geometric pull-over is used.

Status: `PROVED_HERE` under the stated hard/regular assumptions.

### Still open

1. whether one projectable first-order Route-A action generates the master counterterm automatically rather than only its gauge-fixed Hamiltonian representative;
2. the complete normal transformation of the branch lapses and normals when the physical metric readout depends on canonical momentum;
3. terms from nonlinear matter Hamiltonian dependence on lapse/spatial metric beyond the response-linear extraction used here;
4. mixed contributions between the hard TT `K` block and the York scalar/longitudinal physical readout, not merely descriptor dependence;
5. soft/zero-mode and boundary-charge terms;
6. Route-B comparison with the forced quadratic Legendre square.

No full `H-H` closure theorem is claimed.

## 12. Stronger interpretation of the current frontier

The scalar problem is no longer simply

> can one invent a source-dependent FP term that cancels the cross bracket?

For the first two hard TT orders the answer is now yes, and the term is forced by normal redressing.

The sharper question is

\[
\boxed{
\text{Is the master normal redressing itself the canonical decomposition of one}
\\
\text{projectable Diff/Lorentz-equivariant first-order readout action?}
}
\]

If yes, the most dangerous hard cross-matter anomalies found so far are gauge-completion effects rather than no-gos.

If no, then the cancellation exists only as a gauge-fixed Hamiltonian repair and the simple covariant seed

\[
S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-]
\]

is incomplete.

Status: `PROVED_HERE` as the logical fork; existence of the first option remains `CONJECTURE`.

## 13. Immediate next falsifier

The next calculation should attack the remaining **mixed TT x York-scalar/longitudinal normal terms**, not the descriptor part already controlled above.

A minimal benchmark is:

1. one hard TT Fourier mode pair generating `K_2^{TT}`;
2. one compact-support matter density/current perturbation generating `psi,W_i` through the York elliptic solve;
3. the full normal flow of `K_2^{TT}` and of the conformal/longitudinal readout under the same lower-order scalar;
4. the master clock counterterm derived above;
5. the geometric state-dependent lapse/shift pull-over.

The target is a term of order schematically

\[
O(\epsilon_{TT}\,\mu_+\mu_-)
\quad\text{or}\quad
O(\epsilon_{TT}^2\,\mu_+\mu_-)
\]

that is **not** Diff/Gauss, not a York constraint solution, and not the variation of the master counterterm.

A surviving compact-support horizontal term there would be the first scalar no-go not already attributable to gauge completion.