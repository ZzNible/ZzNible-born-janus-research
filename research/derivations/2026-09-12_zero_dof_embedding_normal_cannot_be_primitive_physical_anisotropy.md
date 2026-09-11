# Zero-DOF embedding normal cannot be a primitive physical anisotropy

**Date:** 2026-09-12

## Executive result

The zero-DOF embedding/Stueckelberg sector can supply a normal for gauge fixing and local elliptic reconstruction, but its normal cannot be inserted by itself as a new physical tensor `Delta_2 u_mu u_nu` in the readout. If the embedding pair is truly pure gauge, physical readouts must be invariant under its first-class generators. A bare normal built from the embedding changes under refoliation and therefore fails this test unless it is completed by compensating FP/constraint terms.

Let the enlarged parent carry embedding variables `(X^mu,P_mu)` with first-class constraints
\[
J_\mu=P_\mu-K_\mu[X,z]\approx0,
\]
as already constructed. A physical readout functional `\mathcal E[X,z]` must satisfy, on the reduced patch,
\[
\boxed{\{\mathcal E,J_\mu[\xi^\mu]\}\approx0}
\]
(up to the corresponding target Diff action for an equivariant tensor).

**Status:** `KNOWN_THEOREM` / definition of a gauge-invariant or equivariant observable.
For the unit normal `u_mu[X]` to the embedding foliation, a generic local refoliation changes the normal by a spatial component,
\[
\delta_\xi u_\mu\neq0.
\]
Consequently
\[
\delta_\xi(u_\mu u_\nu)=2u_{(\mu}\delta_\xi u_{\nu)}\neq0
\]
for generic tilted embedding variations. Therefore a primitive common jet
\[
B^{prim}_{2\mu\nu}=\Delta_2 q^2 u_\mu u_\nu
\]
with `q` embedding-invariant is not an observable of the zero-DOF embedding quotient when `Delta_2!=0`.

**Status:** `PROVED_HERE` under the pure-Stueckelberg embedding hypothesis.
The surviving possibility is narrower. A gauge-fixed representative of the **full equivariant FP/reference-leaf second jet** may contain a term proportional to `u_mu u_nu`, provided the embedding variation of that term is cancelled by the simultaneous variation of the reconstructed horizontal/constraint pieces. In that case `Delta_2` is not a primitive preferred-frame coupling; it is one component of an embedding-gauge-invariant operator-valued second jet.

This is exactly consistent with the earlier `O_2` observer audit, where raw tilt-dependent terms were nonzero but the differentiated full-FP identity cancelled the horizontal observer variation.

**Status:** previous/current `PROVED_HERE` as a structural restriction; existence of a full primordial `Delta_2` completion is `OPEN`.

Therefore OQ-052 must compute `Delta_2` only after the complete FP/constraint reconstruction. Simply inserting the zero-DOF normal into the physical readout would silently turn gauge scaffolding into preferred-frame physics.
