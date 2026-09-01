# FLRW two-era universal-readout no-go

**Date:** 2026-09-02

This note sharpens the FLRW universality obstruction. It proves directly at the reduced dynamical level that the published physical dust branch and the internally consistent 2021 radiation branch cannot both be intertwined by one regular instantaneous gravity-only readout

\[
\boxed{b=F(a,\dot a)}
\]

on an open neighbourhood of the common Milne regime, unless one introduces an additional branch/matter datum or abandons one of the published flows.

All important statements use the project status vocabulary.

---

## 1. Published physical branches written as vector fields

Use the positive-sector physical branch with `E<0`, `k=-1`.

For dust, after eliminating the conserved constant,

\[
\dot a^2=1-\frac{C}{a},
\qquad
\ddot a=\frac{C}{2a^2}
=\frac{1-\dot a^2}{2a}.
\]

Thus on coordinates `(a,v)` with `v=dot a`,

\[
\boxed{
X_M
=v\,\partial_a
+\frac{1-v^2}{2a}\,\partial_v.
}
\]

The desired expanding minus dust speed is

\[
\boxed{
U_M(a,v,b)
=\sqrt{1+\frac{a(1-v^2)}{b}}.
}
\]

Status: `PROVED_HERE` from the published dust equations and their first integral.

For the 2021 radiation equations,

\[
\dot a^2=1-\frac{\kappa}{a^2},
\qquad
\ddot a=\frac{\kappa}{a^3}
=\frac{1-v^2}{a},
\]

so

\[
\boxed{
X_R
=v\,\partial_a
+\frac{1-v^2}{a}\,\partial_v.
}
\]

The desired expanding minus radiation speed is

\[
\boxed{
U_R(a,v,b)
=\sqrt{1+\frac{a^2(1-v^2)}{b^2}}.
}
\]

Status: `PROVED_HERE` from the 2021 radiation equations.

---

## 2. Universal-readout requirement

Assume there exists one `C^2` readout

\[
\boxed{b=F(a,v)}
\]

which is independent of the matter equation of state and intertwines both published flows.

Then it must satisfy simultaneously

\[
\boxed{X_MF=U_M(a,v,F)}
\]

and

\[
\boxed{X_RF=U_R(a,v,F)}.
\]

Status: theorem hypothesis.

The common late-time/Milne regime is `v -> 1`, where both positive-sector vector fields approach `partial_a` and both desired minus speeds approach 1.

At `v=1`, both equations therefore imply

\[
\boxed{F_a(a,1)=1}.
\]

Hence on every connected interval

\[
\boxed{F(a,1)=a+c}
\]

for a constant `c` (which may encode a fixed global normalization, but is not allowed to depend on the EOS in a universal readout).

Status: `PROVED_HERE`.

---

## 3. Expansion about the Milne regime

Set

\[
s:=1-v^2
\]

and expand

\[
F(a,v)=a+c+f_1(a)s+O(s^2).
\]

Status: `PROVED_HERE` from `C^2` regularity.

Expanding the dust intertwining equation to first order in `s` gives

\[
\boxed{
f_1'
-\frac12
-\frac{f_1}{a}
=\frac{a}{2(a+c)}.
}
\]

Expanding the radiation equation gives

\[
\boxed{
f_1'
-\frac12
-\frac{2f_1}{a}
=\frac{a^2}{2(a+c)^2}.
}
\]

Status: `PROVED_HERE` by direct Taylor expansion.

Subtracting yields

\[
\boxed{
f_1(a)=\frac{a^2c}{2(a+c)^2}}.
\]

Substituting this back into the dust equation leaves the exact residual

\[
\boxed{
-\frac{2a^3+6a^2c+3ac^2+c^3}
{2(a+c)^3}=0.
}
\]

The numerator is a nonzero polynomial in `a`; its `a^3` coefficient is 2. It cannot vanish on an open interval for any constant `c`.

Therefore the two first-order intertwining conditions are incompatible.

Status: `PROVED_HERE`.

---

## 4. No-go theorem

Under the assumptions:

1. the physical accelerated dust flow is the published `E<0`, `k=-1` Janus branch;
2. the radiation flow is the internally consistent 2021 Janus radiation system;
3. both sectors use the same instantaneous gravity-only readout `b=F(a,dot a)`;
4. `F` is `C^2` near the common Milne regime `dot a=1`;
5. no EOS-dependent branch label is supplied to `F`;

there exists no such universal readout on an open neighbourhood of the Milne regime.

\[
\boxed{
\text{one regular instantaneous gravity-only FLRW deck}
+\text{published dust}
+\text{published 2021 radiation}
}
\]

is

\[
\boxed{\texttt{REFUTED}}.
\]

This is a minisuperspace dynamical no-go. It is independent of the earlier 3+1 arbitrary-lapse HDA no-go.

---

## 5. Canonical-action version of the same obstruction

For a barotropic minus fluid with constant EOS `w`, the bare homogeneous matter Hamiltonian scales as

\[
H_-^{bare}=E_-\,b^{-3w}.
\]

Let the minus spatial readout be momentum dependent,

\[
b=F(a,p),
\qquad F_p\neq0.
\]

Suppose a universal geometry-only scalar factor `U(a,p)` multiplies the bare minus Hamiltonian in the parent scalar constraint. Its contribution is

\[
-UF^{-3w}E_-.
\]

If one insists on preserving the standard gravitational velocity relation used in the published FLRW equations for arbitrary `E_-`, the parent `dot a` equation requires

\[
\boxed{\partial_p(UF^{-3w})=0.}
\]

For dust `w=0`, this implies

\[
U_p=0.
\]

For radiation `w=1/3`, it then implies

\[
F_p=0,
\]

contradicting the genuinely momentum-dependent deck.

Therefore no single EOS-independent scalar multiplier can simultaneously cancel the momentum reaction for dust and radiation.

Status: `PROVED_HERE`.

The published Janus choice

\[
\boxed{V_w=(b/a)^{3w}}
\]

does exactly the EOS-dependent cancellation:

\[
V_wH_-^{bare}=E_-a^{-3w},
\]

which is momentum independent even when `b=F(a,p)`.

Status: `PROVED_HERE`.

Thus the published `V=1` (dust) and `V=b/a` (radiation) can be interpreted as EOS-dependent compensators which suppress the canonical momentum-reaction generated by a momentum-dependent minus readout.

Status: `PROVED_HERE` as a reduced canonical interpretation; this interpretation is not itself stated in the Janus papers.

---

## 6. Explicit radiation certificate

For the 2021 radiation deck, use the standard reduced GR momentum normalization

\[
p=-6a\dot a
\]

on the expanding branch. Then

\[
\kappa=a^2-\frac{p^2}{36}.
\]

The exact radiation time-of-flight relation

\[
\sqrt{b^2+\kappa}-\sqrt{a^2-\kappa}=\Delta_R
\]

becomes, for `p<0`,

\[
\boxed{
b^2
=\Delta_R^2-\frac{\Delta_R p}{3}-a^2+\frac{p^2}{18}.}
\]

Hence

\[
\boxed{F_p=\frac{p-3\Delta_R}{18b}}
\]

generically.

Status: `PROVED_HERE`.

With a universal bare radiation contribution `-E_-/b`, the parent velocity equation acquires

\[
\boxed{
\delta\dot a
=E_-\frac{F_p}{b^2}
=E_-\frac{p-3\Delta_R}{18b^3},
}
\]

up to the overall coupling normalization/sign convention.

This is nonzero generically and destroys the standard published relation `p=-6a dot a`.

Status: `PROVED_HERE`.

Multiplication by the published radiation factor `V=b/a` changes `-E_-/b` into `-E_-/a`, and the reaction vanishes identically.

Status: `PROVED_HERE`.

---

## 7. Primeval-era source check

The 2025 variable-constants preprint says only that decoupling is assumed to occur at the same time in both populations. It then assigns separate variable-constant sets to the positive and negative sectors and explicitly states that the strong asymmetry is believed to arise from an instability of the coupled equations which the authors are still studying.

It does **not** provide, in the inspected text, a condition `a=bar a` or another explicit law that uniquely fixes the relative FLRW deck/modulus at the transition.

Status: `SOURCE_JANUS` for what the paper states; `PROVED_HERE` for the absence of an explicit equality law in the inspected equations/text.

Therefore the primitive-era paper currently does not supply the missing universal branch selector needed to evade Sections 3--4.

Status: `PROVED_HERE` as a source-scope conclusion.

---

## 8. Minimal exits

The no-go isolates four distinct escape routes:

1. allow the readout to depend on an EOS/matter branch variable;
2. allow a noncanonical matter-dependent momentum reaction and modify the published radiation equations;
3. allow additional global/history data selecting different deck members in different eras;
4. abandon a single instantaneous readout and use a higher-jet/history/foliation-response structure.

Status of these as logical exits: `PROVED_HERE`.

No one of them is yet selected by the Janus primary sources.

Status: `PROVED_HERE` based on the inspected corpus.

The most conservative completion route is currently (2): retain one universal geometry-only coupling/readout and accept a modified pressure/radiation sector, since dust is unaffected when `w=0`.

Status: `CONJECTURE`.