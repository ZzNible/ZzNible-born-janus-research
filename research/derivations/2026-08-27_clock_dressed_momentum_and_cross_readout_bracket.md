# Clock-dressed momentum and the remaining cross-readout scalar bracket

Date: 2026-08-27

## 1. Purpose

The previous raw-ADM principal-symbol no-go showed that an ultralocal readout `Q(q,pi)` cannot transform as a second spatial metric under arbitrary normal deformations because `delta_N pi` contains the Hessian of the lapse. That no-go assumed the raw ADM momentum. This note tests the explicit York-clock dressing already constructed in the project and identifies the next scalar-bracket obstruction.

## 2. ADM/York conventions

Use

\[
\pi^{ij}=\frac{\sqrt q}{2\kappa}(K^{ij}-q^{ij}K)
\]

and the project convention for which, around a flat slice,

\[
\{\pi,H_G[N]\}=-\frac1\kappa\Delta N.
\]

The normalized York clock on nonzero modes is

\[
T=-\kappa\Delta^{-1}\pi,
\]

and the matter-dressed FP-normalized clock `tilde T` satisfies on its gauge slice

\[
\boxed{R_N\widetilde T=N.}
\]

Status: prior `PROVED_HERE`, conditional on invertibility of the FP operator and with zero modes treated separately.

The principal Hessian term in ADM momentum evolution is

\[
R_N\pi^{ij}\big|_{D^2N}
=\frac{\sqrt q}{2\kappa}
\left(D^iD^jN-q^{ij}D^2N\right)
\]

in these conventions.

Status: `KNOWN_THEOREM`.

## 3. Clock-dressed momentum

Define

\[
\boxed{
\Pi_T^{ij}
:=\pi^{ij}
-\frac{\sqrt q}{2\kappa}
\left(D^iD^j\widetilde T-q^{ij}D^2\widetilde T\right).
}
\]

On the clock slice `tilde T=0` pointwise, all spatial derivatives of `tilde T` vanish. Moreover

\[
R_N(D_iD_j\widetilde T)
=D_iD_jN
\]

on that slice because the connection-variation term is multiplied by `D_k tilde T=0`. Therefore

\[
\boxed{
R_N\Pi_T^{ij}\big|_{D^2N}=0.
}
\]

Status: `PROVED_HERE`.

Equivalently, in extrinsic-curvature language,

\[
\boxed{\mathbb K_{ij}:=K_{ij}+D_iD_j\widetilde T}
\]

has no inhomogeneous Hessian-of-lapse term under a normal deformation on the clock slice:

\[
R_N\mathbb K_{ij}=N\,\mathcal F_{ij}
\]

up to the standard shift/Lie-derivative piece and with `mathcal F` containing curvature, `K^2` and matter terms but no spatial derivatives of `N`.

Status: `PROVED_HERE` on the stated slice.

## 4. Linear flat interpretation

At linear order in the vacuum flat benchmark, `tilde T=T` and

\[
\Pi_T^{ij}
=\pi^{ij}
+\frac12\left(\frac{\partial^i\partial^j}{\Delta}-\delta^{ij}\right)\pi.
\]

Its trace is

\[
\delta_{ij}\Pi_T^{ij}
=\pi+\frac12(1-3)\pi=0.
\]

Its divergence differs from the divergence of `pi` by zero:

\[
\partial_j\Pi_T^{ij}=\partial_j\pi^{ij}.
\]

Hence on the linear momentum-constraint surface `partial_j pi^{ij}=0`, `Pi_T` is transverse and traceless. The York-clock dressing is therefore exactly the scalar-gauge projection of the momentum in this benchmark.

Status: `PROVED_HERE`.

This explains why the raw-momentum principal-symbol no-go does not apply unchanged to a clock-dressed Cauchy variable: the dressing is spatially differential/nonlocal through `Delta^{-1}` and carries the missing normal-gauge compensator.

## 5. Module-linearity of algebraic clock-dressed readouts

Let a hatted spatial readout on the clock slice be algebraic in the dressed Cauchy variables,

\[
Q_{ij}=F_{ij}(q,\mathbb K)
\]

with no additional spatial derivatives in `F`. Since

\[
R_Nq_{ij}=2N K_{ij}
\]

and

\[
R_N\mathbb K_{ij}=N\mathcal F_{ij},
\]

one has

\[
\boxed{
R_NQ_{ij}=N\,\mathcal V_{ij}[q,K,\psi_\pm]
}
\]

on the clock slice, apart from the separately treated shift/frame term.

Status: `PROVED_HERE`.

Consequently, for a matter Hamiltonian whose gravitational dependence is only through `Q`,

\[
H_m[M]=\int M\,\mathcal H_m(Q,\psi,p_\psi),
\]

the readout part of the gravitational-matter cross bracket is symmetric in the lapse smearings:

\[
\{H_G[N],H_m[M]\}_{Q}\n-\{H_G[M],H_m[N]\}_{Q}
=0.
\]

Status: `PROVED_HERE` on the clock slice for this algebraic dressed-readout class.

Thus the universal Hessian-of-lapse obstruction can be removed without introducing a new canonical pair. This is only a partial scalar-closure result.

## 6. The remaining cross-sector gravitational bracket

Even when the two matter sectors are kinematically independent, both matter Hamiltonians depend on the same parent gravitational variables through `Q_+` and `Q_-`. Their gravitational Poisson bracket therefore need not vanish.

To leading chain-rule order,

\[
\{H_+[N],H_-[M]\}_{grav}
=\iint d^3x\,d^3y\;
N(x)M(y)\,
\Pi_+^{ij}(x)\,
\mathcal K_{ij|kl}(x,y)\,
\Pi_-^{kl}(y),
\]

where

\[
\boxed{
\mathcal K_{ij|kl}(x,y)
:=\{Q_{+ij}(x),Q_{-kl}(y)\}_{grav}
}
\]

and `Pi_sigma` denotes the metric functional derivative of the corresponding matter Hamiltonian density.

The contribution to the scalar-scalar bracket is therefore

\[
\boxed{
\mathcal A_{+-}[N,M]
=\iint [N(x)M(y)-M(x)N(y)]\,
\Pi_+^{ij}(x)\mathcal K_{ij|kl}(x,y)\Pi_-^{kl}(y).
}
\]

Status: `PROVED_HERE`.

A sufficient condition for this term to vanish for arbitrary independent matter is that the cross-readout bracket be ultralocal without derivatives of the delta function (in particular, zero). At 1PM on the physical configuration block, `Q_+=+h` and `Q_-=-h` depend only on the same configuration variable, so

\[
\mathcal K^{(1)}=0.
\]

Status: `PROVED_HERE`.

## 7. Why the common 2PM response is dangerous after premature reduction

On a reduced gauge slice write schematically

\[
Q_+=h+\frac12c[h,p],
\qquad
Q_-=-h+\frac12c[h,p],
\]

where the common constrained response `c` contains momentum-dependent elliptic pieces, e.g. `Delta^{-1}(p^2)` from the Hamiltonian constraint. Then, to first order in `c`,

\[
\mathcal K(x,y)
=\frac12\{h(x),c(y)\}
-\frac12\{c(x),h(y)\},
\]

which is generically nonlocal when `c` contains an inverse elliptic operator.

Status: `PROVED_HERE`.

### Explicit one-polarization toy

On a circle let

\[
\{h(x),p(y)\}=\delta(x-y),
\qquad
c[p]=-\Delta^{-1}(p^2-\langle p^2\rangle),
\]

and

\[
Q_+=h+\frac12c,
\qquad
Q_-=-h+\frac12c.
\]

Use linear matter couplings

\[
H_+[N]=\int N A Q_+,
\qquad
H_-[N]=\int N B Q_-.
\]

Choose

\[
p=\cos x,\quad A=1,\quad B=\cos x,
\quad N=\cos x,\quad M=\cos3x,
\]

with

\[
\Delta^{-1}\cos(nx)=-n^{-2}\cos(nx)
\]

and the zero mode removed. Direct evaluation gives

\[
\boxed{
\mathcal A_{+-}[N,M]=\frac{2\pi}{9}\neq0
}
\]

up to the overall normalization chosen for the matter/readout coupling.

Status: `PROVED_HERE` for this reduced toy.

This does **not** prove a no-go for the full Born-Janus parent. It proves that the hybrid procedure

\[
\text{solve the common scalar constraint for }c[h,p]
\quad\text{and then insert that solved nonlocal }c
\]

into an otherwise strictly additive unsolved scalar generator is inconsistent in this benchmark unless additional mixed terms compensate the cross-readout bracket.

The correct parent must define the readouts off shell before solving the scalar constraint, or include the forced mixed/canonical terms generated by the proper lift.

## 8. Interpretation

The current scalar-closure problem has therefore separated into three pieces:

1. **normal descriptor/principal symbol:** repaired on the clock slice by the FP-normalized clock and `Pi_T` (`PROVED_HERE`);
2. **branch structure functions:** repaired in the NN benchmark by the state-dependent normal/frame shift `B_N=N(q_-^{-1}-q_+^{-1})d tilde T` (`PROVED_HERE` in the benchmark);
3. **cross-readout symplectic kernel:** controlled by `K={Q_+,Q_-}` and unresolved at nonlinear order.

The third piece is now the sharpest local canonical target.

## 9. Next falsifier

Construct an **off-shell**, clock/spatial-gauge-dressed pair of Cauchy readouts `Q_±[q,pi]` before solving the scalar constraint and compute

\[
\mathcal K_{ij|kl}(x,y)=\{Q_{+ij}(x),Q_{-kl}(y)\}.
\]

The desired outcome is either:

- `mathcal K` is ultralocal / constraint-exact after all compulsory dressing terms, so the independent-matter cross bracket closes; or
- a nonlocal physical kernel survives, establishing a precise no-go for the minimal additive one-parent scalar and forcing a specific mixed Hamiltonian correction.
