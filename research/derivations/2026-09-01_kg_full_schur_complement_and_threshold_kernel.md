# Full KG Schur complement and corrected threshold graviton kernel

**Date:** 2026-09-01

**Correction audit.** The first version of this note quoted the standard massive-scalar/two-graviton tree amplitude with prefactor `kappa^2/4`. Direct verification against the primary formula, Eq. (2.27) of Bjerrum-Bohr et al., *Light-like scattering in quantum gravity*, JHEP 11 (2016) 117, arXiv:1609.07477, shows the correct prefactor is

\[
\boxed{\kappa^2/16}.
\]

The structural Schur-complement doubling theorem is unchanged. All absolute hard-kernel coefficients below are corrected by a factor `1/4` relative to the first commit of this file. The helicity ratios, Gaussian spectral convolution, peak location and fixed-total-energy conclusion are unchanged.

**Status of the old `kappa^2/4` normalization:** `REFUTED`.

---

## 1. Neutral KG background and quadratic block structure

Consider

\[
S_{BJ}[g,\phi_+,\phi_-]
=S_G[g]+S_m[g,\phi_+]+S_m[J[g],\phi_-]
\]

on the hard perturbative Moller patch, with

\[
J[0]=0,\qquad DJ|_0=-I
\]

on the physical hard metric block.

Take identical flat-KG histories

\[
\boxed{\bar\phi_+=\bar\phi_-=\bar\phi}.
\]

Then

\[
\boxed{j_+[\bar\phi]-j_-[\bar\phi]=0.}
\]

**Status:** `PROVED_HERE` on the neutral benchmark.

For one ordinary GR+KG sector write the quadratic action

\[
\boxed{
S_1^{(2)}
=\frac12\langle h,(D+K)h\rangle
+\frac12\langle\xi,L\xi\rangle
+\langle h,V\xi\rangle.
}
\]

Here `D` is the vacuum hard GR Jacobi operator, `L` the KG Jacobi operator, `V` the mixed metric-KG Hessian and `K` the pure metric background correction.

**Status:** `PROVED_HERE` as a Hessian block decomposition.

For the neutral pair,

\[
\boxed{
\begin{aligned}
S_N^{(2)}={}&\frac12\langle h,(D+2K)h\rangle
+\frac12\langle\xi_+,L\xi_+\rangle
+\frac12\langle\xi_-,L\xi_-\rangle\\
&+\langle h,V\xi_+\rangle-\langle h,V\xi_-\rangle.
\end{aligned}
}
\]

**Status:** `PROVED_HERE`.

Define

\[
\xi_s=\frac{\xi_++\xi_-}{\sqrt2},\qquad
\xi_a=\frac{\xi_+-\xi_-}{\sqrt2}.
\]

Then

\[
\boxed{
S_N^{(2)}
=\frac12\langle h,(D+2K)h\rangle
+\frac12\langle\xi_s,L\xi_s\rangle
+\frac12\langle\xi_a,L\xi_a\rangle
+\sqrt2\langle h,V\xi_a\rangle.
}
\]

Thus the symmetric scalar fluctuation decouples from the hard graviton at quadratic order, while the antisymmetric scalar fluctuation couples with strength `sqrt(2)` times the one-sector value.

**Status:** `PROVED_HERE`.

---

## 2. Full KG Schur-complement doubling

Using the same chosen KG Green/boundary prescription `L^{-1}` in the comparison, one sector gives

\[
\boxed{
P_{1,eff}=D+K-VL^{-1}V^\dagger.
}
\]

The neutral pair gives

\[
\boxed{
P_{N,eff}=D+2K-2VL^{-1}V^\dagger.
}
\]

Therefore

\[
\boxed{
P_{N,eff}-D
=2\big(P_{1,eff}-D\big).
}
\]

**Status:** `PROVED_HERE` for identical neutral KG backgrounds under the same hard KG boundary prescription.

This includes the direct metric seagull, the gravitational-background Jacobi correction and the scalar-exchange response. The factor two is not an artifact of freezing the KG field.

**Status:** `PROVED_HERE`.

Consequently, at first nontrivial source order, the on-shell hard classical/tree kernel obeys

\[
\boxed{
\mathcal M_N(\phi\phi\to hh)
=2\mathcal M_{GR}(\phi\phi\to hh)
}
\]

for identical **per-sector** scalar backgrounds and the same external normalization.

**Status:** `PROVED_HERE` under the quadratic Moller assumptions.

This is not a loop-QFT or vacuum-unitarity statement.

---

## 3. Verified primary tree amplitude

The primary formula used is Eq. (2.27) of N. E. J. Bjerrum-Bohr, J. F. Donoghue, B. R. Holstein, L. Plante and P. Vanhove, *Light-like scattering in quantum gravity*, JHEP 11 (2016) 117, arXiv:1609.07477.

With `kappa^2=32 pi G`, in the all-incoming convention,

\[
\boxed{
 i\mathcal M_{GR}^{++}
 =\frac{\kappa^2}{16}
 \frac{m^4[k_1k_2]^4}
 {(k_1\!\cdot\! k_2)(k_1\!\cdot\! p_1)(k_1\!\cdot\! p_2)}
}
\]

and

\[
\boxed{
 i\mathcal M_{GR}^{-+}
 =\frac{\kappa^2}{16}
 \frac{\langle k_1|p_1|k_2]^2
       \langle k_1|p_2|k_2]^2}
 {(k_1\!\cdot\! k_2)(k_1\!\cdot\! p_1)(k_1\!\cdot\! p_2)}.
}
\]

**Status:** `KNOWN_THEOREM` / verified primary-source formula.

Crossing gives the scalar-pair annihilation channel used below.

**Status:** `KNOWN_THEOREM`.

---

## 4. Corrected center-of-mass helicity magnitudes

Take physical incoming scalars

\[
P_1=(E,\mathbf p),\qquad P_2=(E,-\mathbf p),\qquad E=\sqrt{m^2+p^2},
\]

and outgoing gravitons

\[
K_1=(E,E\mathbf n),\qquad K_2=(E,-E\mathbf n),
\]

with

\[
c=\cos\theta=\hat{\mathbf p}\cdot\mathbf n.
\]

Using

\[
K_1\cdot K_2=2E^2,
\]

\[
|k_1\cdot P_1|=E(E-pc),\qquad
|k_1\cdot P_2|=E(E+pc),
\]

and

\[
|[k_1k_2]|^2=4E^2,
\]

the verified primary normalization gives

\[
\boxed{
|\mathcal M_{GR}^{++}|
=\frac{\kappa^2m^4}
{2(E^2-p^2c^2)}.
}
\]

**Status:** `PROVED_HERE` from the primary amplitude.

The standard spinor-trace identity gives

\[
|\langle k_1|P_{1,2}|k_2]|^2
=4E^2p^2(1-c^2),
\]

and hence

\[
\boxed{
|\mathcal M_{GR}^{-+}|
=\frac{\kappa^2p^4(1-c^2)^2}
{2(E^2-p^2c^2)}.
}
\]

**Status:** `PROVED_HERE`.

The neutral Moller kernel is twice this:

\[
\boxed{
|\mathcal M_N^{++}|
=\frac{\kappa^2m^4}
{E^2-p^2c^2},
}
\]

\[
\boxed{
|\mathcal M_N^{-+}|
=\frac{\kappa^2p^4(1-c^2)^2}
{E^2-p^2c^2}.
}
\]

**Status:** `PROVED_HERE` under the neutral quadratic Moller assumptions.

The ratio is unchanged by the normalization correction:

\[
\boxed{
\frac{|\mathcal M_N^{-+}|}{|\mathcal M_N^{++}|}
=\left(\frac{p}{m}\right)^4\sin^4\theta.
}
\]

**Status:** `PROVED_HERE`.

---

## 5. Corrected threshold coefficient

At `p=0`, `E=m`, so

\[
\boxed{
|\mathcal M_{GR}^{++}|_{thr}=\frac{\kappa^2m^2}{2},
\qquad
|\mathcal M_{GR}^{-+}|_{thr}=0.
}
\]

**Status:** `PROVED_HERE`.

For the identical neutral pair,

\[
\boxed{
|\mathcal M_N^{++}|_{thr}=\kappa^2m^2,
\qquad
|\mathcal M_N^{-+}|_{thr}=0.
}
\]

**Status:** `PROVED_HERE`.

With

\[
\kappa^2=32\pi G,
\]

\[
\boxed{
|\mathcal M_N^{++}|_{thr}=32\pi Gm^2.
}
\]

**Status:** `PROVED_HERE` in units `c=hbar=1` and the standard external-state normalization of the cited tree amplitude.

The earlier value `128 pi G m^2` is `REFUTED` as a normalization error.

---

## 6. Fixed per-sector energy versus fixed total energy

At first source order the matter-induced hard graviton kernel scales quadratically with the scalar background amplitude `A`:

\[
K_{eff}\propto A^2.
\]

**Status:** `PROVED_HERE`.

At fixed per-sector background, the neutral pair has

\[
K_N=2K_1
\]

and twice the total matter energy of the one-sector reference.

**Status:** `PROVED_HERE`.

At fixed **total** pump energy, each identical neutral sector has amplitude `A/sqrt(2)` relative to the one-sector reference, so

\[
\boxed{K_N=K_1.}
\]

**Status:** `PROVED_HERE`.

Thus there is no factor-two enhancement per unit total pump energy. The distinctive candidate property is instead

\[
\boxed{
\text{linear parent background}\propto j_+-j_-=0,
\qquad
\text{hard fluctuation kernel}\propto j_++j_-\neq0.
}
\]

**Status:** `PROVED_HERE` on the identical neutral perturbative branch.

---

## 7. Gaussian scalar-pair spectral convolution

Choose an exact positive-frequency KG packet

\[
a_\sigma(\mathbf p)
=\mathcal N\exp\!\left(-\frac{p^2}{4\sigma^2}\right)
\]

and add its complex conjugate for a real field. With

\[
d\Pi_p=\frac{d^3p}{(2\pi)^3 2\omega_p},
\]

define for a back-to-back graviton pair `Q=(2k,0)`

\[
\mathcal I_\sigma(k)
=\int d\Pi_p d\Pi_q\,
 a_\sigma(\mathbf p)a_\sigma(\mathbf q)
 (2\pi)^4\delta^{(4)}(p+q-Q).
\]

Direct integration gives

\[
\boxed{
\mathcal I_\sigma(k)
=\frac{\mathcal N^2}{8\pi}
\frac{\sqrt{k^2-m^2}}{k}
\exp\!\left[-\frac{k^2-m^2}{2\sigma^2}\right]
\Theta(k-m).
}
\]

**Status:** `PROVED_HERE`.

This is an invariant pair-source spectral density, not yet a dimensionless normalized Bogoliubov coefficient.

**Status:** `PROVED_HERE`.

---

## 8. Peak and helicity hierarchy

Writing `p_*^2=k_*^2-m^2`, maximizing the spectral factor gives

\[
\boxed{
p_*^2
=\frac{m^2}{2}
\left(\sqrt{1+\frac{4\sigma^2}{m^2}}-1\right).
}
\]

**Status:** `PROVED_HERE`.

For `sigma << m`,

\[
\boxed{
p_*\simeq\sigma,
\qquad
k_*\simeq m+\frac{\sigma^2}{2m},
\qquad
\Delta k\sim\frac{\sigma^2}{m}.
}
\]

**Status:** `PROVED_HERE` parametrically.

The opposite-helicity amplitude is suppressed by

\[
\boxed{
\frac{|\mathcal M_N^{-+}|}{|\mathcal M_N^{++}|}
=O((\sigma/m)^4)
}
\]

and the corresponding squared-amplitude ratio by `O((sigma/m)^8)` for generic angles.

**Status:** `PROVED_HERE`.

---

## 9. What is established and what remains open

Established:

- full KG Schur-complement doubling: `PROVED_HERE`;
- verified primary prefactor `kappa^2/16`: `KNOWN_THEOREM`;
- old `kappa^2/4` quote: `REFUTED`;
- corrected neutral threshold `|M_N^{++}|=32 pi G m^2`: `PROVED_HERE`;
- exact helicity ratio and narrow-packet hierarchy: `PROVED_HERE`;
- no factor-two enhancement at fixed total pump energy: `PROVED_HERE`.

Still open:

- a dimensionless Bogoliubov coefficient between normalized hard graviton in/out packets;
- the exact classical symplectic normalization relating the quartic hard kernel to the Moller Bogoliubov map;
- soft/Coulomb/BMS completion.

**Status:** `CONJECTURE / OPEN` for these remaining items.

The next pass must derive the Bogoliubov coefficient from the **classical symplectic form first**, then compare it to the corrected tree kernel. No S-matrix normalization should be imported silently.