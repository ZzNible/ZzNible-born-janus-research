# Shift-in-readout Diff no-go in the exact 1+1 toy

Date: 2026-08-27

## 1. Purpose

The previous exact 1+1 Legendre toy found that the normal-normal bracket of a shared normal-velocity readout closes on

\[
\mathcal D_* = \mathcal D_0+\lambda\Theta q',
\]

whereas the geometric shift constraint of the covariant normal-velocity model is

\[
\mathcal D_0=pq'+\pi_+\phi_+'+\pi_-\phi_-'.
\]

A formal modification

\[
Q_\pm^{(c)}=\pm q+\lambda\left(u+c\frac{\beta}{N}q'\right)
\]

made the shift variation produce

\[
\mathcal D_c=\mathcal D_0+c\lambda\Theta q'
\]

and the NN bracket alone selected `c=1`.

This note tests whether that apparent repair is compatible with the required **single parent spatial Diff symmetry**.

## 2. ADM spatial-diffeomorphism transformations

Let `xi(t,x)` generate an infinitesimal time-dependent spatial diffeomorphism. For a scalar parent field `q`, lapse `N`, and shift `beta`, use

\[
\delta_\xi q=\xi q',
\qquad
\delta_\xi N=\xi N',
\]

\[
\delta_\xi\beta=\dot\xi+\xi\beta'-\beta\xi'.
\]

Status: `KNOWN_THEOREM` (1+1 specialization of the ADM transformation law).

Define the normal velocity

\[
u:=\frac{\dot q-\beta q'}{N}.
\]

Direct substitution gives

\[
\boxed{\delta_\xi u=\xi u'.}
\]

Thus `u` is a spatial scalar, as expected for the normal derivative of a scalar.

Status: `PROVED_HERE`.

Now define

\[
w:=\frac{\beta q'}{N}.
\]

A direct calculation gives

\[
\boxed{
\delta_\xi w
=\xi w'+\frac{\dot\xi}{N}q'.
}
\]

Status: `PROVED_HERE`.

Therefore `w` is not a spatial scalar: it contains an inhomogeneous `dot xi` term.

## 3. Covariance condition on the readout family

For

\[
Q_\pm^{(c)}=\pm q+\lambda(u+c w),
\]

one obtains

\[
\boxed{
\delta_\xi Q_\pm^{(c)}
=\xi\,(Q_\pm^{(c)})'
+c\lambda\frac{\dot\xi}{N}q'.
}
\]

Hence a physical readout that is required to transform as a spatial scalar under the one parent Diff group must satisfy, for generic `q'`, arbitrary time-dependent `xi`, and `lambda != 0`,

\[
\boxed{c=0.}
\]

Status: `PROVED_HERE`.

## 4. Conflict with the NN bracket

The exact Legendre calculation in the preceding note gives

\[
\{C[N],C[M]\}
=D_0[NM'-MN']
+\lambda\int (NM'-MN')\Theta q'.
\]

For the `c` family, the shift variation gives

\[
D_c[v]
=D_0[v]
+c\lambda\int v\Theta q'.
\]

Thus

\[
\boxed{
\{C[N],C[M]\}-D_c[NM'-MN']
=(1-c)\lambda\int (NM'-MN')\Theta q'.
}
\]

For generic independent matter and inhomogeneous parent data, NN closure therefore requires

\[
\boxed{c=1.}
\]

Status: `PROVED_HERE`.

Combining the two necessary conditions gives

\[
\boxed{
\text{spatial Diff covariance: }c=0,
\qquad
\text{NN closure: }c=1.
}
\]

No value of `c` satisfies both for generic data.

Therefore the minimal attempt to repair the normal-velocity scalar bracket by inserting the parent shift directly into the **physical readout** is refuted.

Status: `REFUTED` for the family `Q_±^(c)` under the assumptions above.

## 5. Explicit NV interpretation

The conflict is the NV obstruction in disguise. For `c=1`, the readout carries the inhomogeneous transformation

\[
\delta_\xi Q_\pm^{(1)}-\mathcal L_\xi Q_\pm^{(1)}
=\lambda\frac{\dot\xi}{N}q'.
\]

Thus the `c=1` object cannot be the spatial component of a Diff-equivariant physical metric readout under the standard diagonal parent spatial Diff action.

Status: `PROVED_HERE`.

This is stronger and cleaner than merely observing that `Q_±^(1)=±q+lambda dot q/N` is coordinate dependent.

## 6. Methodological correction

The previous note said that scalar closure demanded a correlated shift/descriptor correction. The correct sharper statement is:

\[
\boxed{
\text{a correlated shift/descriptor correction is required,}
\text{ but it must not be implemented by putting the shift into the physical readout.}
}
\]

Status: `PROVED_HERE` within the toy.

The correction must instead live in the **descriptor/embedding map** (or an equivalent gauge-covariant connection on readout space) while the physical readout itself remains Diff-equivariant.

This is precisely the architectural role already assigned in Born-Janus to the state-dependent normal/frame pull-over

\[
\Phi_-(N,v)=\left(N,\;v+N C^{ij}\partial_j\widetilde T\right),
\]

rather than to a coordinate-shift term inside `g_-` itself.

The statement that the existing Born-Janus pull-over is sufficient in full Cartan/Holst theory remains `CONJECTURE`.

## 7. Minimal no-go statement

Under the assumptions:

1. one diagonal parent spatial Diff group;
2. a physical readout must transform tensorially under that Diff group;
3. the shared momentum dependence enters through the normal derivative `u`;
4. the only attempted NN repair is the local one-parameter insertion `c beta q'/N` into the physical readout;

there is no value of `c` for which both spatial Diff covariance and the exact NN bracket hold for generic inhomogeneous matter.

Status: `REFUTED` for this minimal repair class.

## 8. Next target

Keep the physical readout covariant (`c=0`) and place the correction exclusively in a state-dependent **branch descriptor map**. The next controlled toy should therefore use

\[
Q_\pm=\pm q+\lambda u
\]

but allow the two matter branches to receive different effective shifts under a parent normal descriptor,

\[
(N,\beta)\mapsto(N_\sigma,\beta_\sigma)
\]

with no new canonical pair. Compute the full state-dependent algebroid reaction terms and test NN, NV and VV together.

A failure there would be directly relevant to the current Cartan/Holst frontier; a success would provide a genuine mechanism rather than a coordinate-dependent patch.
