# Dirac graph master correction and York HDA connection

**Date:** 2026-09-06

## Purpose

This pass joins three previously separate pieces:

1. the second-class graph auxiliary `(C,P_C)`;
2. the gauge/horizontal reflection `Gamma = 2KQ-I` that gives the Janus difference source;
3. the state-dependent ADM/York pull-over needed for one hypersurface-deformation algebra (HDA).

The main result is a compact master formula for how graph reduction changes the scalar-constraint bracket once the auxiliary readout is actually used by matter.  On the TT/time-symmetric witness it reproduces the known obstruction to a configuration-only same-lapse readout, and it exhibits an explicit York-clock shift that repairs the normal-normal HDA mismatch at first nontrivial order.

This remains a **linear/first-nonlinear-order benchmark**, not a nonlinear completion.

---

## 1. Second-class graph and its inverse

Let `z` denote the true parent variables, and add an auxiliary pair `(C,P)` with

\[
\{C^A,P_B\}=\delta^A{}_B.
\]

Impose

\[
\chi_1=P,\qquad \chi_2=C-F[z].
\]

Write

\[
\Delta^{AB}:=\{F^A,F^B\}_z.
\]

Then, suppressing functional kernels,

\[
\mathcal C_{AB}=\{\chi_A,\chi_B\}
=\begin{pmatrix}
0&-I\\
I&\Delta
\end{pmatrix},
\]

with inverse

\[
\boxed{
\mathcal C^{-1}
=\begin{pmatrix}
\Delta&I\\
-I&0
\end{pmatrix}.
}
\]

Status: `PROVED_HERE`.

The lower-right zero block explains the earlier result that two functions depending only on `z` keep their original bracket after graph reduction.

---

## 2. Master correction for a constraint that uses the auxiliary readout

Let `H_N=H[N;z,C]` be independent of `P`.  Define on the graph

\[
A_N:=\{H_N,P\}=\frac{\delta H_N}{\delta C},
\qquad
B_N:=\{H_N,F\}_z.
\]

Then

\[
\{H_N,\chi_A\}=(A_N,-B_N).
\]

Using the Dirac bracket

\[
\{X,Y\}_D
=\{X,Y\}-\{X,\chi_A\}(\mathcal C^{-1})^{AB}\{\chi_B,Y\},
\]

one obtains

\[
\boxed{
\{H_N,H_M\}_D
=\{H_N,H_M\}
+A_N\Delta A_M
-A_NB_M
+B_NA_M
}
\]

on the graph, with the natural integral/operator contractions in field theory.

Status: `PROVED_HERE`.

This formula is the exact algebraic place where an auxiliary metric/readout can change the scalar algebra.

### Corollary: parent-only constraints

If `H_N` is independent of `C`, then `A_N=0`, hence

\[
\boxed{\{H_N,H_M\}_D=\{H_N,H_M\}.}
\]

This agrees with the previous graph-bracket theorem even when `B_N` is nonzero.

### Corollary: readout-coupled matter

If matter is minimally coupled to `C`, then `A_N` is stress/metric-response data and is generally nonzero.  The graph reduction can then alter the scalar bracket through the displayed three correction terms.

If the matter coupling is treated perturbatively, `A=O(\lambda)` while `B=B_G+O(\lambda)`, so at first order

\[
\boxed{
\delta\{H_N,H_M\}_D
=-A_NB_{G,M}+B_{G,N}A_M+O(\lambda^2).
}
\]

The `A\Delta A` term starts at quadratic source order.

---

## 3. Time-symmetric TT witness: why configuration-only + same lapse fails

Take a flat time-symmetric slice and a TT perturbation `h_ij`, with

\[
q_{+ij}=\delta_{ij}+\epsilon h_{ij},
\qquad
q_{-ij}=\delta_{ij}-\epsilon h_{ij},
\qquad
p^{ij}=0.
\]

Thus

\[
q_+^{ij}=\delta^{ij}-\epsilon h^{ij}+O(\epsilon^2),
\qquad
q_-^{ij}=\delta^{ij}+\epsilon h^{ij}+O(\epsilon^2).
\]

For two normal deformations define

\[
w_j:=N\partial_jM-M\partial_jN.
\]

A minimally coupled matter sector using `q_-` and the same lapse/zero shift has its standard normal-normal bracket proportional to

\[
\beta_-^i=q_-^{ij}w_j
=(\delta^{ij}+\epsilon h^{ij})w_j+O(\epsilon^2).
\]

If the parent HDA is the plus one, the required shift is

\[
\beta_+^i=q_+^{ij}w_j
=(\delta^{ij}-\epsilon h^{ij})w_j+O(\epsilon^2).
\]

Hence

\[
\boxed{
\beta_-^i-\beta_+^i
=2\epsilon h^{ij}w_j+O(\epsilon^2).
}
\]

Now assume the minus spatial readout is configuration-only, `F=F[q]`.  At the time-symmetric point,

\[
\{q_{ij},H_G[N]\}\propto p_{ij}-\tfrac12p\,q_{ij}=0,
\]

therefore

\[
\boxed{B_{G,N}=\{H_G[N],F[q]\}=0}
\]

on this witness.

The first-order graph correction from Section 2 therefore cannot provide the missing `2 epsilon h^{ij} w_j` term.

Conclusion under the explicit assumptions:

\[
\boxed{
\texttt{REFUTED: configuration-only TT-odd readout + state-independent same-lapse/zero-shift pull-over closes the one-HDA on the time-symmetric TT witness.}
}
\]

Status: `PROVED_HERE` for the witness and `REFUTED` for that restricted class.

This is the graph-Dirac form of the earlier configuration-only HDA obstruction.

---

## 4. The York normal clock

Use the linearized ADM convention in which, around flat `p=0`,

\[
\delta_N p^{ij}
=\partial^i\partial^jN-\delta^{ij}\Delta N.
\]

Taking the trace,

\[
\delta_N p=-2\Delta N.
\]

For nonzero spatial modes define

\[
\boxed{\tau_Y:=-\frac12\Delta^{-1}p.}
\]

Then

\[
\boxed{\delta_N\tau_Y=N.}
\]

Status: `PROVED_HERE` in the stated ADM sign convention and with the declared inverse-Laplacian boundary prescription.

This is a gravitationally constructed normal clock; it introduces no new canonical pair.

For spatial gauge, similarly define

\[
X_i:=\Delta^{-1}\left(\partial^jh_{ij}-\frac12\partial_i h\right),
\]

for which

\[
\delta_\xi X_i=\xi_i.
\]

Thus `(tau_Y,X_i)` are the linear York-type gauge coordinates of the parent phase space on the nonzero-mode patch.

---

## 5. Explicit state-dependent pull-over that repairs the TT HDA mismatch

Work on the gauge slice `tau_Y=0` and on the same time-symmetric TT witness.  Let the minus image of a parent pure-normal deformation `(N,0)` contain the state-dependent tangential piece

\[
\boxed{
s_-^i[N;z]
=2\epsilon\,N\,h^{ij}\partial_j\tau_Y.
}
\]

At `tau_Y=0`, the instantaneous shift itself vanishes, but its **state variation does not**.

Using `delta_N tau_Y=N` and `delta_N h_ij=0` at the time-symmetric point,

\[
\delta_N s_-^i[M]
=2\epsilon M h^{ij}\partial_jN,
\]

and therefore

\[
\boxed{
\delta_Ns_-^i[M]-\delta_Ms_-^i[N]
=-2\epsilon h^{ij}w_j.
}
\]

The intrinsic minus metric bracket gives

\[
q_-^{ij}w_j
=(\delta^{ij}+\epsilon h^{ij})w_j,
\]

so including the state-dependence term gives

\[
\boxed{
q_-^{ij}w_j
+\delta_Ns_-^i[M]-\delta_Ms_-^i[N]
=q_+^{ij}w_j+O(\epsilon^2).
}
\]

Status: `PROVED_HERE` on the stated TT/time-symmetric/gauge-slice benchmark.

This is the explicit first-nontrivial-order HDA repair: the opposite TT spatial metric is compatible with the same parent normal-normal commutator only because the pull-over of lapse/shift is **state dependent** and uses a momentum-built clock.

No extra gravitational pair has been introduced.

---

## 6. Same phase-space connection also gives the source sign

The spatial gauge coordinate `X_i` defines a splitting `Q` with `QK=I` on the chosen patch.  The reflection

\[
\boxed{\Gamma=2KQ-I}
\]

fixes pure spatial-gauge directions and reverses the horizontal physical perturbation.

For a conserved source covector satisfying

\[
T\circ K=0,
\]

one gets

\[
\boxed{T\circ\Gamma=-T.}
\]

Therefore a plus readout with tangent `I` and a minus readout with tangent `Gamma` give the parent linear source

\[
\boxed{T_+-T_-}
\]

on the physical source block.

Status: `PROVED_HERE`; the abstract linear statements in `BornJanus/GaugeConnectionReflection.lean` are **Lean kernel-checked** by successful CI run `34041893783` at commit `7954fc3cde9b6335ff1cfc739d9645d9a57990ee`.

Thus the same relational/gauge-connection language now accounts for both:

- gauge-even / physical-odd readout grading;
- the state-dependent deformation-parameter correction required by the HDA.

---

## 7. Correction to the previous P0 wording: `U` alone is too narrow

Writing

\[
H_{red}[N]=H_{GR}[N]+U[N]
\]

is formally possible, but if the minus sector uses a state-dependent pull-over, `U` is **not merely an extra scalar density evaluated with the same lapse**.  It also contains momentum-dependent matter momentum-constraint pieces generated by the map of deformation parameters.

The correct object to solve for is a pair

\[
\boxed{(g_-[z],\Phi_{-,z})}
\]

where

\[
\Phi_{-,z}:(N,N^i)_{parent}\mapsto(N_-,N_-^i)
\]

is state dependent.

Therefore the central problem is sharpened from

> find a scalar correction `U`

to

> find a readout plus a state-dependent deformation map whose pulled-back matter constraints form one HDA with the parent gravity constraint.

Status: `PROVED_HERE` as a scope correction.

---

## 8. Lie-algebroid morphism equation

Let `u,v` denote parent deformation parameters and `[u,v]_+` their HDA bracket.  The minus metric has its own geometric deformation bracket `[.,.]_-`.  For a state-dependent map `Phi_z`, the bracket of the pulled-back deformations contains anchor/state-variation terms.

The necessary morphism condition is schematically

\[
\boxed{
[\Phi_z u,\Phi_z v]_- 
+ (D_z\Phi[v])X_u
- (D_z\Phi[u])X_v
=\Phi_z([u,v]_+)
}
\]

with the precise anchor/sign convention fixed by the canonical realization.

Status: `PROVED_HERE` as the standard chain-rule commutator identity for a state-dependent parameter map; the displayed sign/order convention is the one used in the TT computation above.

For state-independent `Phi=I`, the derivative terms vanish and the two structure functions must agree, reproducing the conformal/configuration-only obstruction.  In the York TT benchmark, the derivative terms provide exactly the missing `-2 epsilon h^{ij}w_j`.

---

## 9. What is now actually constructed

On the regular nonzero-mode flat TT patch we now possess a coherent **linear/first-nonlinear-order skeleton**:

\[
\boxed{
\begin{array}{c}
\text{one ADM phase space}\\
(\tau_Y,X_i)\text{ composite gravitational gauge coordinates}\\
Q\text{ elliptic gauge connection}\\
\Gamma=2KQ-I\\
Dg_-|_{gauge}=+Dg_+,\quad Dg_-|_{TT}=-Dg_+\\
T_-\circ\Gamma=-T_-\\
\text{state-dependent }\Phi_-\text{ repairing normal-normal HDA at }O(\epsilon)
\end{array}}
}
\]

No new homogeneous TT pair is present.

This is **not** yet a nonlinear Janus theory.  In particular, the following remain open:

- scalar/vector completion away from the TT witness;
- full nonlinear definition of `Phi_-` and the readouts;
- closure of scalar-scalar, scalar-diffeomorphism and Lorentz/Gauss brackets beyond the tested order;
- global/boundary zero modes of `Delta^{-1}`;
- matter backreaction in the state-dependent pull-over;
- Hamiltonian boundedness/stability after full reduction;
- QFT/soft-graviton consistency.

---

## 10. Next falsification target

The next useful calculation is no longer an unconstrained search over scalar deformations.  It is the second-order curvature/closure of the phase-space connection `Phi`:

\[
\mathfrak F_\Phi(u,v)
:=[\Phi u,\Phi v]_-
+(D\Phi[v])X_u-(D\Phi[u])X_v
-\Phi([u,v]_+).
\]

At the tested TT order,

\[
\mathfrak F_\Phi(N,M)=0+O(\epsilon^2).
\]

The decisive question is whether one can choose the next coefficients of `Phi` and of the two readouts so that

\[
\boxed{\mathfrak F_\Phi=0}
\]

through the first genuinely nonlinear scalar/vector couplings **without** introducing a new canonical pair.

If not, the nonzero curvature component gives a precise no-go and identifies which assumption must be relaxed.

---

## Claim-status summary

- `PROVED_HERE`: graph-Dirac master correction `A_N Delta A_M - A_N B_M + B_N A_M`.
- `PROVED_HERE`: parent-only constraints retain their original bracket under graph reduction.
- `PROVED_HERE`: configuration-only readout has zero gravitational normal response on the time-symmetric witness.
- `REFUTED`: configuration-only TT-odd readout with state-independent same lapse/zero shift closes one HDA on that witness.
- `PROVED_HERE`: York normal clock `tau_Y=-1/2 Delta^{-1}p` satisfies `delta_N tau_Y=N` in the stated convention.
- `PROVED_HERE`: state-dependent shift `s_-^i=2 epsilon N h^{ij} partial_j tau_Y` cancels the first-order TT normal-normal HDA mismatch.
- `PROVED_HERE`: gauge reflection/source-difference theorem is Lean kernel-checked at commit `7954fc3...`.
- `PROVED_HERE`: the correct closure unknown is `(g_-[z],Phi_-[z])`, not a same-lapse scalar correction `U` alone.
- `CONJECTURE`: a nonlinear phase-space connection extending this York benchmark closes the full parent HDA without extra gravitational DOF.
