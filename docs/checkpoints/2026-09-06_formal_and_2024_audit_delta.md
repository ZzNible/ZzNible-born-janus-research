# Checkpoint — formal verification + 2024 Janus action audit

**Date:** 2026-09-06

This checkpoint records the post-2026-09-04 delta that must be reflected in the canonical ledgers. It does not replace the ledgers; it prevents loss of the exact status distinctions while the large canonical files are batch-synchronized.

## A. Primary-source fork: 2015 constrained bivariation versus 2024 independent metrics

- `SOURCE_JANUS` — The 2015 Petit–d'Agostini constrained variation uses the anti-diagonal rule `δg_+^{-1} = -δg_-^{-1}` (their Eq. 14) as the mathematical definition of the tested Janus geometry.
- `PROVED_HERE` — If an action `S(x,y)` is restricted to a graph `y=G(x)`, stationarity yields only the pulled-back/projected Euler equation `E_x + DG^† E_y = 0`. The anti-diagonal special case gives `E_+ - E_- = 0`; it does not imply the two independent equations separately.
- `SOURCE_JANUS` — The 2024 EPJC action Eq. (80) contains two Einstein–Hilbert sectors and the paper explicitly varies `g` and `gbar` independently in Eqs. (81)–(83).
- `PROVED_HERE` — Therefore the latest audited 2024 variational architecture is not a one-gravitational-state constrained-bivariation theory. Recasting it as one parent phase space is a new completion/modification.

## B. Published pair versus one-state local redundancy

- `PROVED_HERE` — Published FLRW Janus equations evolve two distinct scale factors `a,b` with a shared conserved quantity; the shared constant does not constitute a local relation `b=F(a)`.
- `KNOWN_THEOREM` — The linearized Einstein TT principal symbol is proportional to `g^{αβ}k_αk_β I_TT`.
- `PROVED_HERE` — If one regular local TT equation were an invertible differential consequence of the other, the characteristic null cones would have to coincide; for Lorentzian metrics this forces conformality on the tested patch.
- `REFUTED` — Generic nonconformal published Janus backgrounds cannot be reduced to one metric equation by a regular local invertible TT redundancy.

## C. 2024 interaction tensor: Bianchi and Helmholtz

- `SOURCE_JANUS` — The 2024 paper defines interaction tensors as metric variational derivatives of `𝒮, bar𝒮` and later states that the missing exact nonlinear interaction tensor is imposed/determined by Bianchi / zero divergence.
- `PROVED_HERE` — The equation `∇_μ X^{μν}=J^ν` does not uniquely determine a symmetric tensor. A flat Fourier witness with `k` in the `t-z` plane and `X_xx=a, X_yy=-a` is nonzero and divergence-free.
- `REFUTED` — Bianchi/zero divergence alone uniquely determines the full interaction tensor.
- `KNOWN_THEOREM` — A local Euler–Lagrange expression must satisfy Helmholtz/inverse-variational integrability; its Fréchet derivative is formally self-adjoint modulo the standard boundary/gauge qualifications.
- `REFUTED` — Divergence-free alone establishes that a prescribed interaction tensor comes from the displayed local action.

## D. Matter minimality obstruction

- `PROVED_HERE` — A generic local direct cross-matter action capable of producing an opposite-sector stress tensor also contributes to the opposite-sector matter Euler equation.
- `PROVED_HERE` — For canonical KG, if the interaction Euler expression is only a zeroth-order local multiple `A(x)L_KG`, Helmholtz self-adjointness forces `[L_KG,A]=0`, hence `∇A=0` on a connected patch.
- `REFUTED` — An ordinary real local direct cross action can source the independent opposite metric by generic KG stress while preserving the own-sheet KG solution set up to a nonzero local zeroth-order multiplier.
- `PROVED_HERE` — The determinant-ratio weighted witness that preserves the exact KG equation cancels the opposite-metric dependence and therefore yields zero cross metric variation.
- `PROVED_HERE` — The one-parent chain-rule architecture evades this obstruction because matter remains minimal in `g_±[z]` while variation with respect to `z` produces `(Dg_±)^†T_±`.

## E. Two-EH TT sector and rank-one repair

- `SOURCE_JANUS` — The 2024 paper chooses `κ=-1` to obtain the intended Newtonian interaction signs.
- `PROVED_HERE` — Conditional on no hidden pure-gravity two-derivative terms in `𝒮,bar𝒮`, the displayed two-EH principal TT velocity Hessian has the abstract form `diag(A,-B)`, `A,B>0`, in a common canonical orientation.
- `PROVED_HERE` — This block is nondegenerate and indefinite. The algebraic statement is Lean kernel-checked in `BornJanus/TTKinetic.lean`.
- `REFUTED` — A derivative-free interaction/potential can remove the extra TT kinetic direction or cure its sign; it cannot alter the principal velocity Hessian.
- `PROVED_HERE` — A local one-graviton repair requires a degenerate rank-one TT kinetic matrix. The natural relative target `λ[[1,-1],[-1,1]]`, `λ>0`, has common kernel `(1,1)` and healthy relative eigenvector `(1,-1)`.
- `PROVED_HERE` — The source decomposition sends `T_+-T_-` to the relative mode and `T_++T_-` to the common mode.
- `REFUTED` — Simply deleting the common mode supports arbitrary independent matter; its stationarity instead imposes `T_++T_-=0` unless the common response is reconstructed/auxiliary/constraint-controlled.
- `PROVED_HERE` — At quadratic TT level any successful rank-one repair structurally converges to one physical gravitational pair, matching the one-parent architecture.
- `REFUTED` — The audited 2024 paper already contains an explicit rank-one/Dirac mechanism eliminating the second TT pair.

## F. Regular same-slice grading no-go

- `PROVED_HERE` — For one ADM pair, two regular finite-jet same-slice readouts with one diagonal Diff cannot be simultaneously gauge-even and exactly TT-odd around a flat time-symmetric background.
- `PROVED_HERE` — Momentum/extrinsic-curvature dependence does not evade the contradiction because both the gauge witness and the physical TT witness may be chosen with `p=0`.
- `PROVED_HERE` — The explicit diagonal witness core of this contradiction is Lean kernel-checked in `BornJanus/GaugeGradingWitness.lean`.
- `REFUTED` — A regular finite-jet same-slice realization of the preferred dressed-exponential readout with one ADM pair, exact one-Diff equivariance and the required TT-odd tangent.
- `PROVED_HERE` — The remaining one-state escapes require nonlocal/pseudodifferential dressing, history/boundary data, singular/nonanalytic conversion, or additional reference structure whose constraints and DOF must be counted.

## G. Formal-verification status

Pinned environment:

- Lean `v4.34.0-rc2`;
- Mathlib `810b3888d0aa94294b18587c453466bc86c1f0fc`;
- CI target `lake build BornJanus`.

Currently kernel-checked:

1. constrained graph variation and anti-diagonal projected variation;
2. abstract two-sign TT kinetic block;
3. rank-one relative target and source decomposition;
4. explicit regular gauge-even / TT-odd witness contradiction.

The flat Bianchi nonuniqueness witness is formalized in `BornJanus/FlatBianchiKernel.lean`; its dedicated CI must be green before attaching the phrase `Lean kernel-checked` to that subclaim.

Formal verification does **not** by itself prove that the published Janus model has a physical ghost, nor does it establish the full ADM/Dirac constraint algebra, Helmholtz theorem on the complete field space, or any QFT claim. Those remain source-audited conditional applications, human proofs, or open questions according to their statuses.

## H. Current frontier

The most economical surviving completion target remains:

`one gravitational phase space + two induced physical metrics + two independent own-sheet minimal matter sectors + one parent Diff/Lorentz`.

The decisive unresolved problem is the parent scalar/Hamiltonian constraint: construct and close one such constraint, or derive a no-go identifying the minimal assumption that must be relaxed.
