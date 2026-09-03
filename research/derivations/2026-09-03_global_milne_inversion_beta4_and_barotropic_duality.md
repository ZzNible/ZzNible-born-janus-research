# Global Milne inversion, beta0 = +4, and barotropic duality

**Date:** 2026-09-03

This pass tests the finite-dimensional/global scalar split with the minimal candidate slope `beta_0=+4`. The result is stronger than a sign fit: `+4` is uniquely selected if the global reciprocal spatial reflection is required to extend to a conformal involution of the full FLRW spacetime which maps the Milne vacuum to itself with reversed time orientation.

The same construction reproduces exactly the **radiation** scaling appearing in the 2021 Janus FLRW equations, but not the published **dust** scaling. It therefore gives a concrete corrected completion candidate rather than a faithful reproduction of every historical Janus era.

All important claims use the project status vocabulary.

---

## 1. Correction of the zero-mode normalization

The previous local/global split defined

\[
\zeta:=\frac16\ln\frac{V[q]}{V_*(T)}.
\]

For homogeneous FLRW, `V proportional a^3`, so if the midpoint scale is `A_*`,

\[
\boxed{\zeta=\frac12\ln\frac{a}{A_*}.}
\]

If the global scalar mode is reflected,

\[
\zeta_-=-\zeta_+,
\]

then

\[
\boxed{b=\frac{A_*^2}{a}.}
\]

Since `b=u_0^4 a`,

\[
\boxed{u_0^4=\frac{A_*^2}{a^2},\qquad x:=\ln u_0=-\zeta.}
\]

Therefore

\[
\boxed{\frac{dx}{d\zeta}=-1.}
\]

Status: `PROVED_HERE`.

The previous note stated `dx/dzeta=-1/2`; that statement is

\[
\boxed{\texttt{REFUTED}}.
\]

However, if one uses instead the logarithmic scale displacement

\[
\delta:=\ln(a/A_*),
\]

then

\[
\boxed{\frac{dx}{d\delta}=-\frac12.}
\]

Thus the previously derived acceleration window expressed in terms of `delta ln a` remains correct. Only the label/normalization of the derivative with respect to `zeta` was wrong.

---

## 2. Global reciprocal spatial reflection

Use one fixed positive global scale `A_*` on the homogeneous branch and define

\[
\boxed{b=\frac{A_*^2}{a}.}
\]

Equivalently,

\[
\boxed{ab=A_*^2.}
\]

This is an exact involution:

\[
 a\mapsto A_*^2/a\mapsto a.
\]

Status: `PROVED_HERE`.

In terms of the global canonical logarithmic-volume pair `(zeta,P_zeta)`, the map

\[
\boxed{(\zeta,P_\zeta)\mapsto(-\zeta,+P_\zeta)}
\]

is anti-symplectic and adds no second homogeneous canonical pair.

Status: prior/current `PROVED_HERE`.

---

## 3. Full-spacetime conformal completion fixes beta0 = +4

Let the lapse readout on the global mode be

\[
N_-=-e^{g_0(x)}N_+,
\qquad x=\ln u_0,
\]

where the minus sign selects the antichronous orientation.

The spatial metrics obey

\[
q_-=u_0^8q_+.
\]

Demand that the **entire** spacetime metric, with the same spatial shift, transform by the same Weyl factor:

\[
\boxed{g_-=u_0^8g_+.}
\]

Then necessarily

\[
N_-^2=u_0^8N_+^2,
\]

and hence, with the antichronous orientation,

\[
\boxed{N_-=-u_0^4N_+.}
\]

Therefore

\[
\boxed{g_0(x)=4x,\qquad \beta_0=g_0'(0)=+4.}
\]

Status: `PROVED_HERE` conditional on the full-spacetime conformal-reflection principle.

Thus `beta_0=+4` is not an arbitrary numerical choice once this geometric principle is imposed.

The principle itself is a completion hypothesis, not a statement of the Janus papers.

Status: `CONJECTURE` as the Born/global completion principle.

---

## 4. Independent vacuum selection: Milne maps exactly to Milne

Take the hyperbolic vacuum Milne metric

\[
\boxed{ds_+^2=-dt^2+t^2dH_3^2.}
\]

Set

\[
a=t,
\qquad
b=\frac{A_*^2}{t},
\qquad
N_-=-\frac{A_*^2}{t^2}.
\]

Define the oriented minus proper time

\[
\boxed{\tau_-:=\frac{A_*^2}{t}.}
\]

Then

\[
d\tau_-=-\frac{A_*^2}{t^2}dt=N_-dt
\]

and the minus metric becomes exactly

\[
\boxed{ds_-^2=-d\tau_-^2+\tau_-^2dH_3^2.}
\]

Thus it is again Minkowski spacetime in Milne coordinates.

Status: `PROVED_HERE`.

Conversely, starting only from the reciprocal spatial law `b=A_*^2/a` and requiring the Milne vacuum to map to a Milne vacuum fixes

\[
|N_-|=|db/dt|=A_*^2/t^2=b/a,
\]

which again gives `beta_0=+4`.

Status: `PROVED_HERE`.

This is an independent selection argument for the same slope.

---

## 5. Exact involution of the homogeneous spacetime readout

For arbitrary homogeneous `a(t)` define

\[
\boxed{
 b=\frac{A_*^2}{a},
\qquad
N_-=-\frac{A_*^2}{a^2}N_+.
}
\]

Since

\[
\frac{b}{a}=\frac{A_*^2}{a^2}=u_0^4,
\]

the spacetime metrics satisfy

\[
\boxed{g_-=\left(\frac{b}{a}\right)^2g_+}
\]

for the same shift.

Status: `PROVED_HERE`.

Applying the same rule again gives

\[
 a''=A_*^2/b=a,
\]

and

\[
N_+''=-\frac{A_*^2}{b^2}N_-=N_+,
\]

because `ab=A_*^2`.

Therefore the global homogeneous spacetime readout is an exact involution.

Status: `PROVED_HERE`.

This exact global statement must not be confused with a full 3+1 field-space involution for arbitrary inhomogeneous data, which remains `CONJECTURE`.

---

## 6. Relation to the 2021 Janus radiation factor

In the 2021 Janus FLRW system the two published metrics use a common chronological marker and unit time coefficients, while the interaction scalars are

\[
V=W=1
\]

for dust and

\[
\boxed{V=b/a,\qquad W=a/b}
\]

for radiation.

Status: `SOURCE_JANUS`.

For the present reciprocal spacetime readout,

\[
\boxed{\frac{|N_-|}{N_+}=\frac ba.}
\]

Therefore the full four-volume Jacobian is

\[
\boxed{
\sqrt{\frac{|g_-|}{|g_+|}}
=\frac{|N_-|}{N_+}\left(\frac ba\right)^3
=\left(\frac ba\right)^4.
}
\]

Status: `PROVED_HERE`.

The published radiation cross coefficient contains

\[
V\left(\frac ba\right)^3
=\left(\frac ba\right)^4.
\]

Hence the **numerical/geometric factor** appearing in the published radiation source is exactly equal to the full spacetime volume Jacobian of the reciprocal readout.

Status: `PROVED_HERE` as a comparison of formulas.

This does not mean that the Janus paper interprets `V` as a lapse ratio; it does not. That interpretation is ours.

Status: source-scope clarification `PROVED_HERE`.

For dust, the published factor is only `(b/a)^3`, whereas the reciprocal spacetime Jacobian remains `(b/a)^4`; this one extra factor is precisely the dust mismatch derived below.

---

## 7. General barotropic cross Hamiltonian

Let a positive-energy minus-sector homogeneous barotrope obey

\[
H_-^{bare}=E_-b^{-3w},
\qquad E_->0.
\]

With the Janus cross sign and the reciprocal lapse magnitude

\[
\ell_0=\frac{|N_-|}{N_+}=\frac ba,
\]

the parent minus contribution is

\[
U_-=-\mu\ell_0H_-^{bare}.
\]

Using `b=A_*^2/a`,

\[
\boxed{
U_-
=-\mu E_-A_*^{2-6w}a^{3w-2}.
}
\]

Status: `PROVED_HERE`.

This can be rewritten as

\[
\boxed{U_-\propto-a^{-3w_*}}
\]

with

\[
\boxed{w_*:=\frac23-w.}
\]

Status: `PROVED_HERE`.

Thus the reciprocal global map induces an involutive equation-of-state duality

\[
\boxed{w\mapsto w_*=\frac23-w,\qquad w_{**}=w.}
\]

Status: `PROVED_HERE` under the barotropic Hamiltonian assumption.

Radiation is the unique fixed point:

\[
\boxed{w=\frac13\quad\Longleftrightarrow\quad w_*=\frac13.}
\]

Status: `PROVED_HERE`.

More generally, for a power lapse law `g_0(x)=beta_0 x`, the duality is

\[
w_* = \frac{\beta_0}{6}-w.
\]

Requiring radiation to be self-dual uniquely fixes

\[
\boxed{\beta_0=4.}
\]

Status: `PROVED_HERE`.

This is a third, independent structural selection argument for `+4`.

---

## 8. Exact plus-sector Friedmann law generated by minus matter

Use the reduced gravitational constraint

\[
C=-\frac{p_a^2}{12a}+3a+U_-=0
\]

and `N_+=1`. Since `U_-` is momentum independent,

\[
p_a=-6a\dot a.
\]

The constraint gives

\[
\boxed{
\dot a^2
=1-D_w a^{-3(1-w)},
}
\]

with

\[
\boxed{
D_w:=\frac{\mu E_-}{3}A_*^{2-6w}>0.
}
\]

Status: `PROVED_HERE`.

Differentiating,

\[
\boxed{
\ddot a
=\frac{3}{2}(1-w)D_w\,a^{-3(1-w)-1}.
}
\]

Status: `PROVED_HERE`.

Therefore positive minus matter accelerates the plus branch for

\[
\boxed{w<1.}
\]

Status: `PROVED_HERE`.

In particular both dust and radiation give the intended repulsive sign.

---

## 9. Radiation is reproduced exactly on the plus branch

For radiation `w=1/3`,

\[
D_R=\frac{\mu E_R}{3},
\]

and

\[
\boxed{
\dot a^2=1-\frac{D_R}{a^2},
\qquad
\ddot a=\frac{D_R}{a^3}.
}
\]

Status: `PROVED_HERE`.

These are exactly the internally consistent 2021 Janus positive-radiation equations, up to the already known normalization of `mu E_R` against `|chi E|`.

Status: `PROVED_HERE` comparison with `SOURCE_JANUS`.

Thus the reciprocal Born/global completion passes the published **plus radiation** benchmark exactly.

---

## 10. Dust is necessarily modified

For dust `w=0`,

\[
\boxed{
\dot a^2
=1-\frac{D_M}{a^3},
\qquad
D_M=\frac{\mu E_MA_*^2}{3},
}
\]

and

\[
\boxed{
\ddot a
=\frac{3D_M}{2a^4}
=\frac{\mu E_MA_*^2}{2a^4}>0.
}
\]

Status: `PROVED_HERE`.

The published Janus dust branch instead has a correction proportional to `1/a` in `dot a^2` and acceleration proportional to `1/a^2`.

Therefore exact published dust equivalence is

\[
\boxed{\texttt{REFUTED}}
\]

for this global reciprocal completion.

The repulsive sign survives, but the late-time scaling is different and decays faster.

Status: `PROVED_HERE`.

This is a falsifiable phenomenological difference, not a hidden convention change.

---

## 11. Exact minus proper-time dynamics and opposite acceleration

Use the signed antichronous lapse

\[
N_-=-\frac{A_*^2}{a^2}N_+.
\]

Let

\[
D_+:=\frac1{N_+}\frac{d}{dt},
\qquad
D_-:=\frac1{N_-}\frac{d}{dt}
\]

be the oriented normal derivatives.

Since

\[
b=A_*^2/a,
\]

one gets exactly

\[
\boxed{D_-b=D_+a.}
\]

Status: `PROVED_HERE`.

Differentiating again,

\[
\boxed{
D_-^2b
=-\frac{a^2}{A_*^2}D_+^2a
=-\frac abD_+^2a.
}
\]

Status: `PROVED_HERE`.

Hence the two physical scale factors have **strictly opposite proper-time acceleration signs** wherever the acceleration is nonzero.

Status: `PROVED_HERE`.

This is kinematic and EOS independent inside the reciprocal global readout.

Using the plus first integral gives the exact minus first integral

\[
\boxed{
(D_-b)^2
=1-\frac{\mu E_-}{3A_*^4}
 b^{3(1-w)}.
}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
D_-^2b
=-\frac{\mu E_-}{2A_*^4}(1-w)b^{2-3w}.
}
\]

Status: `PROVED_HERE`.

For `w<1`, the plus branch has a minimum/bounce scale while the minus branch has a maximum/turnaround scale in its own oriented future.

Status: `PROVED_HERE`.

The minus law is not the published Janus common-time law, even for radiation. Only the plus radiation equation and the opposite physical acceleration sign coincide with the published benchmark.

Status: exact minus-law equivalence `REFUTED`.

---

## 12. Self-dual event

At

\[
\boxed{a=b=A_*}
\]

the global map is at its fixed spatial midpoint.

For any barotropic `w`, the plus and minus proper speeds are equal in magnitude and the proper accelerations are exactly equal and opposite:

\[
\boxed{
(D_+a)^2=(D_-b)^2
=1-\frac{\mu E_-}{3A_*^{1+3w}},
}
\]

\[
\boxed{
D_-^2b=-D_+^2a
=-\frac{\mu E_-}{2}(1-w)A_*^{-2-3w}.
}
\]

Status: `PROVED_HERE`.

This makes `A_*` a natural candidate for a global self-dual synchronization/transition scale.

Status: `CONJECTURE` as physical interpretation.

---

## 13. Radiation-to-dust matching at the self-dual scale

Suppose a sharp radiation-to-dust transition occurs at

\[
a=b=A_*.
\]

Continuity of the plus velocity between

\[
\dot a^2=1-\frac{\mu E_R}{3a^2}
\]

and

\[
\dot a^2=1-\frac{\mu E_MA_*^2}{3a^3}
\]

requires

\[
\boxed{E_R=E_MA_*.}
\]

Status: `PROVED_HERE`.

This is the same relation obtained from equality of standard radiation and dust densities at the transition,

\[
E_R/A_*^4=E_M/A_*^3.
\]

Status: `PROVED_HERE`.

Thus the reciprocal completion admits a continuous era transition at its self-dual point without an EOS-dependent change of the spatial deck.

Status: `PROVED_HERE` under the sharp-transition assumptions.

Whether Janus primeval physics selects this self-dual transition is

\[
\boxed{\texttt{CONJECTURE}}.
\]

---

## 14. What beta0 = +4 does and does not solve

It solves, within the global zero-mode sector:

1. the previous sign ambiguity: dust and radiation both repel the plus branch;
2. the predictive ambiguity of the linear global lapse slope, **if** one accepts the Milne/Weyl reciprocity principle;
3. exact vacuum-to-vacuum Milne inversion;
4. exact plus-radiation Janus scaling;
5. a single era-independent spatial deck `ab=A_*^2`;
6. exact opposite proper-time acceleration signs.

Status: items 1--6 `PROVED_HERE` under the stated candidate assumptions.

It does **not** solve:

1. exact published dust scaling;
2. exact published minus-radiation common-time equation;
3. the physical determination of the global scale `A_*`;
4. extension of the global reciprocal rule to the full inhomogeneous 3+1 scalar sector;
5. full Poincare/JSG charge matching of the conformal inversion.

Status: 1--2 `REFUTED` as equivalences; 3--5 `CONJECTURE` / open.

---

## 15. Current interpretation

The strongest current global candidate is therefore:

\[
\boxed{
\text{local/nonzero scalar modes: established elliptic Janus reflection with }\beta_{loc}=-4,
}
\]

combined with

\[
\boxed{
\text{global homogeneous mode:}
\quad
ab=A_*^2,
\quad
N_-=-\frac baN_+.
}
\]

The global rule is an exact Milne/Weyl reciprocal involution and has a distinguished radiation fixed point.

Status: construction `CONJECTURE`; the stated mathematical properties are `PROVED_HERE`.

The next highest-value tests are:

1. check whether the global scale `A_*` can be fixed by a non-arbitrary transition or JSG/Born charge condition;
2. test the modified dust law against the required late-time acceleration phenomenology before investing in a full 3+1 extension;
3. derive the global canonical charge transformation and determine whether the antichronous conformal inversion realizes the JSG grading `E,P odd; J,K even` or only a weaker orientation reversal.
