# Soft-BMS equivariance forces a hard/soft grading split

Date: 2026-08-27

## 1. Purpose

The previous Bondi pass used a simple full-history folded relation of the form

\[
D_{AB}(v)=-\mathcal A^*C_{AB}(-v).
\]

That relation is valid as a useful fixed-soft-frame hard-radiative benchmark, but the full BMS transformation law shows that it is **not** an equivariant map on the extended radiative phase space once the supertranslation Goldstone mode is retained.

This note performs the missing supertranslation test.

Primary external benchmark:

Temple He, Vyacheslav Lysov, Prahar Mitra, Andrew Strominger,
*BMS supertranslations and Weinberg's soft graviton theorem*, JHEP 05 (2015) 151, arXiv:1401.7026.

The result is a precise soft-boundary squeeze:

- PT/deck + Janus oddness can act oddly on the hard radiative shear;
- BMS equivariance forces the supertranslation Goldstone mode to transform with the opposite fiber parity;
- the soft memory mode is geometrically even;
- therefore a single linear globally symplectic or anti-symplectic fiber involution on the minimal extended BMS phase space does not exist under these assumptions;
- the JSG translation sign survives because the soft charge vanishes for ordinary translations, but there is no uniform `P -> -P` extension to all supertranslations.

## 2. Standard BMS transformations at `I+` and `I-`

In the conventions of He-Lysov-Mitra-Strominger, at future null infinity

\[
\boxed{
\delta_f C_{zz}=f\,N_{zz}-2D_z^2f,
\qquad
N_{zz}=\partial_uC_{zz}.
}
\]

At past null infinity

\[
\boxed{
\delta_g D_{zz}=g\,M_{zz}+2D_z^2g,
\qquad
M_{zz}=\partial_vD_{zz}.
}
\]

Status: `KNOWN_THEOREM`.

The same source introduces boundary Goldstone/soft variables. Schematically, suppressing the spin-2 differential operator on the sphere,

\[
C_{\rm vac}\leftrightarrow\text{supertranslation Goldstone},
\qquad
\mathcal N:=\int du\,N\leftrightarrow\text{soft graviton/memory mode},
\]

with analogous variables `D_vac, Mcal` at `I-`.

Status: `KNOWN_THEOREM`.

## 3. PT automorphism of the leading supertranslation parameter

Under the spacetime PT/deck fold

\[
u\mapsto-v,
\qquad
\Omega\mapsto\mathcal A\Omega,
\]

the leading BMS vector `f partial_u` pushes forward to

\[
\boxed{
f\partial_u\mapsto-(\mathcal A^*f)\partial_v.}
\]

Therefore the PT-conjugated supertranslation parameter is

\[
\boxed{
\alpha f=-\mathcal A^*f.
}
\]

Status: `PROVED_HERE` at the leading null-generator level.

For the translation subspace `l=0,1`, this reduces to the expected PT/Poincare odd translation generator.

Status: `PROVED_HERE`.

This PT automorphism must not be confused with the standard **diagonal scattering matching** of BMS parameters, for which the usual convention is `f^-=f` after antipodal identification.

Status: `KNOWN_THEOREM` / scope distinction.

## 4. Split the shear into soft vacuum and hard radiative pieces

Write schematically

\[
C=C_{\rm vac}+\sigma,
\qquad
N=\partial_u\sigma,
\]

and similarly

\[
D=D_{\rm vac}+\rho,
\qquad
M=\partial_v\rho.
\]

The BMS action splits as

\[
\boxed{
\delta_fC_{\rm vac}=-2\mathcal Df,
\qquad
\delta_f\sigma=fN,
}
\]

and

\[
\boxed{
\delta_gD_{\rm vac}=+2\mathcal Dg,
\qquad
\delta_g\rho=gM,
}
\]

where `mathcal D f` denotes the tracefree angular Hessian (`D_z^2 f` in helicity components).

Status: `PROVED_HERE` as the decomposition of the known transformation law.

## 5. Hard Janus oddness is compatible with PT-BMS transport

Take the hard radiative Janus fold

\[
\boxed{
\rho(v)=-\mathcal A^*\sigma(-v).
}
\]

Then

\[
\boxed{
M(v)=+\mathcal A^*N(-v).
}
\]

Status: `PROVED_HERE`.

Apply the hard map to the plus BMS transport term:

\[
\mathcal J_h[fN]
=-(\mathcal A^*f)(\mathcal A^*N)
=(\alpha f)M.
\]

Therefore

\[
\boxed{
\mathcal J_h(\delta_f\sigma)
=\delta_{\alpha f}\rho.
}
\]

Status: `PROVED_HERE`.

Thus the odd hard radiative tangent is **not** in conflict with the PT-conjugated BMS transport term.

## 6. BMS equivariance forces the soft Goldstone to be fiber-even

Let the soft vacuum mode transform under the folded map with an unknown sign `s=+-1`:

\[
D_{\rm vac}=s\,\mathcal A^*C_{\rm vac}.
\]

Then

\[
\mathcal J_s[-2\mathcal Df]
=-2s\,\mathcal D(\mathcal A^*f).
\]

But on `I-`, with `g=alpha f=-A^*f`,

\[
+2\mathcal Dg
=-2\mathcal D(\mathcal A^*f).
\]

Equivariance therefore requires

\[
\boxed{s=+1.}
\]

Status: `PROVED_HERE`.

Hence the minimal PT/BMS-compatible fiber grading is

\[
\boxed{
\text{hard radiative shear}: -1,
\qquad
\text{soft Goldstone vacuum mode}: +1.
}
\]

This is a concrete realization of the earlier abstract conclusion that the fiber grading must be operator-valued rather than a scalar sign.

## 7. The naive full-history odd shear map is not BMS-equivariant

If one instead applies the same odd sign to the complete shear,

\[
D(v)=-\mathcal A^*C(-v),
\]

then applying the map to the plus transformation gives

\[
\mathcal J(\delta_fC)
=-(\mathcal A^*f)M+2\mathcal D(\mathcal A^*f).
\]

The PT-conjugated minus transformation with `g=-A^*f` gives

\[
\delta_gD
=-(\mathcal A^*f)M-2\mathcal D(\mathcal A^*f).
\]

The difference is

\[
\boxed{
\mathcal J(\delta_fC)-\delta_{\alpha f}D
=4\mathcal D(\mathcal A^*f).
}
\]

For a genuine `l>=2` supertranslation this is nonzero.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\text{full-history universal odd shear fold}
+\text{PT-conjugated full BMS equivariance}
}
\]

is `REFUTED`.

It remains a valid restricted hard-radiative/fixed-soft-frame benchmark when the Goldstone mode is frozen or `mathcal D f=0`.

## 8. Soft memory is geometrically even

From the hard map

\[
M(v)=\mathcal A^*N(-v),
\]

define the soft zero modes

\[
\mathcal N=\int_{-\infty}^{+\infty}du\,N(u),
\qquad
\mathcal M=\int_{-\infty}^{+\infty}dv\,M(v).
\]

Changing variable `u=-v` gives

\[
\boxed{
\mathcal M=+\mathcal A^*\mathcal N.
}
\]

Status: `PROVED_HERE`.

Thus both the BMS-equivariant Goldstone mode and the geometric leading memory are even under the fiber part of the PT fold, while the finite-frequency hard shear is odd.

## 9. Hard/soft symplectic-sign mismatch

The minimal extended supertranslation phase space contains a soft canonical pairing schematically of the form

\[
\boxed{
\Omega_{soft}\propto
\int_{S^2}\delta(\mathcal D\mathcal N)\wedge\delta C_{\rm vac}.
}
\]

Status: `KNOWN_THEOREM` (equivalent formulations appear in He et al. and in modern extended null-infinity phase spaces).

Since both `C_vac` and `Ncal` are even,

\[
\boxed{
\mathcal J_{soft}^*\Omega_{soft}=+\Omega_{soft}.
}
\]

Status: `PROVED_HERE`.

By contrast, for the hard radiative Ashtekar-Streubel piece

\[
\Omega_{hard}\propto\int du\,\delta N\wedge\delta\sigma,
\]

with `sigma` odd and `N` even after the time reversal,

\[
\boxed{
\mathcal J_{hard}^*\Omega_{hard}=-\Omega_{hard}.
}
\]

Status: `PROVED_HERE`.

Therefore, when both sectors are nonzero, there is no constant `epsilon=+-1` such that

\[
\boxed{
\mathcal J^*\Omega_{ext}=\epsilon\Omega_{ext}
}
\]

for the naive block-diagonal linear map on the minimal extended BMS phase space.

Status: `PROVED_HERE`.

Hence the completion class

> one **linear block-diagonal** PT/fiber involution which is globally symplectic or globally anti-symplectic on the minimal hard+soft BMS phase space, while also giving hard Janus oddness and PT-BMS equivariance

is

\[
\boxed{\texttt{REFUTED}.}
\]

## 10. This is not yet a no-go for the one-parent readout architecture

A history-level physical readout need not itself be a canonical transformation of the complete asymptotic phase space. The failure above does, however, rule out the simplest attempt to promote the linear hard anti-symplectic graph unchanged into the soft sector.

The remaining possibilities include:

- a nonlinear/state-dependent fiber map with hard-soft cross terms in the symplectic form;
- additional but non-propagating boundary/edge structure;
- treating the two null boundaries as in/out arguments of a canonical scattering relation rather than as two simultaneous Cauchy copies;
- defining JSG charges as oriented readouts pulled back from the one parent moment map rather than demanding the readout map itself be a Poisson automorphism.

Status: `PROVED_HERE` as the logical remaining classes; their realization is `CONJECTURE`.

## 11. Supertranslation generators: hard and soft signs differ

He et al. give, schematically,

\[
\boxed{
T_+(f)=H_+(f)-S_+(f),
}
\]

\[
\boxed{
T_-(g)=H_-(g)+S_-(g),
}
\]

where `H` is quadratic in news and `S` is linear in the soft memory mode.

Status: `KNOWN_THEOREM`.

Under the PT parameter `g=alpha f=-A^*f` and the geometric maps above,

\[
H_-(\alpha f)=-H_+(f),
\]

while, denoting by `B(f)` the common positive-sign soft functional,

\[
S_-(\alpha f)=-B(f),
\qquad
T_+(f)=H_+(f)-B(f).
\]

Therefore

\[
\boxed{
T_-(\alpha f)=-H_+(f)-B(f).
}
\]

Status: `PROVED_HERE`.

It follows that for generic `l>=2` supertranslations

\[
\boxed{
T_-(\alpha f)\neq\pm T_+(f).
}
\]

Status: `PROVED_HERE`.

## 12. Why ordinary translations still reproduce the JSG sign

For the four ordinary translations (`l=0,1`), the tracefree angular Hessian vanishes, so the soft part is absent:

\[
\boxed{B(f_{trans})=0.}
\]

Status: `KNOWN_THEOREM`.

Hence

\[
\boxed{
T_-(\alpha f_{trans})=-T_+(f_{trans}).
}
\]

Status: `PROVED_HERE`.

This is precisely the JSG translation grading

\[
P^\mu_-=-P^\mu_+.
\]

Status: `SOURCE_JANUS` for the grading; its compatibility here is `PROVED_HERE`.

Thus the soft sector does **not** refute the finite Poincare/JSG result.

## 13. Uniform odd extension from translations to all supertranslations fails

A tempting extension would be

\[
Q^-_f=-Q^+_f
\]

for every BMS supertranslation parameter `f`.

The hard/soft decomposition above shows that this is false generically because the soft term carries a different future/past sign.

Therefore

\[
\boxed{
\text{uniform JSG-like odd grading on the entire supertranslation algebra}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

under the standard BMS phase-space conventions.

This is not a contradiction with `SOURCE_JANUS`, which fixes the Poincare generators `P^mu` and `J^{mu nu}`, not an all-BMS extension.

## 14. Parent soft theorem versus readout grading

Standard gravitational scattering uses the diagonal BMS matching near spatial infinity and the Ward identity

\[
\boxed{
T_+(f)\,\mathcal S-\mathcal S\,T_-(f)=0,
}
\]

which is equivalent to Weinberg's leading soft-graviton theorem under the assumptions of the standard construction.

Status: `KNOWN_THEOREM`.

The PT-conjugated map `alpha f=-A^*f` used for the Janus sheet readout is **not** the same map as this standard diagonal matching.

Status: `PROVED_HERE`.

Therefore the safe one-parent interpretation is:

\[
\boxed{
\text{BMS/soft theorem belongs to the parent GR scattering symmetry,}
}
\]

while

\[
\boxed{
\text{JSG/PT grading belongs to the physical sheet charge/readout map.}
}
\]

Status: `CONJECTURE` as the Born-Janus completion principle, but the necessity of distinguishing the two maps is `PROVED_HERE`.

If one instead demands that the PT/fiber Janus sheet map **itself** be the canonical diagonal BMS scattering identification, that completion class is `REFUTED` already by the parameter and soft-sign mismatch.

## 15. Correction to the preceding Bondi note

The preceding file

`2026-08-27_bondi_bms_oriented_flux_test.md`

used the full-history formula

\[
D(v)=-\mathcal A^*C(-v)
\]

through the soft sector. The following statements survive unchanged in a fixed-soft-frame/hard-radiative restriction:

- positive news norm;
- positive own-future flux;
- hard radiative time-reversal sign;
- the warning that a universal nonlinear odd mass-aspect rule fails.

However:

- the full-history fold is not a BMS-equivariant map on the extended phase space;
- the claimed global anti-symplectic fold must be restricted to the hard radiative sector;
- the alternating Bondi parity through 3PM is a **fixed-soft-frame benchmark**, not yet a full BMS-covariant theorem.

Status: `PROVED_HERE` / correction.

## 16. Strategic consequence

The soft sector has not killed the one-content/two-readout program, but it has removed another overly simple completion:

\[
\boxed{
\text{one universal linear anti-symplectic PT/fiber map on hard + soft BMS data}
}
\]

is `REFUTED`.

The minimal surviving target is now more specific:

\[
\boxed{
\text{one parent BMS/scattering structure}
+\text{PT/JSG charge readout}
+\text{operator-valued hard/soft fiber grading}
}
\]

with the parent soft theorem left intact.

The next decisive question is whether a **nonlinear hard-soft cross term** in the boundary reconstruction can make the complete pullback of the extended symplectic form canonical without introducing an independent soft pair. If not, the minimal history-level Born-Janus completion will require genuinely extra boundary/edge structure even though it still need not contain a second bulk graviton.
