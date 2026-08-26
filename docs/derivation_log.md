# Derivation log

Ce fichier consigne les equations structurantes. Pour les détails historiques, voir les fichiers de `research/derivations/`.

## D-001 — Inverse soldering

\[
\eta_s=\begin{pmatrix}0&s\\s^T&0\end{pmatrix},\qquad
\mathcal H=\mathrm{diag}(g_+,g_-),
\]

\[
\mathcal H\eta_s^{-1}\mathcal H=\eta_s
\Rightarrow
\boxed{g_-=s^Tg_+^{-1}s}.
\]

Avec `A=g_+^{-1}s` :

\[
g_-=A^Tg_+A,\qquad J=\sqrt{|g_-|/|g_+|}=|\det A|.
\]

A `s` fixe :

\[
\delta g_-=-A^T\delta g_+A.
\]

## D-002 — Dynamic soldering

\[
\delta g_-=-A^T\delta g_+A+(\delta s)^TA+A^T\delta s.
\]

## D-003 — Bianchi transport

Pour `C^lambda_{mu nu}=Gamma[g_-]-Gamma[g_+]` :

\[
\bar\nabla_\mu X^\mu{}_\nu
=\nabla_\mu X^\mu{}_\nu+C^\mu{}_{\mu\lambda}X^\lambda{}_\nu-C^\lambda{}_{\mu\nu}X^\mu{}_\lambda.
\]

## D-004 — Exponential midpoint

\[
g_+=g_0e^X,\qquad g_-=g_0e^{-X}.
\]

Au 2PM :

\[
g_\pm=\bar g\pm\epsilon\bar gH+\epsilon^2(S_2+\tfrac12\bar gH^2)+\cdots.
\]

## D-005 — Jacobien exact des exponentielles

\[
Dg_+[\delta z]=Dg_0[\delta z]e^X+g_0\int_0^1e^{(1-u)X}DX[\delta z]e^{uX}du,
\]

\[
Dg_-[\delta z]=Dg_0[\delta z]e^{-X}-g_0\int_0^1e^{-(1-u)X}DX[\delta z]e^{-uX}du.
\]

## D-006 — ADM 2PM

\[
\gamma_{ij}=\delta_{ij}+\epsilon q^{TT}_{ij}+\epsilon^2c_{ij},
\qquad
K_{ij}=\epsilon p^{TT}_{ij}+\epsilon^2\ell_{ij}.
\]

Les contraintes fixent scalar/longitudinal ; l'evolution peut forcer un TT common sans nouvelle donnée homogène indépendante.

## D-007 — Fixed antipode obstruction

Si `H=H2+H3+...` et `I(z)=-z` commute avec le flow, alors `H(-z)=H(z)+const`; les termes impairs disparaissent. Comme GR a `H3 != 0`, le fixed antipode exact est incompatible.

## D-008 — Kerr graduation

\[
(M,J)\to(-M,J)
\quad\Leftrightarrow\quad
(M,a)\to(-M,-a).
\]

## D-009 — Bondi backreaction

\[
\partial_r\beta=\frac r{16}\mathrm{Tr}(Q_r^2),
\]

et sous `H->H^{-1}` le carré de trace est invariant.

## D-010 — Toy matière chain-rule

\[
S=S_G[z]+S_m^+[g_+[z],\phi_+]+S_m^-[g_-[z],\phi_-],
\]

\[
\delta S_m\sim(Dg_+)^\dagger T_++(Dg_-)^\dagger T_-.
\]

Au 1PM odd :

\[
\mathcal Eh=8\pi G(T_+-T_-).
\]

## D-011 — Réduction Dirac

Deux copies auxiliaires liées par contraintes second-class peuvent réduire à un seul phase space et produire la chain rule.

## D-012 — Jauge diagonale

Sous equivariance, Gauss/Lorentz diagonal et Diff spatiales préservent le graphe de reconstruction.

## D-013 — Comptage avant scalar constraint

Après réduction second-class + Gauss + Diff spatiales, une unique scalar constraint first-class donnerait 2 DOF gravitationnels.

## D-014 — HDA algebroid pullback

\[
\boxed{
\Phi_\sigma([u,v]_P)
=[\Phi_\sigma u,\Phi_\sigma v]_\sigma
+(R_u\Phi_\sigma)v-(R_v\Phi_\sigma)u.
}
\]

## D-015 — Multiplicateur common hyperbolique

Un multiplicateur local pour imposer une equation hyperbolique common crée un mode adjoint et une paire spin-2 supplémentaire de mauvais signe.

## D-016 — Graphe invariant et équation homologique

\[
F_2(Az,z)+F_2(z,Az)-BF_2(z,z)=S_2(z,z).
\]

## D-017 — Résonances réelles 3-ondes

Les résonances massless réelles non nulles sont collinéaires et le cross-source TT porte un facteur

\[
\boxed{1-c^2},
\]

donc

\[
S_2^{TT}|_{res}=0.
\]

## D-018 — No-go finite-jet local via vertex cubique

Une identité bilinéaire finite-jet locale annulant le common TT tuerait l'amplitude complexe Einstein `M3(--+)`, contradiction.

## D-019 — Route pseudodifférentielle et zero mode

\[
\boxed{F_2^{TT}=-S_2^{TT}/D}
\]

hors zero mode. Le corner `K=0` porte charges/memory/backreaction DC.

## D-020 — Second-order gauge completion

Avec

\[
C=\bar g+\epsilon c_1+\frac{\epsilon^2}{2}c_2+\cdots,
\quad
R=\epsilon r_1+\frac{\epsilon^2}{2}r_2+\cdots,
\]

\[
r_1'=r_1,\qquad r_2'=r_2+2\mathcal L_{\xi_1}r_1.
\]

Pour un gauge dressing `X[z]` :

\[
C=e^{\mathcal L_X}\hat C,\qquad R=e^{\mathcal L_X}\hat R.
\]

## D-021 — York clock benchmark

Pour modes spatiaux non nuls :

\[
\tau_Y=-\frac12\Delta^{-1}\pi,
\qquad
X_i=\Delta^{-1}(\partial^jh_{ij}-\tfrac12\partial_i h).
\]

Autour de Minkowski :

\[
\delta_N\tau_Y=N,\qquad \delta_vX_i=v_i.
\]

Dans le TT time-symmetric benchmark, le terme d'état-dépendance du shift corrige exactement le mismatch frozen HDA.

## D-022 — Pure gauge co-dressing

Si

\[
g=F_X^*\hat g,\qquad \psi=F_X^*\hat\psi,
\]

alors

\[
S_m[F_X^*\hat g,F_X^*\hat\psi]=S_m[\hat g,\hat\psi].
\]

Infinitesimalement :

\[
\frac12\langle\Pi,\mathcal L_\xi g\rangle
+\langle E_\psi,\mathcal L_\xi\psi\rangle
=\text{boundary}.
\]

La partie pure-frame de la reconstruction est donc Noether-triviale.

## D-023 — Internal minus Diff no-go

\[
[-\mathcal L_\xi,-\mathcal L_\eta]
=\mathcal L_{[\xi,\eta]}
\neq-\mathcal L_{[\xi,\eta]}.
\]

Donc `xi -> -xi` n'est pas une représentation de Diff.

## D-024 — Deck pushforward

Pour un deck diffeomorphism `tau` :

\[
\boxed{\tau_*[\xi,\eta]=[\tau_*\xi,\tau_*\eta].}
\]

La matière minus peut donc transformer avec `L_{tau_*xi}` sous la même Diff parentale.

## D-025 — Geometric pull-over

Définir

\[
\rho_{\sigma,z}(N,N^i)=Nn_\sigma+N^ie_i^{(\sigma)}.
\]

Alors

\[
\boxed{\Phi_{-,z}=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.}
\]

Si `X=tau_*rho_+(u)`, alors

\[
N_-=-g_-(X,n_-),
\qquad
N_-^i=q_-^{ij}g_-(X,e_j^-).
\]

Le HDA morphism suit de la préservation du Lie bracket par `tau_*` et de la dépendance d'état des normales.

## D-026 — Associated deck + fiber bundle

Avec un two-fold cover `pi: Mtilde -> M` et fiber exchange `S`, le readout bundle minimal est

\[
\boxed{\mathcal E_{met}=\widetilde M\times_{Z_2}(\mathrm{Met}\times\mathrm{Met}).}
\]

Une section equivariant satisfait

\[
\widetilde{\mathbb G}(\tau x)=S\widetilde{\mathbb G}(x).
\]

Le même `z` paramètre les deux outputs ; aucune seconde variation `delta z_-` n'existe.

## D-027 — Pure deck insuffisant

Si `g_-=tau^*g_+` sans fiber twist, les deux métriques sont isométriques. Le deck seul ne produit donc pas deux readouts Janus localement distincts.

## D-028 — Folded linear source

Sur le reduced physical tangent :

\[
D(\tau^*\hat g_-)_{0}=L\circ J_1,
\qquad J_1=I-2P_-.
\]

Ainsi

\[
\boxed{\mathcal J_z^{(1)}=\frac12L^\dagger(\Pi_++J_1^\dagger\tau^*\Pi_-).}
\]

Sur un bloc odd :

\[
\mathcal J_z^{(1)}\propto \Pi_+-\tau^*\Pi_-.
\]

## D-029 — Asymptotic PT grading

Pour

\[
\tau_{PT}:x^\mu\to-x^\mu,
\]

\[
\boxed{\tau_*P_\mu=-P_\mu,}
\qquad
\boxed{\tau_*J_{\mu\nu}=+J_{\mu\nu}.}
\]

Cela reproduit la graduation JSG des générateurs.

## D-030 — Kerr under deck/JSG

\[
\boxed{(M,a)\to(-M,-a)}
\]

et donc `J=Ma -> J`. En variables analytiques `(M,a)`, un monôme `M^m a^n` prend le caractère `(-1)^{m+n}`.

## D-031 — Retarded variational adjoint

Si

\[
F[q](t)=\int_{-\infty}^tK(t,s)q(s)ds,
\]

alors

\[
\frac{\delta}{\delta q(s)}\int J(t)F[q](t)dt
=\int_s^\infty J(t)K(t,s)dt.
\]

Un readout retarded génère donc un adjoint advanced dans une action ordinaire.

## D-032 — Physical K-dependence and symplectic correction

Pour un physical readout `g_sigma(q,K)` dans une action time-local :

\[
\boxed{P^{ij}=\pi_G^{ij}+\mathcal A_+^{ij}+\mathcal A_-^{ij}.}
\]

En variables géométriques :

\[
\boxed{\Omega_{mix}=\delta\int(\mathcal A_+^{ij}+\mathcal A_-^{ij})\delta q_{ij}.}
\]

Après canonicalisation, `pi_G=P-A_+-A_-` force des cross-terms gravitationnels mais n'ajoute aucun nouveau spin-2.

## D-033 — 2PM DOF under deck/fiber

Sur une reduced slice :

\[
\hat C=\bar g+\epsilon c_1+\frac{\epsilon^2}{2}c_2+\cdots,
\qquad
\hat R=\epsilon r_1+\frac{\epsilon^2}{2}r_2+\cdots.
\]

Tous les coefficients sont des fonctionnels du même parent state `z`; le deck/fiber packaging n'ajoute donc aucune paire canonique gravitationnelle.
