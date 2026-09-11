# Exact generalized gauge has no autonomous internal freezeout threshold

**Date:** 2026-09-11

## Executive result

The source's variable-constants phase is presented as a generalized gauge process under which the equations of physics are invariant. Taken literally as an exact one-parameter gauge orbit, this immediately implies a strong selector theorem:

\[
\boxed{\text{every gauge-invariant dimensionless local observable is constant along that orbit}.}
\]

Therefore no algebraic zero-DOF switch constructed only from such invariants can cross a threshold while the exact generalized-gauge laws remain valid.

This is not merely abstract. The source scalings freeze the hadron/Compton ratio, the thermal-speed ratio, the mean-free-path ratio, and the collision-rate/characteristic-time ratio.

**Status:** theorem `KNOWN_THEOREM`; applications below `PROVED_HERE` from `SOURCE_JANUS` scaling laws.
## 1. Gauge-orbit selector theorem

Let `g_s` be the generalized-scale gauge action and let a background history be purely
\[
y(s)=g_s\,y_0.
\]
If `I[y]` is gauge invariant, `I[g_s y]=I[y]`, then
\[
\frac{d}{ds}I[y(s)]=0.
\]
For any algebraic auxiliary selector
\[
\chi=F(I_1,\ldots,I_n)
\]
with no independent momentum or evolution equation,
\[
\boxed{\frac{d\chi}{ds}=0.}
\]
Thus an exact gauge orbit cannot dynamically cross a local threshold `chi=chi_c` unless the orbit lies on that threshold already.

**Status:** `KNOWN_THEOREM` / immediate consequence of gauge invariance.## 2. Hadron spacing and Compton ratio

The 2021/2025 source laws give `n a^3=const` and `lambda_C proportional a`. Therefore
\[
d_h\sim n^{-1/3}\propto a,
\qquad
\zeta_h=d_h/\lambda_C=\mathrm{const}.
\]
If the matching surface is defined by `d_h=lambda_C`, then the exact generalized-gauge branch satisfies `zeta_h=1` everywhere along that connected orbit.

**Status:** `PROVED_HERE` from `SOURCE_JANUS` relations.

## 3. Thermal ratio

The source gives `v proportional c` and preserves the Lorentz ratio. Hence
\[
\zeta_v=v/c=\mathrm{const}.
\]
It cannot by itself evolve away from unity and trigger freezeout while the exact scaling laws remain valid.

**Status:** `PROVED_HERE` from `SOURCE_JANUS` relations.## 4. Mean free path and collisionality are frozen too

The coherent 2021 source scaling gives the electron collision cross section `Q proportional a^2`, while `n proportional a^-3`. Therefore
\[
\ell_{mfp}\sim (nQ)^{-1}\propto a.
\]
Since every characteristic microscopic length, including `lambda_C`, scales as `a`,
\[
\boxed{\ell_{mfp}/\lambda_C=\mathrm{const}.}
\]
Moreover `v proportional c proportional a^{-1/2}`, so
\[
tau_{coll}\sim \ell_{mfp}/v\propto a^{3/2}.
\]
The coherent source clock also has `t_* proportional a^{3/2}`. Hence
\[
\boxed{\tau_{coll}/t_*=\mathrm{const}.}
\]
Thus even a Knudsen/collisionality criterion built from the published scaling laws cannot provide an autonomous threshold inside the exact gauge branch.

**Status:** `PROVED_HERE` from the 2021 source scalings.