# Cauchy graph preservation theorem and Weyl seed

Date: 2026-08-27

## 1. Two kinetic copies + anti-symplectic graph

Let `(P,Omega)` be a gravitational phase space and consider two copies with oriented symplectic form

\[
\Omega_o=\Omega_+-\Omega_-.
\]

Let `J:P->P` be anti-symplectic,

\[
J^*\Omega=-\Omega,
\]

and consider its graph `Gamma_J={(z,Jz)}`. For a Hamiltonian

\[
H_{tot}(z_+,z_-)=H_+(z_+)+H_-(z_-),
\]

the oriented equations are

\[
\dot z_+=X_{H_+},\qquad \dot z_-=-X_{H_-}.
\]

For an anti-symplectic map,

\[
DJ\,X_H=-X_{H\circ J^{-1}}\circ J.
\]

Tangency of the total flow to `Gamma_J` therefore requires

\[
-X_{H_-}(Jz)=DJ\,X_{H_+}(z)
=-X_{H_+\circ J^{-1}}(Jz),
\]

hence, up to a phase-space constant,

\[
\boxed{H_-\circ J=H_+.}
\]

If `H_+=H_-=H_GR`, this is

\[
H_{GR}\circ J=H_{GR},
\]

and because `J` is anti-symplectic,

\[
\boxed{J\circ\Phi_t=\Phi_{-t}\circ J.}
\]

Thus a preserved anti-symplectic second-class graph between two ordinary kinetic GR copies is equivalent to a stationary reversing equivalence of the two Hamiltonian flows. The graph does not provide an independent escape from the reversing-symmetry problem.

Status: `PROVED_HERE`.

The previously established hard five-graviton no-go applies only to the specific asymptotically-trivial stationary dressed-antipode class already recorded in the project; it is not automatically extended here to every deck/oriented graph.

## 2. Correct auxiliary-graph use

The one-phase-space architecture should instead give the second readout no independent gravitational Hamiltonian. Introduce an auxiliary pair `(y,P_y)` and graph constraints

\[
P_y\approx0,\qquad \chi=y-F[z]\approx0
\]

(or a differential implicit version). For

\[
H_T[N]=H_{parent}[N;z,y,\psi_+,\psi_-]+uP_y+v\chi,
\]

stabilization gives, in the explicit graph case,

\[
\dot P_y=0\quad\Rightarrow\quad v=-\frac{\delta H_{parent}}{\delta y},
\]

and

\[
\dot\chi=0\quad\Rightarrow\quad
u=\dot y=DF[z]\,\dot z
\]

(up to the standard extra term when `{F,F}` is nonzero). The multipliers may depend on lapse and matter without making `F` matter-dependent. After Dirac reduction,

\[
H_{red}[N]=H_{parent}[N;z,F[z],\psi_+,\psi_-].
\]

Therefore the normal jet / velocity of the auxiliary metric readout is induced by graph stabilization and the parent dynamics. It is not an independent Cauchy datum.

Status: `PROVED_HERE`.

This resolves the earlier apparent need to make the graph itself matter-dependent merely because the second normal jet is matter-dressed. It does **not** prove scalar-constraint closure; that remains a property of the reduced parent constraint.

## 3. Linear curvature/Weyl Cauchy graph

The published Einstein-tensor conjugacy leaves the vacuum Weyl/homogeneous spin-2 kernel free. A natural way to constrain precisely this missing kernel is to work with electric/magnetic Weyl Cauchy data.

For each sheet, relative to its own unit normal,

\[
E_{ij}=C_{i\mu j\nu}n^\mu n^\nu,
\qquad
B_{ij}={}^\star C_{i\mu j\nu}n^\mu n^\nu.
\]

On a flat vacuum TT background, using

\[
q_{ij}=\delta_{ij}+h^{TT}_{ij},\qquad K=0\text{ at background},
\]

one has, up to the global ADM sign convention,

\[
E^{TT}_{ij}=-\frac12\Delta h^{TT}_{ij},
\]

and

\[
B^{TT}_{ij}=\operatorname{curl}K^{TT}_{ij}
\propto\operatorname{curl}\pi^{TT}_{ij}.
\]

For a nonzero Fourier mode, the symmetric curl is invertible on the two TT helicities and satisfies `curl^2=-Delta` on the TT subspace (with the usual Fourier/sign convention).

Therefore the graph

\[
\boxed{E_-^{TT}+E_+^{TT}=0,}
\]

\[
\boxed{B_-^{TT}-B_+^{TT}=0}
\]

is equivalent, for nonzero modes and fixed sheet orientation convention, to

\[
\boxed{h_-^{TT}=-h_+^{TT},\qquad \pi_-^{TT}=\pi_+^{TT}.}
\]

Status: `PROVED_HERE` in the linear vacuum nonzero-mode TT sector.

## 4. Second-class character

In the oriented convention

\[
\{h_+^A,p_{+B}\}=\delta^A{}_B,
\qquad
\{h_-^A,p_{-B}\}=-\delta^A{}_B,
\]

and a helicity basis where

\[
E^A=a(k)h^A,\qquad B^A=b_A(k)p^A,
\]

with `a(k) != 0` and `b_A(k) != 0` for `k != 0`, define

\[
\chi_E^A=E_-^A+E_+^A,
\qquad
\chi_B^A=B_-^A-B_+^A.
\]

Then

\[
\boxed{
\{\chi_E^A(k),\chi_B^B(k')\}
=-2a(k)b_A(k)\,\delta^{AB}\delta(k+k')
}
\]

and is invertible for each nonzero helicity mode. Thus the curvature graph removes exactly the second radiative TT pair without a TT projector in the defining constraints.

Status: `PROVED_HERE`.

## 5. Linear vacuum propagation with opposite sheet time orientation

The linear vacuum Bianchi system is Maxwell-like,

\[
\partial_{t_+}E_+=\operatorname{curl}B_+,
\qquad
\partial_{t_+}B_+=-\operatorname{curl}E_+.
\]

If the antichronous sheet has its own future coordinate `t_-` with folded identification `t_-=-t_+`, then the folded minus fields satisfy

\[
\partial_t\widetilde E_-=-\operatorname{curl}\widetilde B_-,
\qquad
\partial_t\widetilde B_-=+\operatorname{curl}\widetilde E_-.
\]

Consequently

\[
\widetilde E_-=-E_+,
\qquad
\widetilde B_-=+B_+
\]

is preserved by the linear vacuum Bianchi evolution.

Status: `PROVED_HERE` under the stated folding/orientation convention.

## 6. Relation to JSG/Kerr benchmarks

The project source audit gives JSG grading `P^mu` odd and `J^{mu nu}` even (`SOURCE_JANUS`). The previously derived Kerr benchmark gives

\[
\Psi_2(-M,-a;R)=-\overline{\Psi_2(M,a;R)}.
\]

In a principal frame where the real/imaginary parts of the complex Weyl scalar encode electric/magnetic Weyl pieces, this has the same schematic parity

\[
E\mapsto-E,\qquad B\mapsto+B.
\]

The identification of a universal nonlinear Born-Janus fiber law with

\[
\mathcal W_-=-\overline{\mathcal W_+}
\]

is **not** established; Kerr only supplies a strong benchmark.

Status: `CONJECTURE` for the universal nonlinear law.

## 7. Why this is potentially useful

Einstein equations determine the Ricci part of curvature from matter but leave the vacuum Weyl/homogeneous gravitational data unconstrained. The curvature graph targets exactly that missing sector:

\[
\boxed{\text{Ricci equations from Janus sources} + \text{Weyl Cauchy graph}}
\]

is a more precise candidate meaning of 'conjugate metrics' than Einstein-tensor conjugacy alone.

At linear nonzero modes it is local, gauge-invariant on the physical TT sector, second-class, and compatible with the opposite-time folding. It also separates naturally from zero/soft modes, where the project already uses ADM/Bondi/JSG charge grading.

Status: `CONJECTURE` as a completion architecture.

## 8. Immediate falsifier

Compute the nonlinear 1+3 Bianchi evolution of the graph through the first nontrivial order, including two independent matter sectors and the common 2PM response. The target is not to keep `E_-=-E_+`, `B_-=B_+` exactly; nonlinear common terms are allowed. The question is whether a deformed second-class graph

\[
(E_-,B_-)=\mathscr J_W[E_+,B_+;\text{constrained/common data}]
\]

can be preserved by one parent normal deformation without introducing an independent homogeneous Weyl pair.

Failure by a nonconstraint radiative residual is a genuine no-go for this curvature-graph route.
