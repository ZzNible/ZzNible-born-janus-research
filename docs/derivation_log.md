# Derivation log

Ce fichier consigne les équations structurantes. Pour les détails historiques, voir le checkpoint de migration.

## D-001 — Inverse soldering

Sur `E=L_+⊕L_-`, avec pairing `s` :

\[
\eta_s=\begin{pmatrix}0&s\\s^T&0\end{pmatrix},
\qquad
\mathcal H=\mathrm{diag}(g_+,g_-).
\]

La compatibilité `H η_s^{-1} H=η_s` donne :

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

Pour `C^λ_{μν}=Γ^λ_{μν}[g_-]-Γ^λ_{μν}[g_+]` et un mixte `X^μ_ν` :

\[
\bar\nabla_\mu X^\mu{}_\nu
=\nabla_\mu X^\mu{}_\nu+C^\mu{}_{\mu\lambda}X^\lambda{}_\nu-C^\lambda{}_{\mu\nu}X^\mu{}_\lambda.
\]

Avec `C^μ_{μλ}=∂_λ ln J` :

\[
\nabla_\mu(JX^\mu{}_\nu)
=J[\bar\nabla_\mu X^\mu{}_\nu+C^\lambda{}_{\mu\nu}X^\mu{}_\lambda].
\]

Le signe du dernier terme dépend de la définition choisie pour `C`; conserver la convention ci-dessus.

## D-004 — Exponential midpoint

Quand le logarithme relatif existe :

\[
g_+=g_0e^X,\qquad g_-=g_0e^{-X}.
\]

Au 2PM :

\[
X=\epsilon H+O(\epsilon^3),\qquad g_0=\bar g+\epsilon^2S_2+\cdots,
\]

\[
g_\pm=\bar g\pm\epsilon\bar gH+\epsilon^2(S_2+\tfrac12\bar gH^2)+\cdots.
\]

Si le common coefficient est `k2` :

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

Dans une section TT :

\[
\gamma_{ij}=\delta_{ij}+\epsilon q^{TT}_{ij}+\epsilon^2c_{ij},
\qquad
K_{ij}=\epsilon p^{TT}_{ij}+\epsilon^2\ell_{ij}.
\]

Les contraintes fixent les pièces scalar/longitudinal, mais pas `c^{TT},ℓ^{TT}`. L'évolution produit un source TT quadratique. Le choix à un seul graviton consiste à ne pas ajouter de solution homogène TT indépendante au common sector.

## D-007 — Fixed antipode obstruction

Soit `H=H2+H3+…` sur un Darboux phase space et `I(z)=-z`. Si `I` commute avec le flow, alors `H(-z)=H(z)+const`; autour du vide tous les termes impairs disparaissent. Comme GR a `H3≠0`, le fixed antipode exact est incompatible.

Transport possible :

\[
\Theta_t=\Phi_t\Theta_0\Phi_{-t},
\]

\[
\dot\Theta_t=X_H\circ\Theta_t-D\Theta_t X_H.
\]

## D-008 — Kerr graduation

Kerr : `J=Ma`. La règle JSG `(M,J)→(-M,J)` implique :

\[
(M,a)\to(-M,-a).
\]

Dans le tetrad principal :

\[
\Psi_2=-\frac{M}{(r-ia\cos\theta)^3},
\]

et au même rayon positif :

\[
\Psi_2^-=-\overline{\Psi_2^+}.
\]

Le changement de feuille local utilisé dans le benchmark réalise le signe discret `R=-I4` sur le tetrad de Kinnersley dans le représentant antichrone choisi.

## D-009 — Bondi backreaction

Pour le metric angular unimodulaire `H`, poser `Q_r=H^{-1}∂_rH`. La contrainte radiale s'écrit :

\[
∂_r\beta=\frac r{16}\mathrm{Tr}(Q_r^2).
\]

Sous `H→H^{-1}`, `Q_r→-HQ_rH^{-1}`, donc :

\[
\beta[H^{-1}]=\beta[H]
\]

avec même condition asymptotique. C'est un exemple exact de common quadratique contraint.

## D-010 — Toy matière chain-rule

Parent :

\[
S=S_G[z]+S_m^+[g_+[z],\phi_+]+S_m^-[g_-[z],\phi_-].
\]

Variation :

\[
\delta S_m\sim (Dg_+)^\dagger T_++(Dg_-)^\dagger T_-.
\]

Autour de Minkowski `g_±=η±κh+…` :

\[
\mathcal Eh=8\pi G(T_+-T_-).
\]

## D-011 — Réduction Dirac

Deux phase spaces auxiliaires avec :

\[
\Omega_D=\tfrac12(\Omega_+-\Omega_-),
\]

et anti-symplecticité :

\[
\mathcal J^*\Omega_-=-\Omega_+.
\]

Contraintes :

\[
C^A=y^A-\mathcal J^A(x).
\]

La matrice de Dirac :

\[
\Delta=2[D\mathcal J\Pi_+D\mathcal J^T-\Pi_-]=-4\Pi_-.
\]

Elle est inversible sur le phase space physique. Le Hamiltonien réduit :

\[
H_{red}=H_G[x]+H_+[x,\psi_+]+H_-[\mathcal J(x),\psi_-].
\]

Puis :

\[
dH_{red}=dH_G+dH_+ +D\mathcal J^*dH_-.
\]

## D-012 — Jauge diagonale

Équivariance :

\[
D\mathcal J_z R_\xi^+(z)=R_{\alpha(\xi)}^-(\mathcal Jz).
\]

Alors les générateurs diagonaux/tordus préservent `C=0`. Pour l'anti-symplecticité orientée, la momentum map se transforme avec le signe opposé ; Gauss/Lorentz diagonal et Diff spatiales survivent après réduction.

## D-013 — Comptage avant scalar constraint

Deux copies Ashtekar–Barbero auxiliaires : `36` dimensions de phase. Conjugaison : `18` second-class ⇒ `18`. Une seule Gauss (3) + une seule Diff spatiale (3), first-class ⇒ retrait de `12`, reste `6`. Une unique scalar constraint first-class retirerait `2`, reste `4` dimensions de phase = `2` DOF gravitationnels.

## D-014 — Frontière

À construire :

\[
H_{BJ}[N]=H_G[z;N]+H_m^+[g_+[z],\psi_+;N]+H_m^-[g_-[z],\psi_-;N]
\]

et vérifier sa fermeture sous **Dirac bracket** avec Gauss et Diff spatiales.
