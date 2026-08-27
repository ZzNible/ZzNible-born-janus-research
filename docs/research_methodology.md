# Research methodology — Born–Janus

## Purpose

This file defines the operating protocol for new derivations. It is stricter than a brainstorming log. The aim is to prevent a success in a reduced sector from being silently promoted into a statement about the full theory.

## Status discipline

Every important statement must have exactly one status:

- `PROVED_HERE`
- `KNOWN_THEOREM`
- `SOURCE_JANUS`
- `NUMERICAL_EVIDENCE`
- `CONJECTURE`
- `REFUTED`

Never infer a stronger status from a successful benchmark.

## Source hierarchy

1. Primary Janus / Petit / Souriau papers and equations.
2. Primary external mathematical/physics references.
3. Project derivations that have survived the ledgers.
4. Secondary reviews only as navigation aids.

Always distinguish:

- what is actually published Janus;
- what is derived in this repository;
- what is a candidate completion.

## Fixed falsification gates

A candidate construction is tested in this order.

### Gate 0 — Scope and conventions

State assumptions, signature, gauge, perturbative order, boundary conditions, matter model, and whether the object is fundamental, auxiliary, gauge, readout, or solution-level.

### Gate 1 — Kinematics

Check tensor type, invertibility, dimensions, Lorentz/Diff transformation law, deck action, and whether the construction is merely an identity. For canonical questions, specify the full Cauchy readout `(q,K)`, not only the metric on one slice.

### Gate 2 — Noether / Bianchi / HDA

Check one parent Diff/Lorentz only. Test scalar-scalar, scalar-vector, vector-vector, state-dependent descriptor reaction terms, and matter co-transport. A gauge-slice equality is insufficient: the normal/transverse jet must also be fixed.

### Gate 3 — Constraints / Cauchy data / DOF

Count first- and second-class constraints. Distinguish forced/composite TT from independent homogeneous TT data. A second readout may not introduce a second gravitational canonical pair.

### Gate 4 — Hamiltonian / symplectic structure / stability

If a physical readout depends on momentum or extrinsic curvature, include the induced Legendre/symplectic correction or equivalent Hamiltonian cross terms. Do not use a bare ADM bracket with a momentum-dependent physical readout unless proved consistent. Test energy orientation and classical stability.

### Gate 5 — Boundary / soft / global geometry

Treat kernels of elliptic operators separately. Match bulk constraints to ADM/Bondi charges, memory and JSG grading. Do not replace global questions by local Fourier arguments.

### Gate 6 — QFT

Only after Gates 1–5: vacuum, unitarity, representation theory, soft-graviton universality, oriented scattering. A classical FLRW/Schwarzschild/Kerr success never licenses skipping this gate.

## Mandatory adversarial checks

For every attractive result, attempt at least one of:

- a non-collinear Fourier counterexample;
- independent matter configurations, especially `T_+=T_-` and one-sector-only cases;
- a pure gauge variation;
- a zero/soft mode;
- a sign-convention rerun;
- a stationary and a genuinely dynamical benchmark;
- an off-gauge-slice / normal-jet extension test.

If the result depends on an inverse operator, test `[P,N]` against nonconstant lapse smearings before interpreting it as a fundamental readout.

## Reduced-model rule

Always label the level of the result:

1. kinematic identity;
2. reduced solution / gauge-slice relation;
3. reduced Hamiltonian realization;
4. first-class parent constraint;
5. full covariant classical theory;
6. quantum theory.

Never infer level `n+1` from level `n` without a new proof.

## Current constitutional hypotheses

Do not abandon these without a precise falsifier:

- one gravitational phase space / one kinetic Holst-GR sector;
- two physical Cauchy readouts `C_±[z]=(q_±[z],K_±[z])`;
- two independent matter sectors following their own readout geodesics;
- one parent Diff/Lorentz group;
- Janus linear sign from opposite physical readout Jacobians, not a negative second graviton kinetic term;
- nonlinear common pieces may be constrained/forced but carry no new homogeneous TT pair;
- deck handles global/base orientation; fiber/frame/readout structure handles the non-isometric local relation;
- no retarded single-history readout in an ordinary variational action unless the advanced-adjoint issue is explicitly addressed.

## Research cadence

Work locally through several derivation passes. Sync GitHub only when at least one of the following occurs:

- a claim status changes;
- a new no-go is established;
- the central architecture changes;
- a benchmark survives all relevant gates;
- the current priority changes materially.

At a grouped sync, update at minimum `STATUS.md`, `docs/claims_ledger.md`, `docs/no_go_ledger.md`, `docs/open_questions.md`, and `docs/derivation_log.md`; preserve dead branches in archive/no-go rather than deleting their history.

## Current methodological warning

The recurring failure mode of this project has been: a reduced success is correct, then is assigned a stronger interpretation than it proves. Typical examples include stationary-symmetry interpretations of a local canonical dressing, treating a gauge-slice metric relation as full HDA equivariance, or treating a nonzero TT force as a scalar-constraint anomaly.

The remedy is to ask after every calculation:

> What exactly has been proved, at what level, and what transverse/canonical/global information is still missing?
