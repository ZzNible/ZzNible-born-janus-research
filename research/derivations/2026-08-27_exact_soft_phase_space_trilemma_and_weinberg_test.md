# Exact soft phase-space trilemma and Weinberg soft-graviton test

Date: 2026-08-27

## 1. Purpose

The previous soft-BMS pass found a hard/soft sign mismatch using an abstract extended phase-space split. This note checks the result against the **explicit physical phase spaces and Dirac brackets** of He-Lysov-Mitra-Strominger (HLMS), arXiv:1401.7026v2, and then subjects the surviving Janus interpretation to Weinberg's leading soft-graviton theorem.

The outcome is twofold:

1. the hard/soft canonical mismatch is real and can be sharpened into a trilemma; no smooth nonlinear hard-soft correction can repair it at the Minkowski tangent while keeping the standard minimal BMS phase space and PT/JSG equivariance;
2. Weinberg's soft theorem **refutes** an opposite sign inserted as a species-dependent graviton coupling at fixed positive parent momentum, but it does **not** refute the Janus sign when that sign comes from the oriented momentum/readout `P_-=-P_+` with a universal spin-2 coupling.

The second point strongly favors the project's existing strategy: the Janus sign must come from reconstruction/readout kinematics, not from a second negative spin-2 kinetic term or an ad hoc negative gravitational coupling constant.

## 2. Primary external source

Temple He, Vyacheslav Lysov, Prahar Mitra and Andrew Strominger,
*BMS Supertranslations and Weinberg's Soft Graviton Theorem*, JHEP 05 (2015) 151, arXiv:1401.7026v2.

HLMS explicitly construct the physical phase spaces `Gamma^+` and `Gamma^-` containing radiative modes plus the required soft boundary modes, derive the modified Dirac brackets, construct canonical BMS supertranslation generators, and prove equivalence of the diagonal BMS Ward identity with Weinberg's leading soft-graviton theorem.

Status: `KNOWN_THEOREM`.

Relevant source equations are HLMS (2.10), (2.18)-(2.23), (2.27)-(2.33), (3.1)-(3.4), and (4.7)-(4.8).

## 3. Exact HLMS phase-space brackets

At `I+`, HLMS use boundary fields `C,N` together with the finite-retarded-time shear `C_zz(u)`. Their nonzero brackets include schematically

\[
\{C_{\bar z\bar z}(u),C_{ww}(u')\}_+
=+8\pi G\,\Theta(u-u')\,\delta^2\gamma,
\]

\[
\{C,C_{ww}(u)\}_+=-8G\,K,
\]

\[
\{N,C_{ww}(u)\}_+=+16G\,K,
\]

\[
\boxed{\{N,C\}_+=+16G\,L.}
\]

At `I-`, with boundary fields `D,M` and finite-advanced-time shear `D_zz(v)`, they obtain

\[
\{D_{\bar z\bar z}(v),D_{ww}(v')\}_-
=+8\pi G\,\Theta(v-v')\,\delta^2\gamma,
\]

\[
\{D,D_{ww}(v)\}_-=+8G\,K,
\]

\[
\{M,D_{ww}(v)\}_-=+16G\,K,
\]

\[
\boxed{\{M,D\}_-=+16G\,L.}
\]

Here `K,L` denote the fixed angular kernels displayed explicitly in HLMS (2.23), (2.29).

Status: `KNOWN_THEOREM`.

Differentiating the finite-time brackets gives the news-news brackets. The soft-boundary brackets with the **news** vanish because the soft-shear kernels are independent of `u` or `v`:

\[
\boxed{\{C,N_{zz}(u)\}=\{N,N_{zz}(u)\}=0}
\]

and similarly at `I-`.

Status: `PROVED_HERE` directly from the HLMS brackets.

Therefore the minimal HLMS phase space admits, at the linearized level, a clean spectral split into nonzero-frequency radiative news and a zero-frequency soft canonical pair, even though the integrated shear coordinates have nonzero hard-soft brackets.

## 4. PT-conjugated supertranslation parameter

The leading BMS vector at `I+` is `f partial_u`. Under the common-orientation PT/deck fold

\[
u\mapsto-v,
\qquad
\Omega\mapsto\mathcal A\Omega,
\]

it becomes

\[
\boxed{f\partial_u\mapsto-(\mathcal A^*f)\partial_v.}
\]

Hence the PT-conjugated BMS automorphism is

\[
\boxed{\alpha_{PT}f=-\mathcal A^*f.}
\]

Status: `PROVED_HERE`.

This must be distinguished from the standard **diagonal scattering** matching of HLMS,

\[
\boxed{f^-=f}
\]

after their antipodal labeling of the same null generator.

Status: `KNOWN_THEOREM` (HLMS 3.3).

## 5. Hard news is anti-Poisson under the PT fold

The outgoing news bracket is

\[
\{N_{\bar z\bar z}(u),N_{ww}(u')\}_+
=-16\pi G\,\partial_u\delta(u-u')\,\delta^2\gamma.
\]

The incoming bracket has the same intrinsic form in `v`.

For the Janus hard fold, the odd metric/shear tangent plus time reversal gives an **even news** map

\[
\boxed{M_{AB}(v)=\mathcal A^*N_{AB}(-v).}
\]

Substituting `v=-u` in the incoming bracket reverses the derivative of the delta distribution and yields

\[
\boxed{\mathcal J_h^*\{M,M\}_-=-\{N,N\}_+.}
\]

Status: `PROVED_HERE`.

Thus the hard radiative PT/Janus fold is anti-Poisson, equivalently anti-symplectic, exactly as found previously in Cauchy and Ashtekar-Streubel language.

## 6. BMS equivariance fixes the soft Goldstone sign

HLMS give

\[
\boxed{\{T^+(f),C\}=-2f,}
\]

\[
\boxed{\{T^-(f^-),D\}=+2f^-.}
\]

Status: `KNOWN_THEOREM` (HLMS 2.31, 2.33).

Let the PT/fiber readout act on the Goldstone mode as

\[
D=s_C\,\mathcal A^*C.
\]

Demanding equivariance with the PT-conjugated parameter `f^-=alpha_PT f=-A^*f` gives

\[
-2s_C\mathcal A^*f
=+2(-\mathcal A^*f),
\]

hence

\[
\boxed{s_C=+1.}
\]

Status: `PROVED_HERE`.

Thus the PT/JSG-equivariant Goldstone mode is fiber-even.

## 7. The soft memory/zero mode is also even

From the hard news map

\[
M_{zz}(v)=\mathcal A^*N_{zz}(-v),
\]

and the HLMS definitions

\[
D_z^2N=\int du\,N_{zz},
\qquad
D_z^2M=\int dv\,M_{zz},
\]

one obtains

\[
\boxed{M=+\mathcal A^*N}
\]

up to the four `l=0,1` zero modes projected out by `D_z^2`.

Status: `PROVED_HERE`.

Therefore on the physical soft canonical pair,

\[
\boxed{(C,N)\mapsto(+\mathcal A^*C,+\mathcal A^*N).}
\]

## 8. Exact hard/soft Poisson-sign mismatch

The HLMS soft bracket has the same intrinsic sign at `I+` and `I-`:

\[
\{N,C\}_+=+16GL,
\qquad
\{M,D\}_-=+16GL.
\]

Since both soft variables are even under the PT/JSG-equivariant fold,

\[
\boxed{\mathcal J_s^*\{M,D\}_-=+\{N,C\}_+.}
\]

Status: `PROVED_HERE`.

Hence:

\[
\boxed{\text{hard news block: anti-Poisson},}
\]

\[
\boxed{\text{soft canonical block: Poisson}.}
\]

Status: `PROVED_HERE` directly from the exact HLMS brackets.

This confirms the abstract hard/soft sign split of the preceding pass without assuming a guessed soft symplectic form.

## 9. PT/JSG-BMS-canonical trilemma

Consider the three requirements:

**A. PT/JSG translation automorphism**

\[
\alpha f=-\mathcal A^*f
\]

on the PT-conjugated BMS generator.

**B. BMS equivariance** of the sheet/readout map.

**C. One global Poisson or anti-Poisson map** between the minimal HLMS phase spaces `Gamma^+` and `Gamma^-`.

A+B force the Goldstone sign `s_C=+1`, and the news integration forces the soft memory sign `s_N=+1`. Hence the soft block is Poisson while the hard block is anti-Poisson, violating C.

Therefore

\[
\boxed{A+B+C\ \text{cannot all hold}.}
\]

Status: `PROVED_HERE` under the HLMS minimal phase-space assumptions.

Equivalently, the completion class

\[
\boxed{
\text{PT/JSG-equivariant sheet map that is globally canonical/anti-canonical on minimal BMS data}
}
\]

is

\[
\boxed{\texttt{REFUTED}.}
\]

## 10. The alternative sign gives standard diagonal BMS, not PT/JSG

If instead one chooses

\[
D=-\mathcal A^*C,
\]

then the soft pair can be made anti-Poisson together with the hard block. But the Goldstone transformation is then equivariant with

\[
\boxed{f^-=+\mathcal A^*f,}
\]

which is the standard diagonal/antipodal scattering identification rather than the PT/JSG translation automorphism.

Status: `PROVED_HERE`.

This is consistent with the actual HLMS matching condition near spatial infinity,

\[
C=-D,
\qquad
f^-=f
\]

in their antipodally identified labeling.

Status: `KNOWN_THEOREM`.

Thus standard GR scattering canonical matching and the Janus PT/JSG charge readout are mathematically distinct maps and must not be identified.

## 11. No smooth nonlinear hard-soft repair at the Minkowski tangent

Could a nonlinear map

\[
\mathcal J=\mathcal J_0+O(z^2)
\]

or a nonlinear hard-soft mixing repair the global canonical sign?

At the reference vacuum, any smooth canonical or anti-canonical map must already satisfy at tangent level

\[
(D\mathcal J_0)^*\Omega_0=\pm\Omega_0.
\]

Status: `KNOWN_THEOREM` / differentiation of the symplectic-map condition.

But the exact tangent action established above has opposite signs on the hard and soft nondegenerate blocks.

A quadratic or higher correction cannot change this order-zero tangent obstruction.

Status: `PROVED_HERE`.

Could one add a **linear** hard-soft mixing? The hard sector is the nonzero-frequency news sector while `C,N` are zero-frequency boundary modes. A map intertwining time translations with PT sends the zero eigenspace of the translation generator to the zero eigenspace. Hence a regular linear intertwiner cannot mix a strictly zero-frequency soft mode into a nonzero-frequency hard mode.

Status: `PROVED_HERE` under the standard spectral split and regularity assumption.

The HLMS brackets make this explicit: the soft variables have zero brackets with the news, while their nonzero cross brackets are with the **integrated shear**, which contains the zero-mode component.

Therefore

\[
\boxed{
\text{smooth nonlinear hard-soft cross terms cannot repair the canonical-sign mismatch at the Minkowski tangent}
}
\]

without changing the linear asymptotic phase space, introducing extra boundary structure, or abandoning the demand that the sheet map itself be globally canonical/anti-canonical.

Status: `PROVED_HERE` under the stated assumptions.

This answers the immediate open question from the preceding pass.

## 12. Consequence for the one-parent program

The no-go does **not** refute a one-parent/two-readout architecture because the physical readout maps need not themselves be canonical transformations of the complete parent BMS phase space.

The surviving minimal interpretation is:

\[
\boxed{
\text{one parent canonical BMS/scattering phase space}
+\text{noncanonical PT/JSG physical readouts}.
}
\]

Status: `CONJECTURE` as a full Born-Janus completion; logical survival after the no-go is `PROVED_HERE`.

If one insists on a two-copy oriented symplectic graph realization, additional boundary/edge structure is required already at the soft tangent level.

Status: `PROVED_HERE` under the HLMS phase-space assumptions.

## 13. Weinberg leading soft-graviton theorem

HLMS review the universal leading soft factor

\[
\boxed{
\mathcal M_{n+1}(q)
\xrightarrow{q\to0}
\frac\kappa2\sum_i\eta_i
\frac{p_i^\mu p_i^\nu}{p_i\cdot q}\,arepsilon_{\mu\nu}(q)
\,\mathcal M_n,
}
\]

where `eta_i=+1` for outgoing and `-1` for incoming external legs in the conventional all-positive-energy bookkeeping.

Status: `KNOWN_THEOREM` (Weinberg; HLMS 4.7).

Gauge invariance under

\[
\delta\varepsilon_{\mu\nu}=q_\mu\Lambda_\nu+q_\nu\Lambda_\mu
\]

reduces to total momentum conservation,

\[
\boxed{\sum_i\eta_i p_i^\mu=0.}
\]

Status: `KNOWN_THEOREM` (HLMS 4.8).

Weinberg's spin-2 S-matrix argument further implies equality of gravitational and inertial mass/universal spin-2 coupling under its Lorentz-invariance and pole-structure assumptions.

Status: `KNOWN_THEOREM` (Weinberg, Phys. Rev. 135, B1049 (1964)).

## 14. Opposite coupling sign at fixed positive parent momentum is forbidden

Suppose one keeps all external particles in the same positive-energy parent momentum representation `p_i`, but assigns a species-dependent graviton coupling sign

\[
g_i=\chi_i\kappa,
\qquad
\chi_i=\pm1.
\]

The soft gauge variation is then proportional to

\[
\sum_i\eta_i\chi_i p_i^\mu.
\]

Ordinary momentum conservation

\[
\sum_i\eta_i p_i^\mu=0
\]

does not make this vanish for arbitrary processes containing both signs.

Therefore a theory with the same parent momentum representation but ad hoc opposite spin-2 coupling signs for independent species violates the universal soft-graviton consistency condition in generic mixed processes.

Status: `REFUTED` under Weinberg's assumptions.

This eliminates the naive completion

\[
\boxed{\text{positive-energy matter}_+ + \text{positive-energy matter}_- + \text{manual }\kappa_-=-\kappa_+.}
\]

## 15. Oriented momentum grading produces the Janus sign without changing `kappa`

Now instead keep a **universal** spin-2 coupling `kappa` and define the parent/oriented physical momentum carried by an external sheet state as

\[
\boxed{P_i^\mu=\chi_i p_i^\mu,}
\]

with

\[
\chi_+=+1,
\qquad
\chi_-=-1
\]

for the folded JSG translation grading.

Status: `SOURCE_JANUS` for the odd translation grading; this momentum parametrization is the current completion ansatz.

Then the universal Weinberg factor written in terms of the physical parent charges is

\[
\frac{P_i^\mu P_i^\nu}{P_i\cdot q}
=\chi_i\frac{p_i^\mu p_i^\nu}{p_i\cdot q}.
\]

Status: `PROVED_HERE`.

Thus the **effective opposite gravitational sign** of the minus sector appears automatically from the odd momentum readout while the coupling constant remains universal.

The gauge variation is proportional to

\[
\boxed{\sum_i\eta_iP_i^\mu,}
\]

so it vanishes whenever the one-parent Noether/Poincare charge is conserved.

Status: `PROVED_HERE` algebraically.

Therefore Weinberg's leading soft theorem does **not** by itself refute the Janus sign if the sign is carried by the oriented momentum representation/readout rather than by a species-dependent negative gravitational coupling.

Status: `PROVED_HERE` within the soft-factor algebra.

## 16. Relation to the project's linear chain-rule source

The one-parent matter variation already gives at linear order a relative source of the form

\[
\boxed{T_+-T_-}
\]

from opposite readout Jacobians.

Status: prior `PROVED_HERE`.

The soft-factor result above is the asymptotic S-matrix analogue:

\[
\boxed{
\text{same universal graviton}
+\text{opposite oriented momentum/readout}
\Longrightarrow
\text{effective relative gravitational sign}.
}
\]

Status: `PROVED_HERE` as a structural equivalence between the two linear sign mechanisms.

This is precisely why the project should not return to two independent Einstein-Hilbert sectors or to a negative spin-2 coupling constant.

## 17. What is not proved

The algebraic soft compatibility does **not** establish a quantum theory containing both time orientations.

In particular, it does not prove:

- a positive-definite Hilbert space carrying both oriented sectors;
- a standard spectral condition in one common time orientation;
- vacuum stability against mixed-sector production;
- crossing/analyticity for mixed-sheet amplitudes;
- a unitary `S` matrix with the two-boundary retarded/advanced reconstruction;
- a nonperturbative definition of the minus-sector asymptotic states.

All such claims remain `CONJECTURE`/open.

The standard common-time interpretation in which actual negative-energy states interact in an ordinary Hilbert space remains potentially unstable and must not be declared solved merely because the own-future classical Hamiltonian is positive.

Status: `PROVED_HERE` as a scope limitation; stability itself is open.

## 18. Strategic consequence

The soft/BMS/QFT frontier now gives a sharp separation:

\[
\boxed{
\text{globally canonical PT/JSG sheet map on minimal BMS phase space}
}
\]

is `REFUTED`, but

\[
\boxed{
\text{universal spin-2 soft coupling with Janus sign encoded in oriented momentum/readout}
}
\]

passes the leading soft-factor gauge-invariance test.

Status: `PROVED_HERE` under the stated assumptions.

The next decisive QFT test is no longer the leading soft theorem. It is the **spectral/unitarity problem**: construct the asymptotic one-particle representation and inner product for an opposite-time-orientation minus state, then determine whether mixed plus/minus gravitational scattering admits a unitary optical theorem without allowing a vacuum decay channel with unbounded common-time energy.

A failure there would be a much stronger no-go than the leading soft-graviton constraint.
