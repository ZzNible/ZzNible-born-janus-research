# Derivation log

Ce fichier consigne les équations structurantes. Pour les détails historiques, voir les fichiers de `research/derivations/`.

## D-001 — Inverse soldering

Sur `E=L_+⊕L_-`, avec pairing `s` :

\[
\eta_s=\begin{pmatrix}0&s\\s^T&0\end{pmatrix},
\qquad
\mathcal H=\mathrm{diag}(g_+,g_-).
\]

La compatibilité `H η_s^{-1} H=η_s` donne

\[
g_-=s^Tg_+^{-1}s.
\]

Avec `A=g_+^{-1}s` :

\[
g_-=A^Tg_+A,
\qquad
J=\sqrt{|g_-|/|g_+|}=|\det A|.
\]

À `s` fixe :

\[
\delta g_-=-A^T\delta g_+A.
\]

## D-002 — Dynamic soldering

\[
\delta g_-=-A^T\delta g_+A+(\delta s)^TA+A^T\delta s.
\]

Le terme `δs` est requis génériquement au-delà du 1PM si `s` est une reconstruction équivariante.

## D-003 — Bianchi transport

Pour `C^λ_{μν}=Γ^λ_{μν}[g_-]-Γ^λ_{μν}[g_+]` :

\[
\bar\nabla_\mu X^\mu{}_\nu
=\nabla_\mu X^\mu{}_\nu+C^\mu{}_{\mu\lambda}X^\lambda{}_\nu-C^\lambda{}_{\mu\nu}X^\mu{}_\lambda.
\]

Avec `C^μ_{μλ}=∂_λ ln J` :

\[
\nabla_\mu(JX^\mu{}_\nu)
=J[\bar\nabla_\mu X^\mu{}_\nu+C^\lambda{}_{\mu\nu}X^\mu{}_\lambda].
\]

## D-004 — Exponential midpoint

\[
g_+=g_0e^X,\qquad g_-=g_0e^{-X}.
\]

Au 2PM :

\[
X=\epsilon H+O(\epsilon^3),\qquad g_0=\bar g+\epsilon^2S_2+\cdots,
\]

\[
g_\pm=\bar g\pm\epsilon\bar gH+\epsilon^2(S_2+\tfrac12\bar gH^2)+\cdots,
\]

et si le common coefficient est `k2` :

\[
S_2=k_2-\tfrac12\bar gH^2.
\]

## D-005 — Jacobien exact des exponentielles

\[
Dg_+[\delta z]=Dg_0[\delta z]e^X+g_0\int_0^1e^{(1-u)X}DX[\delta z]e^{uX}du,
\]

\[
Dg_-[\delta z]=Dg_0[\delta z]e^{-X}-g_0\int_0^1e^{-(1-u)X}DX[\delta z]e^{-uX}du.
\]

Le source matière parent est la somme des adjoints de ces Jacobiennes appliquées aux stress tensors.

## D-006 — ADM 2PM

\[
\gamma_{ij}=\delta_{ij}+\epsilon q^{TT}_{ij}+\epsilon^2c_{ij},
\qquad
K_{ij}=\epsilon p^{TT}_{ij}+\epsilon^2\ell_{ij}.
\]

Les contraintes fixent les pièces scalar/longitudinal, mais l'évolution force aussi une réponse TT quadratique. Le choix à un seul graviton interdit seulement une solution homogène TT indépendante.

## D-007 — Fixed antipode obstruction

Si `H=H2+H3+…` et `I(z)=-z` commute avec le flow, alors `H(-z)=H(z)+const`; les termes impairs disparaissent. Comme GR a `H3≠0`, le fixed antipode exact est incompatible.

Transport possible :

\[
\Theta_t=\Phi_t\Theta_0\Phi_{-t}.
\]

## D-008 — Kerr graduation

`J=Ma` et la règle JSG `(M,J)→(-M,J)` implique

\[
(M,a)\to(-M,-a).
\]

Dans le tetrad principal :

\[
\Psi_2=-\frac{M}{(r-ia\cos\theta)^3},
\qquad
\Psi_2^-=-\overline{\Psi_2^+}
\]

lorsque les deux asymptotiques sont repliés sur un même rayon positif.

## D-009 — Bondi backreaction

Pour `Q_r=H^{-1}∂_rH` :

\[
∂_r\beta=\frac r{16}\mathrm{Tr}(Q_r^2).
\]

Sous `H→H^{-1}`, le carré de trace est invariant, donc avec la même condition asymptotique :

\[
\beta[H^{-1}]=\beta[H].
\]

## D-010 — Toy matière chain-rule

\[
S=S_G[z]+S_m^+[g_+[z],\phi_+]+S_m^-[g_-[z],\phi_-],
\]

\[
\delta S_m\sim (Dg_+)^\dagger T_++(Dg_-)^\dagger T_-.
\]

Autour de Minkowski `g_±=η±κh+…` :

\[
\mathcal Eh=8\pi G(T_+-T_-).
\]

## D-011 — Réduction Dirac

\[
\Omega_D=\tfrac12(\Omega_+-\Omega_-),
\qquad
\mathcal J^*\Omega_-=-\Omega_+.
\]

Pour `C^A=y^A-\mathcal J^A(x)` :

\[
\Delta=2[D\mathcal J\Pi_+D\mathcal J^T-\Pi_-]=-4\Pi_-.
\]

Le Hamiltonien réduit est

\[
H_{red}=H_G[x]+H_+[x,\psi_+]+H_-[\mathcal J(x),\psi_-].
\]

## D-012 — Jauge diagonale

Équivariance :

\[
D\mathcal J_z R_\xi^+(z)=R_{\alpha(\xi)}^-(\mathcal Jz).
\]

Gauss/Lorentz diagonal et Diff spatiales survivent après réduction.

## D-013 — Comptage avant scalar constraint

Deux copies Ashtekar–Barbero : `36` dimensions de phase. Conjugaison `18` second-class ⇒ `18`. Gauss (3) + Diff spatiales (3), first-class ⇒ retrait de `12`, reste `6`. Une unique scalar constraint first-class donnerait `4`, soit 2 DOF gravitationnels.

## D-014 — HDA algebroid pullback

Pour le map état-dépendant des paramètres de déformation

\[
\Phi_{\sigma,z}:u\mapsto u_\sigma,
\]

la compatibilité correcte est

\[
\Phi_\sigma([u,v]_P)
=[\Phi_\sigma u,\Phi_\sigma v]_\sigma
+(R_u\Phi_\sigma)v-(R_v\Phi_\sigma)u.
\]

Les termes supplémentaires sont ceux perdus dans un test frozen-coefficient.

## D-015 — Multiplicateur common hyperbolique

Pour

\[
S_{rec}=\int\lambda(\mathcal E k-J_2[h,h]),
\]

variation en `λ` :

\[
\mathcal E k=J_2,
\]

variation en `k` :

\[
\mathcal E\lambda=0.
\]

Dans le TT, après intégration par parties :

\[
L_{kin}\sim-\dot\lambda^{TT}\dot k^{TT}.
\]

Avec `u=(k+λ)/sqrt2`, `v=(k-λ)/sqrt2` :

\[
\int\lambda\mathcal Ek
=\frac12\int u\mathcal Eu-\frac12\int v\mathcal Ev.
\]

Donc la reconstruction locale par multiplicateur réintroduit des modes spin-2 supplémentaires et une direction de mauvais signe.

## D-016 — Graphe invariant et équation homologique

Pour

\[
\dot z=Az+O(z^2),
\qquad
\dot w=Bw+S_2(z,z)+\cdots,
\]

chercher

\[
w=F_2(z,z)+O(z^3)
\]

impose

\[
\boxed{
F_2(Az,z)+F_2(z,Az)-BF_2(z,z)=S_2(z,z).
}
\]

En Fourier, le dénominateur critique est

\[
\Phi=\sigma_1\omega_1+\sigma_2\omega_2-\sigma\omega_K.
\]

## D-017 — Résonances réelles 3-ondes

Pour `p=|k1|`, `q=|k2|`, `c=cosθ` :

mêmes signes de fréquence :

\[
D=(p+q)^2-|\mathbf k_1+\mathbf k_2|^2=2pq(1-c),
\]

signes opposés :

\[
D=(p-q)^2-|\mathbf k_1+\mathbf k_2|^2=-2pq(1+c).
\]

Donc les résonances réelles non nulles imposent `c=+1` ou `c=-1` : les trois null momenta sont collinéaires.

Le calcul direct du cross-term `G^(2)[h1,h2]`, avec polarizations `+` et `×` indépendantes, donne après projection TT un facteur commun

\[
\boxed{1-c^2}.
\]

Donc

\[
\boxed{S_2^{TT}|_{\rm real\ nonzero\ resonance}=0.}
\]

Le quotient par le wave denominator a une limite collinéaire finie.

## D-018 — No-go finite-jet local via vertex cubique

Supposons un opérateur bilinéaire différentiel local fini `F2` tel que

\[
G^{(1)}[F_2(h,h)]+G^{(2)}[h,h]
\]

soit pure gauge/constraint pour tout `h` libre. Polariser en `h1,h2`, contracter avec un troisième graviton libre `h3` et utiliser l'auto-adjonction formelle de `G^(1)` donne

\[
\langle h_3,G^{(2)}(h_1,h_2)\rangle=0.
\]

Une identité finite-jet locale se complexifie analytiquement. Mais Einstein possède l'amplitude complexe non nulle

\[
\mathcal M_3(1^-,2^-,3^+)
=\kappa\frac{\langle12\rangle^6}{\langle23\rangle^2\langle31\rangle^2}.
\]

Contradiction. Donc aucun `F2` bilinéaire finite-jet local ne reconstruit le common TT générique.

## D-019 — Route pseudodifférentielle et zero mode

Pour les modes non résonants, et après annulation amovible sur les résonances réelles non nulles :

\[
\boxed{
F_2^{TT}(k_1,k_2)=-\frac{S_2^{TT}(k_1,k_2)}{D(k_1,k_2)}.
}
\]

Ce noyau est génériquement pseudodifférentiel/nonlocal sur tranche. Le corner `K=0`, issu d'un mode et de son conjugué, est séparé : projecteur TT standard dégénéré, backreaction DC/charges/memory.
