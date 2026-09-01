# STATUS — Born–Janus

**Date canonique : 2026-09-01**

## État en une phrase

La piste classique survivante la plus robuste est désormais **ONE gravitational phase space + TWO physical metric readouts + ONE parent Diff/Lorentz**, avec le readout minus comme **history/two-boundary Moller reconstruction** plutôt qu'un second champ Einstein indépendant. Les classes instantaneous/same-slice testées ont accumulé plusieurs no-go précis. La branche Moller passe maintenant : signe linéaire `T_+-T_-`, premier kernel mixte KG, sélection off-shell modulo Diff par residual intertwining + boundary data, comptage sans doublement des DOF hard, et premier test de Hessien gravitationnel sur paire matière neutre. Le verrou P0 est devenu un problème **global/spectral et hard-soft**, pas un simple problème de signe ou de nombre de champs.

## Architecture survivante

\[
\boxed{
S_{BJ}[g,\psi_+,\psi_-]
=S_G[g]
+S_m^+[g,\psi_+]
+S_m^-[\widehat{\mathscr J}_{+-}[g],\psi_-]
}
\]

avec un seul graviton parent, deux matières indépendantes de même signe fondamental, et

\[
\boxed{
\widehat{\mathscr J}_{+-}=W_A R_0 W_R^{-1}
}
\]

sur le hard perturbative history/scattering patch.

Cette construction est une **completion candidate dérivée ici**, pas `SOURCE_JANUS`.

## Résultats consolidés récents

### 1. Les branches instantaneous fortes sont fermées sous les hypothèses testées

`REFUTED` : fixed-s inverse soldering comme famille configuration-only normalement itérable; forced `K`-dependent continuation avec regular pure-gravity Dirac repair; regular zero-DOF auxiliary rescue preserving strict matter independence; pure-gauge parametrized embedding comme moyen de cacher une obstruction same-slice.

Le point commun est que les corrections nonlocales/positive-order requises par GR réapparaissent dans le mixed two-matter bracket ou dans le défaut de normal integrability.

### 2. Cross-Moller deck exact sur scattering space

Avec Moller maps symplectiques `W_in/W_out`,

\[
\boxed{
\mathscr J_{+-}=W_{out}R_0W_{in}^{-1},\qquad
\mathscr J_{-+}=W_{in}R_0W_{out}^{-1}.
}
\]

`PROVED_HERE` : elles sont anti-symplectiques, renversent le flow et sont mutuellement inverses. Sur le doubled two-sheet space, l'échange est une vraie involution pour scattering arbitraire.

Le hard five-graviton no-go ne s'applique pas à cette construction car il supposait le même grading asymptotique/stationnaire aux deux extrémités.

### 3. Same-sign composite action et source Janus

La variation exacte est

\[
\boxed{
\frac{\delta S_{BJ}}{\delta g}
=E_G[g]+\Pi_++(D\widehat J)^\dagger\Pi_-.
}
\]

Au common vacuum, avec `D Jhat|_0=-I` sur le physical odd block,

\[
\boxed{E_G^{(1)}+\Pi_+-\Pi_-=0.}
\]

`PROVED_HERE` : le signe Janus vient du Jacobien du readout, pas d'un wrong-sign matter action ni d'un second kinetic graviton.

### 4. Off-shell Moller selection

Le Moller defining property est

\[
\bar E(W_Ra)=Da,\qquad \bar E(W_Aa)=Da.
\]

Il implique exactement

\[
\boxed{
\bar E\circ\bar J=\Gamma_E\circ\bar E.
}
\]

Sur le physical odd hard block,

\[
\boxed{\bar E(\bar Jq)=-\bar E(q).}
\]

`PROVED_HERE`.

`REFUTED` : Diff-equivariance seule sélectionne un unique off-shell extension. Des additions `A E_G` peuvent rester covariantes.

`PROVED_HERE` sous local Moller uniqueness : **residual intertwining + same cross-boundary data** sélectionnent l'off-shell deck unique modulo Diff. L'équivariant quotient map suit alors de naturality + uniqueness.

### 5. Premier kernel mixte two-KG

Avec

\[
E_G[h]=Dh+\frac12B(h,h)+\cdots,
\qquad
G_S=\frac12(G_R+G_A),
\]

le Moller deck commence par

\[
\boxed{\widehat J(h)=-h-G_SB(h,h)+O(h^3).}
\]

Pour sources gelées,

\[
\boxed{h_2^{+-}=-G_SB(G_Sj_+,G_Sj_-).}
\]

Pour KG minimal,

\[
\boxed{
Dh_{2,KG}^{+-}
=-B(A,C)-U_+C+U_-A,
}
\]

avec `A=G_Sj_+`, `C=G_Sj_-`.

Le cross kernel effectif quadratique est

\[
\boxed{S_{eff,+-}^{(2)}=\langle j_+,G_Sj_-\rangle.}
\]

`PROVED_HERE` : il est réciproque/variational et provient du graviton parent, sans primitive direct `phi_+ phi_-` action.

### 6. Coût causal : intrinsèquement two-boundary

Pour une ordinary real single-history quadratic action,

\[
I[J]=\frac12\langle J,KJ\rangle,
\]

la variation ne voit que

\[
\frac12(K+K^\dagger).
\]

Donc un `K=G_R` donne

\[
\boxed{G_S=\frac12(G_R+G_A),}
\]

pas une réponse purement retarded.

`PROVED_HERE` : le raw Moller action est naturellement time-symmetric/two-boundary. Un ordinary retarded one-slice Cauchy formulation exigerait une structure supplémentaire.

### 7. Data count : pas de second graviton caché par les deux frontières

Le boundary space doublé porte

\[
\Omega_\partial=-\Omega_{in}+\Omega_{out}.
\]

Le scattering graph

\[
\Lambda_S=\{(a,Sa)\}
\]

est Lagrangien car `S` est symplectique. Ainsi

\[
\boxed{\dim\Lambda_S=\dim\mathcal P_{GR}.}
\]

`PROVED_HERE` : le two-boundary bookkeeping ne double pas les données gravitationnelles hard. Le Janus exchange préserve ce graph et ajoute seulement un `Z2`, pas une nouvelle paire canonique.

### 8. Neutral-pair Hessian : nouvelle prédiction/falsificateur

Pour le benchmark

\[
\boxed{j_+=j_-=j,}
\]

la source parentale linéaire s'annule, donc `h_1=0`. Mais le quadratic graviton operator ne revient pas à vide.

Avec

\[
C=G_Sj,
\]

le frozen-source Hessian est

\[
\boxed{P_{neutral}^{frozen}=D-2B(C,\cdot).}
\]

Pour KG minimal,

\[
\boxed{P_{neutral}=D+U_++U_- -2B(C,\cdot).}
\]

`PROVED_HERE` à premier ordre en la source :

\[
\boxed{D-2B(C,\cdot)=P_{GR}[\eta-2C]+O(C^2).}
\]

Donc une paire matière source-neutral peut être **background-invisible mais propagation-active** : la background response dépend de `j_+-j_-`, tandis que la première correction du graviton propagator dépend de `j_++j_-` dans le frozen benchmark.

Pour faible source gardant `eta-2C` Lorentzien, le principal symbol reste celui d'un Jacobi operator GR : pas de nouvelle high-frequency spin-2 polarization à cet ordre.

### 9. Stability falsifier

Le danger restant n'est plus un data doubling automatique mais un zero-boundary spectral mode. Schématiquement,

\[
P=P_0+K,
\]

et un hidden hard mode vérifie

\[
\boxed{Ph=0,\qquad h|_{Moller\ boundary}=0.}
\]

Le static/Fredholm analogue est un Birman-Schwinger threshold. Dans un scalar square-well proxy

\[
H=-\Delta-V_0\Theta(R-r),
\]

le premier zero-mode threshold est

\[
\boxed{V_0R^2=\frac{\pi^2}{4}.}
\]

`PROVED_HERE` pour le proxy seulement. Ce n'est pas encore une instability GR.

## Verrou P0 actuel

Le P0 n'est plus de sauver un same-slice local readout à tout prix. Il est maintenant de tester la branche Moller sur trois fronts :

1. **full tensor neutral-pair spectrum** : construire le reduced Lichnerowicz/Jacobi operator pour une source KG compacte et chercher un physical zero-boundary TT mode;
2. **soft/Coulomb/BMS gluing** : définir `R_0/Gamma_E` et les Moller boundary conditions à travers charges, memory et zero modes;
3. **two-boundary nonlinear well-posedness** : prouver existence/uniqueness du boundary problem avec exactement les deux hard GR polarizations.

Un zero mode physique à arbitrairement faible source serait un no-go sévère. Une finite threshold hors régime perturbatif soutiendrait la viability locale tout en laissant la stabilité strong-field ouverte.

## QFT

Toujours en pause. Les no-go quantiques standards restent valables sous leurs hypothèses, mais ils ne doivent pas être transposés automatiquement au present two-boundary scattering-space completion.

## Dernières notes détaillées

- `research/derivations/2026-08-31_moller_scattering_janus_deck.md`
- `research/derivations/2026-08-31_two_boundary_variational_candidate_offshell_ambiguity.md`
- `research/derivations/2026-08-31_moller_two_KG_mixed_kernel_cauchy_cost.md`
- `research/derivations/2026-08-31_moller_residual_intertwining_diff_quotient.md`
- `research/derivations/2026-08-31_two_boundary_lagrangian_graph_dof_count.md`
- `research/derivations/2026-09-01_neutral_pair_graviton_hessian_birman_schwinger.md`
