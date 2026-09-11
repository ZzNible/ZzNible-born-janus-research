# Exact metric variation of the half-density interaction

**Date:** 2026-09-11

## Scope

Test the new interaction at the source-variation level before treating it as a viable completion term. Let
\[
S_h=-\frac\kappa2\int\bigl(\sqrt{\nu_+}-\sqrt{\nu_-}\bigr)^2,
\qquad \nu_\sigma:=\sqrt{|g_\sigma|}>0,
\]
where `sqrt(nu_sigma)` is a positive half-density. This normalization leaves `kappa` arbitrary.

The term contains no matter fields and no derivatives of either readout metric.

**Status:** definition of the candidate family.
Using
\[
\delta \nu_\sigma=\frac12\nu_\sigma g_\sigma^{\mu\nu}\delta g_{\sigma\mu\nu},
\qquad
\delta\sqrt{\nu_\sigma}=\frac14\sqrt{\nu_\sigma}g_\sigma^{\mu\nu}\delta g_{\sigma\mu\nu},
\]
one obtains
\[
\delta_{g_+}S_h=-\frac\kappa4\int\left(\nu_+-\sqrt{\nu_+\nu_-}\right)g_+^{\mu\nu}\delta g_{+\mu\nu},
\]
\[
\delta_{g_-}S_h=+\frac\kappa4\int\left(\sqrt{\nu_+\nu_-}-\nu_-\right)g_-^{\mu\nu}\delta g_{-\mu\nu}.
\]
**Status:** `PROVED_HERE` by direct variation.
Define interaction source tensors by
\[
\delta S_h=\frac12\sum_\sigma\int \nu_\sigma\,\Theta_\sigma^{\mu\nu}\delta g_{\sigma\mu\nu}.
\]
Then
\[
\boxed{\Theta_+^{\mu\nu}=-\frac\kappa2\left(1-e^{-\sigma/2}\right)g_+^{\mu\nu}},
\]
\[
\boxed{\Theta_-^{\mu\nu}=+\frac\kappa2\left(e^{\sigma/2}-1\right)g_-^{\mu\nu}},
\qquad \sigma=\log(\nu_+/\nu_-).
\]
The source is exactly pure trace on each readout and vanishes on the symmetric locus `sigma=0`.

**Status:** `PROVED_HERE`.
Linearizing at symmetry gives
\[
\Theta_+^{\mu\nu}=-\frac\kappa4\sigma\,g_0^{\mu\nu}+O(\sigma^2),\qquad
\Theta_-^{\mu\nu}=+\frac\kappa4\sigma\,g_0^{\mu\nu}+O(\sigma^2).
\]
Thus the primitive interaction force is odd between sheets and acts only in the trace/volume channel at first order. It creates no primitive TT source.

For nonconstant `sigma`, the two interaction tensors are not separately covariantly conserved:
\[
\nabla^{(+)}_\mu\Theta_+^{\mu\nu}=-\frac\kappa4e^{-\sigma/2}\nabla_+^\nu\sigma,
\qquad
\nabla^{(-)}_\mu\Theta_-^{\mu\nu}=+\frac\kappa4e^{\sigma/2}\nabla_-^\nu\sigma.
\]
This is not a Bianchi failure: only the common parent Diff is a gauge symmetry of the coupled graph master, and its diagonal Noether identity relates both readout variations plus the graph equations. Own-sheet matter conservation remains unchanged because `S_h` contains no matter field.

**Status:** `PROVED_HERE` for the divergences; diagonal Noether statement `KNOWN_THEOREM` under graph equivariance.