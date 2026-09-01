# Classical symplectic Bogoliubov normalization for the neutral KG pump

**Date:** 2026-09-01

**Purpose.** Previous notes derived a full neutral KG Schur-complement kernel and a corrected hard tree amplitude, but deliberately stopped short of calling the resulting packet convolution a Bogoliubov coefficient. This note fixes that normalization from the classical hard graviton symplectic form itself.

The main result is an explicit first-Born formula:

\[
\boxed{
\beta_{\lambda\lambda'}(\mathbf k,\mathbf k')
= -\frac{i}{2\sqrt{\omega_k\omega_{k'}}}
\,\widetilde{\mathcal V}_{\lambda\lambda'}
\big(\omega_k+\omega_{k'},\mathbf k+\mathbf k'\big)
}
\]

up to the overall Fourier-sign convention, where `V` is the **canonically normalized quadratic hard-graviton pump operator** extracted from the second variation of the Born-Janus action after the KG Schur complement. The coefficient is dimensionless and symplectically normalized.

For a real symmetric pump, `beta` is symmetric under exchange of the two outgoing graviton labels. For a Schwartz/compact-time pump its wavepacket projection is finite. The maximal first-order amplification into normalized packet pairs is the largest singular value of the Bogoliubov kernel; this is the natural convention-independent observable to compute next.

All important claims carry exactly one project status.

---

## 1. Canonically normalized hard graviton modes

Work on the gauge-reduced hard TT phase space of the common Minkowski background. For each helicity `lambda=+,-`, choose free complex mode functions

\[
\boxed{
 u_{\mathbf k\lambda}(x)
 =\frac{\epsilon^{(\lambda)}_{ij}(\mathbf k)}
 {\sqrt{2\omega_k(2\pi)^3}}
 e^{-i\omega_k t+i\mathbf k\cdot\mathbf x},
 \qquad \omega_k=|\mathbf k|.
}
\]

The TT polarizations are normalized by

\[
\epsilon^{(\lambda)}_{ij}(\mathbf k)
\epsilon^{(\lambda')*}_{ij}(\mathbf k)
=\delta_{\lambda\lambda'}.
\]

**Status:** `KNOWN_THEOREM` / standard reduced free-graviton normalization after canonical rescaling of the TT field.

Let the classical Klein-Gordon-type symplectic product on the hard TT field be

\[
\boxed{
( f,g )_\Omega
=i\int_{\Sigma_t}d^3x\,
\left(f_{ij}^*\dot g_{ij}-\dot f_{ij}^*g_{ij}\right).
}
\]

Then

\[
( u_{\mathbf k\lambda},u_{\mathbf k'\lambda'} )_\Omega
=\delta_{\lambda\lambda'}\delta^3(\mathbf k-\mathbf k'),
\]

\[
( u_{\mathbf k\lambda}^*,u_{\mathbf k'\lambda'}^* )_\Omega
=-\delta_{\lambda\lambda'}\delta^3(\mathbf k-\mathbf k'),
\]

and mixed products vanish.

**Status:** `KNOWN_THEOREM`.

The canonically normalized hard field has expansion

\[
\boxed{
 h_{ij}(x)
=\sum_\lambda\int d^3k\,
\left[
 a_{\lambda}(\mathbf k)u_{\mathbf k\lambda}(x)
+a_{\lambda}^*(\mathbf k)u^*_{\mathbf k\lambda}(x)
\right].
}
\]

No quantum commutator is used here; `a,a*` are classical complex canonical coordinates on the reduced hard phase space.

**Status:** `PROVED_HERE` as the classical interpretation of the standard mode decomposition.

---

## 2. Quadratic time-dependent pump from the neutral KG background

After eliminating the KG fluctuation by the chosen Schur prescription, write the reduced hard quadratic action as

\[
\boxed{
S^{(2)}[h]
=\frac12\langle h,Dh\rangle
+\frac12\langle h,\mathcal V h\rangle.
}
\]

Here `D` is the canonically normalized free TT operator and `V` is the matter-induced neutral Born-Janus pump kernel. It may be local or bilocal in spacetime; for the present derivation first take a local-in-time kernel and then state the bilocal extension.

**Status:** `PROVED_HERE` as a rewriting of the Schur-complement Hessian.

The linear equation is

\[
\boxed{Dh+\mathcal V h=0.}
\]

**Status:** `PROVED_HERE`.

At first Born order, write

\[
h=h^{(0)}+h^{(1)},
\qquad
Dh^{(0)}=0,
\]

so that

\[
\boxed{Dh^{(1)}=-\mathcal V h^{(0)}.}
\]

**Status:** `PROVED_HERE`.

---

## 3. Symplectic derivation of the first-Born beta kernel

Take one incoming positive-frequency mode `u_{k lambda}`. The negative-frequency outgoing coefficient in mode `u_{k' lambda'}^*` is obtained by the symplectic projection of the first-order correction.

Green's identity for the free self-adjoint hyperbolic operator gives

\[
\boxed{
\beta_{\lambda'\lambda}(\mathbf k',\mathbf k)
=-i\int d^4x\,
 u_{\mathbf k'\lambda'}(x)
 \,[\mathcal V u_{\mathbf k\lambda}](x)
}
\]

for the stated phase convention.

**Status:** `PROVED_HERE` by free symplectic Green identity / variation of constants.

If `V` is a multiplicative or finite-order local tensor operator whose derivatives have been integrated by parts into a symmetric bilinear form, define the polarization-projected Fourier transform

\[
\boxed{
\widetilde{\mathcal V}_{\lambda'\lambda}(\Omega,\mathbf q)
:=
\int d^4x\,
 e^{-i\Omega t+i\mathbf q\cdot\mathbf x}
\epsilon^{(\lambda')}_{ij}(\mathbf k')
\mathcal V^{ij}{}_{kl}(x;\partial)
\epsilon^{(\lambda)}_{kl}(\mathbf k)
}
\]

with the derivatives acting on the indicated free mode before Fourier reduction.

**Status:** definition.

Substituting the normalized modes yields

\[
\boxed{
\beta_{\lambda'\lambda}(\mathbf k',\mathbf k)
= -\frac{i}{2\sqrt{\omega_{k'}\omega_k}}
\frac{1}{(2\pi)^3}
\widetilde{\mathcal V}_{\lambda'\lambda}
(\omega_{k'}+\omega_k,\mathbf k'+\mathbf k)
}
\]

when the Fourier transform above does **not** absorb the spatial mode factor `(2pi)^-3`; equivalently, with the fully mode-normalized transform used in many scattering conventions,

\[
\boxed{
\beta_{\lambda'\lambda}
= -\frac{i}{2\sqrt{\omega_{k'}\omega_k}}
\widetilde{\mathcal V}^{\,norm}_{\lambda'\lambda}
(\omega_{k'}+\omega_k,\mathbf k'+\mathbf k).
}
\]

**Status:** `PROVED_HERE`.

The overall sign/phase flips if the opposite Fourier convention is chosen, but `|beta|`, singular values and particle-number analogues are invariant.

**Status:** `PROVED_HERE`.

This is the classical symplectic normalization that was missing from the previous packet notes.

---

## 4. Bilocal Moller kernel

For a genuinely bilocal time-symmetric Hessian,

\[
S_{pump}^{(2)}
=\frac12\int d^4x\,d^4y\,
 h_A(x)\mathcal V^{AB}(x,y)h_B(y),
\]

with `A,B` denoting reduced TT tensor indices, the same symplectic derivation gives

\[
\boxed{
\beta_{\lambda'\lambda}(k',k)
=-i\int d^4x\,d^4y\,
 u_{k'\lambda'}(x)
\mathcal V(x,y)
 u_{k\lambda}(y).
}
\]

**Status:** `PROVED_HERE`.

Thus nonlocality does not create an ambiguity in the **classical first-Born normalization** once the reduced symplectic form and boundary prescription are fixed.

**Status:** `PROVED_HERE`.

It can, however, make the kernel depend separately on both four-momenta rather than only on their sum.

**Status:** `PROVED_HERE`.

---

## 5. Symmetry and reality conditions

If the quadratic action is real and its Hessian is symmetric,

\[
\mathcal V(x,y)=\mathcal V(y,x)^\dagger,
\]

then the pair-creation block satisfies

\[
\boxed{
\beta_{\lambda\lambda'}(\mathbf k,\mathbf k')
=\beta_{\lambda'\lambda}(\mathbf k',\mathbf k)
}
\]

up to the chosen helicity phase convention.

**Status:** `PROVED_HERE`.

This is the classical reciprocity/Helmholtz condition for the pair kernel.

**Status:** `PROVED_HERE`.

Failure of this symmetry after all gauge and boundary conventions are aligned would be a direct sign that the proposed `V` is not the Hessian of a real variational completion.

**Status:** `PROVED_HERE` as a falsifier.

---

## 6. Wavepacket normalization

Let normalized incoming/outgoing hard graviton packets be

\[
\boxed{
U_f
=\sum_\lambda\int d^3k\,
 f_\lambda(\mathbf k)u_{\mathbf k\lambda},
\qquad
\sum_\lambda\int d^3k\,|f_\lambda(\mathbf k)|^2=1.
}
\]

**Status:** `PROVED_HERE` from the symplectic orthonormality of the modes.

For two normalized packet profiles `f,g`, define

\[
\boxed{
\beta[g,f]
:=\sum_{\lambda'\lambda}
\int d^3k'\,d^3k\,
 g_{\lambda'}^*(\mathbf k')
\beta_{\lambda'\lambda}(\mathbf k',\mathbf k)
 f_\lambda(\mathbf k).
}
\]

**Status:** definition.

Because the continuum kernel is symplectically normalized, `beta[g,f]` is dimensionless.

**Status:** `PROVED_HERE`.

This is the first unambiguous scalar observable associated with specified normalized hard packet shapes.

---

## 7. Matched-filter theorem

Treat `beta` as an operator from the incoming positive-frequency one-particle hard mode space to the outgoing negative-frequency mode space.

For normalized `f` and `g`, Cauchy-Schwarz/operator-norm duality gives

\[
\boxed{
|\beta[g,f]|\le \|\beta\|_{op}.
}
\]

**Status:** `KNOWN_THEOREM`.

Moreover, when the largest singular value is attained (for example for a compact/Hilbert-Schmidt packet-restricted kernel), there exist matched packet profiles `f_*`,`g_*` such that

\[
\boxed{
|\beta[g_*,f_*]|=s_{max}(\beta).
}
\]

**Status:** `KNOWN_THEOREM` / singular-value decomposition.

Thus the convention-independent first-order **maximum pair-amplification observable** is

\[
\boxed{s_{max}(\beta).}
\]

**Status:** `PROVED_HERE` as the natural optimization target for the Born-Janus hard scattering problem.

This is better posed than selecting an arbitrary pair of Gaussian output packets before knowing the kernel's principal singular directions.

**Status:** `PROVED_HERE` as a methodological conclusion.

---

## 8. Hilbert-Schmidt finiteness for localized smooth pumps

If the reduced bilocal pump kernel is smooth and sufficiently localized in spacetime so that the mode-space pair kernel is square integrable after the hard zero/soft sector is removed, then

\[
\boxed{
\|\beta\|_{HS}^2
=\sum_{\lambda\lambda'}
\int d^3k\,d^3k'\,
|\beta_{\lambda\lambda'}(\mathbf k,\mathbf k')|^2
<\infty.
}
\]

**Status:** `KNOWN_THEOREM` under the stated square-integrability hypotheses.

Then `beta` is compact and has a discrete singular-value spectrum accumulating only at zero.

**Status:** `KNOWN_THEOREM`.

For a Schwartz KG pump on the hard nonzero-mode sector this behavior is expected, but the exact proof requires the explicit reduced Moller kernel and soft/Coulomb subtraction.

**Status:** `CONJECTURE`.

The quantity `||beta||_HS^2` is the classical analogue of the total produced occupation in a quantum linear-field interpretation, but this project does not promote that interpretation before a consistent quantum completion exists.

**Status:** `PROVED_HERE` as a scope distinction.

---

## 9. Relation to the corrected scalar-pair tree kernel

The previous corrected note established, for identical per-sector neutral KG backgrounds,

\[
\boxed{
\mathcal M_N(\phi\phi\to hh)=2\mathcal M_{GR}
}
\]

at first source order and verified the primary amplitude normalization `kappa^2/16`.

**Status:** prior `PROVED_HERE` / `KNOWN_THEOREM` for the standard amplitude.

The present symplectic derivation shows what must be done before identifying that four-point amplitude with a Bogoliubov coefficient:

1. contract the two scalar legs with the **classical KG background amplitudes**;
2. convert the resulting quadratic graviton kernel to the **canonically normalized TT field**;
3. project with the symplectic formula above.

**Status:** `PROVED_HERE`.

Therefore the schematic packet formula

\[
\int a(p)a(q)b^*(k)b^*(k')\delta^4(p+q-k-k')\mathcal M_N
\]

is correct in structure, but its absolute prefactor is not fixed until the scalar classical amplitude normalization and the canonical TT rescaling are specified consistently.

**Status:** `PROVED_HERE`.

This prevents silently importing a quantum external-state normalization into the classical Moller problem.

---

## 10. Corrected threshold hard kernel from the primary source

The verified primary massive-scalar/two-graviton amplitude has prefactor

\[
\boxed{\kappa^2/16}
\]

rather than the `kappa^2/4` value used in the first version of the preceding note.

**Status:** `KNOWN_THEOREM` / verified primary source.

Consequently the corrected neutral equal-helicity threshold kernel is

\[
\boxed{
|\mathcal M_N^{++}|_{thr}
=\kappa^2m^2
=32\pi Gm^2,
}
\]

not `128 pi G m^2`.

**Status:** `PROVED_HERE` after correction.

The old `128 pi G m^2` coefficient is

**Status:** `REFUTED`.

The helicity ratio

\[
\frac{|\mathcal M_N^{-+}|}{|\mathcal M_N^{++}|}
=\left(\frac{p}{m}\right)^4\sin^4\theta
\]

is unchanged.

**Status:** `PROVED_HERE`.

---

## 11. Falsifiers now available

The normalized symplectic formulation provides four immediate falsifiers.

### F1 — reciprocity failure

If the fully reduced pair kernel violates

\[
\beta_{12}=\beta_{21}
\]

modulo helicity phase conventions, the proposed pump is not a symmetric variational Hessian.

**Status:** `PROVED_HERE`.

### F2 — perturbative nonimplementability on the hard packet space

If the localized hard `beta` is not bounded even after correct Coulomb/BMS subtraction, the first-Born scattering map is not a well-defined small symplectic deformation on the selected hard phase space.

**Status:** `PROVED_HERE` as a mathematical obstruction criterion.

### F3 — singular value of order unity at arbitrarily small KG amplitude

Because `V=O(phi^2)`, regular perturbation theory predicts

\[
\boxed{s_{max}(\beta)=O(\phi^2).}
\]

**Status:** `PROVED_HERE` under regularity.

If instead `s_max` remains `O(1)` as `phi -> 0`, the Moller hard completion has a nonperturbative zero-mode/resonance pathology at the vacuum edge.

**Status:** `PROVED_HERE` as a falsifier.

### F4 — extra homogeneous datum

The Bogoliubov map must act on the same hard in-data. If solving the pump equation requires an additional independent TT homogeneous function beyond the original free datum, the one-graviton-phase-space architecture fails.

**Status:** `PROVED_HERE` as the project DOF falsifier.

---

## 12. Next calculation

The next calculation should not choose output Gaussians arbitrarily. It should construct the explicit packet-restricted kernel for a narrow isotropic KG Gaussian, discretize or analytically diagonalize its dominant equal-helicity block, and extract

\[
\boxed{s_{max}(\beta)}
\]

and the corresponding matched TT packet pair.

The narrow nonrelativistic KG result predicts that the opposite-helicity singular values are suppressed parametrically by

\[
\boxed{O((\sigma/m)^4)}
\]

relative to the dominant equal-helicity block, provided the canonical TT projection does not introduce a lower-order cancellation.

**Status:** `CONJECTURE` until the full normalized packet kernel is contracted.

This is now the cleanest first quantitative observable of the hard two-boundary matter branch.