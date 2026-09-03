# Physical-state saturation no-go for reciprocal K-readouts, and a constructive FLRW cross-phase deck

**Date:** 2026-09-03

## Executive result

This pass answers the previous target: can genuine homogeneous `K/p` dependence rescue the reciprocal global branch while keeping one gravitational phase space?

The answer splits sharply.

1. **No**, if the exact reciprocal metric/lapse relation is required on every physical homogeneous state for arbitrary independent matter data. Matter variation makes the physical solution set saturate an open interval of `K/p` at fixed scale factor, forcing the supposedly `K`-dependent readout to become `K`-independent on an open physical region. The previous `Omega=1/2` rank loss then returns.

2. **Yes locally**, if the algebraic reciprocal rule is abandoned and one instead uses the actual published Janus FLRW flows. On every monotone Janus solution patch, fixing one relative boundary/synchronization phase `Delta` defines an on-shell readout

\[
\boxed{b=B_\Delta(a,E)=B_\Delta(a,\dot a)}
\]

with genuine velocity/phase-space dependence and no second local canonical pair.

3. The forward and backward maps naturally use opposite phase shifts `+Delta` and `-Delta` and are mutual inverses. This is the exact finite-dimensional analogue of the already established cross-Moller construction, where two different cross maps rather than a same-space involution form the doubled Janus exchange.

This makes the history/boundary interpretation substantially more concrete: the global homogeneous mode wants a **cross-phase deck**, not a universal reciprocal same-slice involution.

---

## 1. Janus source benchmark

The 2021 Janus FLRW construction uses a common chronological marker and two scale factors `a(t), b(t)`. In the dust case it derives `V=W=1` and then two autonomous first-order equations for `a` and `b` with a shared conserved global energy `E`. In the radiation case it derives `V=b/a`, `W=a/b` and again autonomous first-order scale-factor equations.

Status: `SOURCE_JANUS`.

For the arguments below, write these equations abstractly on a monotone patch as

\[
\boxed{\dot a=F_+(a;E)},
\]

\[
\boxed{\dot b=F_-(b;E)}.
\]

The precise sign conventions and normalizations of `F_\pm` are inherited from the source-era equation under study. The structural results below require only that `F_\pm` be smooth and nonzero on the patch.

---

## 2. Physical-state saturation lemma

Let the parent homogeneous gravitational state be described by one scale coordinate `q` and one geometric normal velocity `K` (equivalently one canonical momentum on a regular Legendre patch).

Consider a matter-independent, time-local minus readout

\[
\boxed{Q=Q(q,K)},
\]

and similarly a lapse magnitude readout

\[
\boxed{L=L(N,q,K)}.
\]

Assume the exact reciprocal physical geometry is required for **every physical homogeneous solution** in an open family of independent matter data:

\[
\boxed{Q(q,K_{phys})=-q},
\]

\[
\boxed{L(1,q,K_{phys})=e^{-2q}}.
\]

Let a continuously variable matter parameter be `lambda` (for example a dust energy normalization in the plus sector). Suppose the scalar constraint on a monotone patch is

\[
\boxed{C(q,K;\lambda)=0}
\]

with

\[
C_K\neq0,
\qquad
C_\lambda\neq0.
\]

By the implicit-function theorem,

\[
K=K(q,\lambda)
\]

and

\[
\boxed{
\frac{\partial K}{\partial\lambda}
=-\frac{C_\lambda}{C_K}\neq0.
}
\]

Status: `KNOWN_THEOREM` + `PROVED_HERE` application.

Therefore, at fixed `q`, varying `lambda` over an open interval sweeps an open interval of physical `K` values.

Since `Q(q,K)+q` vanishes for all those physical values,

\[
\boxed{Q_K=0}
\]

throughout that open physical region. Likewise,

\[
\boxed{L_K=0}
\]

there.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

### Interpretation

A time-local gravity-only `K` dependence cannot remain hidden off shell while exact reciprocal geometry holds on all physical matter states: arbitrary matter data physically probe the `K` direction.

This is weaker in assumptions and stronger in conclusion than the previous note, which imposed reciprocal geometry for all off-shell momenta by hand.

---

## 3. Return of the Omega = 1/2 rank loss

The dust+radiation lapse-source matching previously fixed, on the reciprocal physical branch,

\[
L_N=1,
\]

\[
Q_N=e^{2q}-1.
\]

Exact reciprocal values give

\[
L=e^{-2q}=\Omega,
\qquad
Q=-q,
\qquad
\Omega=e^{-2q}=b/a.
\]

By the physical-state saturation lemma,

\[
L_K=Q_K=0
\]

on the open physical domain.

Hence the first two output differentials again reduce to the same `(N,q)` block as in the previous q-only analysis, and its determinant is

\[
\boxed{1-2\Omega}.
\]

Thus at

\[
\boxed{\Omega=\frac12}
\]

the full readout cannot be locally invertible, regardless of additional momentum-output rows, as long as the exact reciprocal relation is universal over the physical matter family.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

under the regular monotone-patch assumptions.

### No-go statement

The claim

> a universal matter-independent time-local `K/p` readout can preserve exact `b=A_*^2/a`, exact `L=(b/a)N`, reproduce Janus dust and radiation, and stay smooth/invertible across `Omega=1/2`

is

\[
\boxed{\texttt{REFUTED}}.
\]

### Escape clauses

At least one assumption must be changed:

1. exact reciprocal geometry is not universal on all physical matter states;
2. the readout is not time-local (`history/boundary` dependence);
3. the readout depends explicitly on matter data;
4. the domain excludes `Omega=1/2`;
5. exact dust/radiation Janus matching is abandoned.

Strict matter independence makes option 3 unattractive. The existing hard Moller architecture already realizes option 2.

---

## 4. Why published Janus itself suggests a different homogeneous structure

The published dust equations do **not** algebraically impose

\[
b=A_*^2/a.
\]

Instead they evolve `a` and `b` by two first-order autonomous equations sharing `E`.

On any monotone patch define the phase functions

\[
\boxed{
\Theta_+(a;E)
:=\int_{a_\star}^{a}\frac{d\alpha}{F_+(\alpha;E)},
}
\]

\[
\boxed{
\Theta_-(b;E)
:=\int_{b_\star}^{b}\frac{d\beta}{F_-(\beta;E)}.
}
\]

Then every solution satisfies

\[
\Theta_+(a(t);E)=t-c_+,
\]

\[
\Theta_-(b(t);E)=t-c_-.
\]

Therefore

\[
\boxed{
\Theta_-(b;E)-\Theta_+(a;E)=\Delta,
}
\]

with

\[
\boxed{\Delta:=c_+-c_-}
\]

constant along the paired solution.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

as an elementary consequence of the published first-order form.

---

## 5. One-parent data count forces a synchronization selection

At fixed `E`, the two published first-order equations each carry a time-origin constant. Their difference `Delta` is a relative synchronization datum.

At a plus state `(a,\dot a)` on a regular patch, the plus first integral determines `E`:

\[
\boxed{E=\mathcal E_+(a,\dot a)}.
\]

But it does **not** determine the relative integration constant `Delta` of the full two-scale-factor published solution family.

Thus, without an additional selection rule, the same plus gravitational state corresponds to a one-parameter family of possible `b` values.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

### Consequence

A one-gravitational-phase-space completion cannot reproduce the entire published FLRW two-scale-factor solution family as independent data.

It must either:

- select one `Delta` by a boundary/synchronization principle; or
- introduce an additional physical datum, which would violate the minimal one-phase-space program.

Therefore the completion should be understood as selecting a **subfamily** of published Janus FLRW solutions, not reproducing all their independent initial data.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the data-count statement.

Which synchronization is physically correct is `CONJECTURE` / open.

---

## 6. Constructive K-dependent on-shell readout after fixing Delta

Fix once and for all a boundary/synchronization label `Delta`.

The implicit equation

\[
\boxed{
\Theta_-(b;E)
=\Theta_+(a;E)+\Delta
}
\]

has, by the implicit-function theorem, a unique local solution

\[
\boxed{b=B_\Delta(a,E)}
\]

whenever

\[
F_-(b;E)\neq0.
\]

Status: `PROVED_HERE`.

Because the plus first integral determines `E` from the parent scale and normal velocity,

\[
E=\mathcal E_+(a,\dot a),
\]

we obtain

\[
\boxed{
 b
 =B_\Delta\!\left(a,\mathcal E_+(a,\dot a)\right).
}
\]

Equivalently, on a canonical regular patch,

\[
\boxed{b=B_\Delta(a,p_a)}.
\]

Status: `PROVED_HERE` as an on-shell reconstruction.

This is precisely the genuine `K/p` dependence that the reciprocal ansatz failed to provide.

No second local canonical pair is introduced: `b` is a function of the same parent state plus the fixed global boundary label `Delta`.

Status: `PROVED_HERE` for local DOF counting.

---

## 7. Differential of the cross-phase readout

Differentiate at fixed `E`:

\[
\frac{1}{F_-(b;E)}\,db
=\frac{1}{F_+(a;E)}\,da.
\]

Hence

\[
\boxed{
\left.\frac{\partial B_\Delta}{\partial a}\right|_E
=\frac{F_-(B_\Delta;E)}{F_+(a;E)}.
}
\]

Status: `PROVED_HERE`.

The `E` derivative is

\[
\boxed{
\left.\frac{\partial B_\Delta}{\partial E}\right|_a
=F_-(b;E)
\left[
\partial_E\Theta_+(a;E)
-\partial_E\Theta_-(b;E)
\right].
}
\]

Thus the phase-space derivative contains

\[
\boxed{
\frac{\partial b}{\partial p_a}
=\frac{\partial B_\Delta}{\partial E}
\frac{\partial\mathcal E_+}{\partial p_a},
}
\]

which is generically nonzero.

Status: `PROVED_HERE` away from degeneracies.

So the required `K` dependence is not an ad hoc correction: it is forced naturally by eliminating the common conserved energy between the two published first integrals after fixing the relative phase.

---

## 8. Cross maps, not a same-space involution

Define the forward synchronized map by

\[
\boxed{
\mathscr J_{+-}^{\Delta}:
\Theta_-(b;E)=\Theta_+(a;E)+\Delta.
}
\]

The inverse relation is

\[
\boxed{
\mathscr J_{-+}^{-\Delta}:
\Theta_+(a;E)=\Theta_-(b;E)-\Delta.
}
\]

Therefore

\[
\boxed{
\mathscr J_{-+}^{-\Delta}\circ
\mathscr J_{+-}^{\Delta}=I
}
\]

on the synchronized solution patch.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

No condition that one single map square to the identity is required.

This is exactly the finite-dimensional structural pattern already found for the hard scattering construction:

\[
\mathscr J_{+-}=W_{out}R_0W_{in}^{-1},
\qquad
\mathscr J_{-+}=W_{in}R_0W_{out}^{-1}.
\]

The analogy is structural, not an identity of operators.

Status: `PROVED_HERE` as a structural comparison.

---

## 9. Local anti-symplectic lift is not the minisuperspace obstruction

Let

\[
Q(q,p)
\]

be the logarithmic version of the synchronized configuration readout `b=B_\Delta(a,p_a)`.

A local momentum output `P(q,p)` is anti-symplectic iff

\[
\boxed{
Q_qP_p-Q_pP_q=-1.
}
\]

This is a first-order linear PDE for `P`. Wherever

\[
dQ\neq0,
\]

it has local solutions by the method of characteristics / local Darboux theory.

Status: `KNOWN_THEOREM` / `PROVED_HERE` application.

Hence anti-symplecticity by itself does not kill the synchronized one-pair FLRW reconstruction.

The unresolved tests are instead:

1. off-shell Diff/scalar-constraint completion;
2. Legendre/symplectic reaction once the metric genuinely depends on `K`;
3. uniqueness/naturality of `Delta` as a boundary prescription;
4. extension through turning points where `F_\pm=0`;
5. consistency across dust-radiation era transitions;
6. compatibility with the hard Moller/BMS boundary structure.

---

## 10. Reciprocal Milne branch reclassified

The algebraic reciprocal rule

\[
ab=A_*^2
\]

remains a mathematically exact Milne/conformal vacuum involution.

But it is not the generic synchronized invariant graph of the published Janus dust flow: if it were, one would need along the flow

\[
\boxed{
F_-\!\left(A_*^2/a;E\right)
=-\frac{A_*^2}{a^2}F_+(a;E)
}
\]

for all `a` in the patch, which is precisely the dust scaling condition already shown to fail for the beta4 reciprocal completion.

Status: exact published-dust equivalence `REFUTED`.

Therefore the reciprocal Milne construction should be retained as a **vacuum/global conformal side branch**, not imposed as the universal cosmological metric relation.

---

## 11. New architecture implication

The homogeneous evidence now converges with the hard-sector evidence:

\[
\boxed{
\text{ONE gravitational phase space}
+\text{TWO cross-boundary readouts}
+\text{boundary/synchronization selection}
}
\]

rather than

\[
\boxed{
\text{ONE same-slice algebraic involution}.
}
\]

The global homogeneous analogue of the Moller architecture is the cross-phase deck

\[
\boxed{
\mathscr J_{+-}^{\Delta},
\qquad
\mathscr J_{-+}^{-\Delta}.
}
\]

Status: construction `PROVED_HERE` on monotone FLRW solution patches; promotion to a full Born-Janus theory remains `CONJECTURE`.

---

## 12. Next decisive test

Do **not** spend further effort on universal reciprocal `q,K` ansatze.

Next:

1. choose the published dust monotone branch and construct `B_\Delta(a,E)` explicitly (analytically if possible, otherwise as a controlled implicit function);
2. derive the induced canonical/anti-symplectic momentum map;
3. insert the resulting `K`-dependent metric readout into the one-parent reduced action and perform the full Legendre transform;
4. test whether the scalar Hamiltonian remains first-class / whether the already known mixed-KG Legendre obstruction reappears in homogeneous form;
5. repeat for radiation and test whether a single boundary rule for `Delta` gives a continuous era transition.

A failure at step 3-4 would be a clean homogeneous no-go for time-local cross-phase readouts and would leave the intrinsically history/two-boundary Moller realization as the only surviving minimal route.
