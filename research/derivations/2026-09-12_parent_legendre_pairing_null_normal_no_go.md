# Parent Legendre pairing is null on the scalar selector directions

**Date:** 2026-09-12

## Executive result

OQ-060 asks whether the one-Holst plus two-matter parent action can itself provide an independently fixed Born pairing before the nonlinear scalar readout is chosen. In the already-derived hard scalar dust+radiation benchmark, the answer is negative for the most direct construction: the principal Legendre/kinetic pairing is degenerate precisely on the lapse/shift/constraint-normal directions in which the unknown common second readout jet acts.

The scalar readout parameter `mu` enters the unreduced quadratic action only through the algebraic scalar metric block. The raw matter velocity block and the one-Holst physical gravitational kinetic block do not acquire a new `mu`-dependent propagating direction. Therefore a pairing built only from the principal velocity Hessian cannot see the scalar selector modulus.

If one instead uses the full algebraic auxiliary Hessian as the missing metric on those directions, that Hessian already contains `mu`; using it to select `mu` is not upstream-independent and falls under the transport/readout-dependence predictivity rule unless an additional fixed comparison structure is supplied.

Status: `PROVED_HERE` in the documented hard/subcurvature scalar benchmark and in the general regular multiplier lemma below.
## 1. General multiplier lemma

Consider a regular first-order constrained Lagrangian on variables split as

\[
y=(x^A,a^r),
\]

where `x` are dynamical variables and `a` are Lagrange-multiplier/algebraic directions. Suppose

\[
L=L(x,\dot x,a)
\]

contains no `dot a`. Its principal Legendre Hessian is

\[
K_{IJ}=\frac{\partial^2L}{\partial\dot y^I\partial\dot y^J}
=\begin{pmatrix}K_{AB}&0\\0&0\end{pmatrix}.
\]

Hence every pure multiplier tangent `n=(0,n^r)` obeys

\[
\boxed{K(n,\cdot)=0.}
\]

Status: `PROVED_HERE` by direct differentiation.

Consequently a normal/orthogonal splitting defined only from `K` is impossible on any subspace containing a nonzero multiplier direction: `K` is degenerate there and `n` lies in the radical.

Status: `PROVED_HERE`.
## 2. Specialization to the documented dust+radiation scalar block

In the stored scalar benchmark the active dust action before auxiliary elimination is

\[
L_{d,D}/M_P^2=
\frac{Y}{2}[u_m^2-\Lambda q_m^2+2\delta_m u_m]
-\sqrt2Y\alpha(u_m+\delta_m)
-\sqrt2Y\Lambda\beta q_m
+L_{d,aux}^{(\mu)}.
\]

The note explicitly established that the common metric Hessian parameter `mu` contributes only to the **algebraic scalar metric block** through the background stress. In particular the lapse/shift matrix is

\[
M_{mr}^{(\mu)}=
\begin{pmatrix}
(15-12\mu)B-3X+2Y(1-2\mu) & X\Lambda\\
X\Lambda & \Lambda[X+(2\mu-3)B+(\mu-1)Y]
\end{pmatrix}.
\]

Thus the scalar selector parameter changes the auxiliary lapse/shift normal geometry, while `alpha`, `beta`, and the dust density multiplier remain non-propagating algebraic variables.

Status: `PROVED_HERE` by the previously derived quadratic action and matrix.
## 3. The canonical symplectic form does not repair this by itself

In canonical language, the multiplier variables acquire primary momenta constrained to zero. On the primary constraint surface, the pullback of the canonical symplectic form has the multiplier directions in its kernel until the corresponding gauge/second-class reduction is performed.

Therefore the parent symplectic form alone also does not supply a nondegenerate metric normal on the lapse/shift selector directions. A compatible complex/para-complex structure can define a Born pairing only after an additional choice of horizontal/constraint complement has been made.

Status: `KNOWN_THEOREM` for constrained Hamiltonian systems; application to this parent scalar block `PROVED_HERE`.

This is consistent with the earlier reference-leaf result: a Singer--DeWitt/mechanical connection may be selected by a pre-specified field-space supermetric, but the gauge foliation and symplectic form do not uniquely choose that supermetric.

Status: `PROVED_HERE` as a consistency relation between stored results.

## 4. Why the full auxiliary Hessian is not an independent selector

One can make the multiplier block nondegenerate by using the algebraic Hessian

\[
M_{aux}^{(\mu)}=\frac{\partial^2L}{\partial a^r\partial a^s}.
\]

For the healthy scalar family this matrix is invertible for `mu>3/2`. But it is explicitly a function of `mu`.

If one defines the ambient normal metric from `M_{aux}^{(\mu)}` and then asks that the `mu`-readout be normal with respect to that same metric, the comparison structure is downstream of the unknown readout. Such a construction is not an independent selector.

\[
\boxed{
\texttt{REFUTED: the readout-dependent auxiliary Hessian, by itself, is an upstream physical selector of }\mu.
}
\]

This does not forbid using an auxiliary Hessian in a test against an independently fixed parent/boundary pairing. It forbids counting its self-consistency alone as a prediction.

Status: `PROVED_HERE` / predictivity scope consequence of the explicit `M_{aux}^{(mu)}` dependence.
## 5. Reduced intrinsic pairing cannot determine an extrinsic readout normal

After complete Dirac reduction, the physical symplectic form and any compatible reduced Born metric live only on the physical tangent bundle. The lapse/shift/constraint-normal directions have been quotiented/eliminated.

Therefore an intrinsic reduced pairing can control the tangent geometry and scattering polarization, but it cannot by itself define the off-surface second fundamental form of the physical readout embedding. Supplying that normal requires either an ambient metric/connection or a boundary/global extension rule.

Status: `KNOWN_THEOREM` as the intrinsic-versus-extrinsic distinction; application to the Born--Janus readout selector `PROVED_HERE`.

This explains why the hard-TT Moller metric successfully selects tangential/radiative geometry but does not, by itself, determine the constrained scalar normal response.

## 6. Precise no-go and minimal escape

Under the following assumptions:

1. one standard first-order Holst gravitational kinetic sector;
2. ordinary own-sheet minimally coupled dust/radiation matter;
3. lapse, shift and scalar constraint-normal localizers carry no independent velocities;
4. the selector pairing is required to be derived solely from the parent principal Legendre/symplectic structure before choosing the nonlinear readout;
5. no extra boundary/field-space metric/polarization datum is supplied;

the parent action does **not** furnish a nondegenerate ambient pairing on the scalar readout-normal directions and therefore cannot uniquely select the common scalar second jet.

\[
\boxed{
\texttt{PROVED_HERE: action-principal kinetic geometry alone does not solve OQ-060.}
}

The minimal hypothesis that must be added is not a new propagating field. It is one independently fixed zero-new-DOF piece of geometric data, for example:

- a field-space supermetric defining a Singer--DeWitt/FP-compatible normal connection;
- an independently fixed source-target extremality functional with nondegenerate normal Hessian;
- or independently fixed in/out graded boundary polarizations.

Status: `PROVED_HERE` as the minimal logical escape class; physical realization `OPEN`.
