# `Delta_2` is a chart coefficient; the invariant target is the normal second fundamental form

**Date:** 2026-09-12

## Executive correction

The coefficient `Delta_2=s_2-n_2` is a useful homogeneous gauge-fixed diagnostic, but it is not by itself an invariant selector. A quadratic redefinition of the common/background coordinates shifts `s_2` and `n_2` without changing the physical sheet metrics. The invariant content is the class of the common second readout jet modulo tangential reparametrizations, equivalently its constraint-normal/second-fundamental-form projection already identified earlier in the project.

Write
\[
a_\pm=A\exp\left(\pm q+\frac12s_2q^2+O(q^3)\right).
\]
Redefine the common coordinate by
\[
\widetilde A=A\exp\left(\frac12\kappa q^2\right).
\]
Then the same physical `a_±` are represented with
\[
\boxed{\widetilde s_2=s_2-\kappa.}
\]

**Status:** `PROVED_HERE` by substitution.
Likewise, for
\[
N_\pm=N\exp\left(\text{odd part}+\frac12n_2q^2+O(q^3)\right),
\]
a quadratic redefinition `\widetilde N=N exp(ell q^2/2)` gives
\[
\boxed{\widetilde n_2=n_2-\ell.}
\]
Hence
\[
\widetilde\Delta_2=\Delta_2-(\kappa-\ell).
\]
Without a fixed common-scale/clock convention, a numerical inequality such as `Delta_2>1` is therefore not a coordinate-invariant physical statement.

**Status:** `PROVED_HERE` as a chart-dependence theorem.
The readout second derivative transforms schematically as
\[
D^2\mathcal E[v,v]\mapsto D^2\mathcal E[v,v]+D\mathcal E[\eta(v,v)]
\]
under a quadratic reparametrization of the source coordinates. The added term is tangent to the image of the first jet. Therefore the invariant object is
\[
\boxed{[D^2\mathcal E(v,v)]\ \mathrm{mod}\ \operatorname{Im}D\mathcal E,}
\]
or, after fixing the constraint/gauge geometry, its normal projection/second fundamental form.

**Status:** `KNOWN_THEOREM` / second fundamental form; application to this readout `PROVED_HERE`.

Consequently `Delta_2>1` should be retained only as a gauge-fixed **bare radiation benchmark**. OQ-052 must derive the invariant normal second jet and then compute the reduced Jacobi flow. A change of chart must not be allowed to create or remove the claimed primordial instability.
