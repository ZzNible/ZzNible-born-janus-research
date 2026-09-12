# Homogeneous constraint-representative equivalence and three-layer Born--Janus factorization

**Date:** 2026-09-12

## Executive result

The exact finite-amplitude FLRW pass exposes a useful structural theorem. In a regular one-scalar minisuperspace, the physical relational dynamics is determined by the constraint hypersurface and anchored readouts, not by one particular scalar representative. If two smooth scalar constraints define the same regular zero set, they differ locally by a nowhere-vanishing factor and generate the same unparametrized gauge orbits.

This explains why the Born--Janus completion should separate:

- **Layer B:** the base one-parent constraint surface and endpoint readouts;
- **Layer T:** a canonical projective transvection choosing the Janus source/normal representative;
- **Layer D:** the on-shell reciprocal cross-phase/deck map between the two physical metric histories.

Layer T and Layer D solve different problems and should not be forced to be the same map.
## 1. Regular scalar representative theorem

Let `C_1` and `C_2` be smooth scalar constraints on a finite-dimensional regular minisuperspace patch and assume

\[
\Sigma=\{C_1=0\}=\{C_2=0\},\qquad dC_1\neq0,\quad dC_2\neq0
\]

on `Sigma`.

By the local division/Hadamard lemma there exists a smooth nowhere-vanishing function `u` such that

\[
\boxed{C_2=u C_1}
\]

near the regular sheet.

Status: `KNOWN_THEOREM` / local regular-hypersurface division theorem.

Their Hamiltonian vector fields satisfy

\[
X_{C_2}=uX_{C_1}+C_1X_u,
\]

so on the constraint surface

\[
\boxed{X_{C_2}|_\Sigma=uX_{C_1}|_\Sigma.}
\]

Status: `PROVED_HERE`.Therefore `C_1` and `C_2` generate the same gauge-orbit foliation, differing only by lapse/parameter normalization. If the same physical clock and the same endpoint readouts are used, their relational trajectories are identical.

Status: `PROVED_HERE` in the one-scalar regular minisuperspace class.

This does not extend automatically to a local 3+1 HDA under arbitrary phase-space-dependent rescalings of each pointwise scalar constraint; there the complete descriptor/structure-function transformation must be included.

Status: scope restriction.

## 2. Consequence for the Janus factor

A displayed source coefficient such as `V=b/a` inside one homogeneous scalar representative is not by itself a relational observable. What is physical is the anchored constraint surface plus the two metric readouts and matter observables.

The projective transvection is useful because it realizes the desired Janus source representative while remaining a canonical automorphism of the complete tested constraint set. Its physical nontriviality must still be judged by the endpoint/readout observables.

Status: `PROVED_HERE` as a consequence of the representative theorem plus the previous canonical-transvection theorem.

The exact finite-amplitude dust/radiation deck supplies precisely that independent endpoint test.
## 3. Three-layer factorization

### Layer B — base physical constraint surface

One parent gravitational phase space plus the two independent matter sectors determine a regular scalar constraint surface. The physical endpoint metrics `g_+[z]` and `g_-[z]` are anchored on that surface. No independent second gravitational pair is allowed.

### Layer T — source-normal representative

The projective normal interpolation and generator

\[
G=\int T h_v
\]

choose an off-surface normal extension for which the original gravitational momentum sees `h-h_v`. This reproduces dust `V=1` and radiation `V=b/a` and is HDA-covariant when the complete base constraint set is transformed.

### Layer D — on-shell sheet deck

After solving the physical dynamics, the cross-phase/Moller relation maps the plus and minus endpoint histories. For the charge-independent symmetric selector this is `Theta_-=Theta_+`, with the exact radiation map `b^2=a^2-2D` and the exact implicit dust map.

Status of this factorization: `PROVED_HERE` as a logically consistent decomposition of already proved local/homogeneous results; existence of the exact full 3+1 Layer B remains `OPEN`.