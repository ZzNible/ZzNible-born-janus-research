# STATUS — Born–Janus

**Date canonique : 2026-09-01**

## État en une phrase

La piste classique survivante la plus robuste est **ONE gravitational phase space + TWO physical metric readouts + ONE parent Diff/Lorentz**, avec le readout minus comme **history/two-boundary Møller reconstruction** plutôt qu'un second champ Einstein indépendant. Les classes instantaneous/same-slice testées ont accumulé plusieurs no-go précis. La branche Møller passe désormais le signe linéaire `T_+-T_-`, le comptage hard sans second graviton, un premier benchmark tensoriel neutre, le Schur complement KG complet, et un premier observable Bogoliubov hard symplectiquement normalisé. Le nouveau verrou P0 est global : **hard-soft/Coulomb/BMS gluing + nonlinear two-boundary uniqueness + finite-amplitude/strong-field spectrum**.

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

### 2. Cross-Møller deck exact sur scattering space

Avec Møller maps symplectiques `W_in/W_out`,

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

### 4. Off-shell Møller selection

Le defining residual intertwining est

\[
\boxed{
\bar E\circ\bar J=\Gamma_E\circ\bar E.
}
\]

Sur le physical odd hard block,

\[
\boxed{\bar E(\bar Jq)=-\bar E(q).}
\]

`REFUTED` : Diff-equivariance seule sélectionne un unique off-shell extension.

`PROVED_HERE` sous local Møller uniqueness : **residual intertwining + same cross-boundary data** sélectionnent l'off-shell deck unique modulo Diff.

### 5. Premier kernel mixte two-KG et coût causal

Avec

\[
G_S=\frac12(G_R+G_A),
\]

le Møller deck commence par

\[
\boxed{\widehat J(h)=-h-G_SB(h,h)+O(h^3).}
\]

Le cross kernel effectif quadratique est

\[
\boxed{S_{eff,+-}^{(2)}=\langle j_+,G_Sj_-\rangle.}
\]

`PROVED_HERE` : il est réciproque/variationnel et provient du graviton parent, sans primitive direct `phi_+phi_-`.

Pour une ordinary real single-history quadratic action, un `G_R` variationnel se symétrise en `G_S`. Donc le raw Møller action est naturellement **time-symmetric/two-boundary**, pas une ordinary purely-retarded one-slice dynamics.

### 6. Data count : pas de second graviton caché par les deux frontières

Le boundary space doublé porte

\[
\Omega_\partial=-\Omega_{in}+\Omega_{out}.
\]

Le scattering graph

\[
\Lambda_S=\{(a,Sa)\}
\]

est Lagrangien, donc

\[
\boxed{\dim\Lambda_S=\dim\mathcal P_{GR}.}
\]

`PROVED_HERE` : le two-boundary bookkeeping ne double pas les données gravitationnelles hard.

### 7. Neutral-pair Hessian : background difference, propagation sum

Pour

\[
\boxed{j_+=j_-=j},
\]

la source parentale linéaire s'annule, mais

\[
\boxed{P_{neutral}=D+U_++U_- -2B(C,\cdot),\qquad C=G_Sj.}
\]

À premier ordre source,

\[
\boxed{D-2B(C,\cdot)=P_{GR}[\eta-2C]+O(C^2).}
\]

`PROVED_HERE` : une paire matière source-neutral peut être **background-invisible mais propagation-active**. La réponse de fond dépend de `j_+-j_-`, la première correction hard de propagation de `j_++j_-`.

Pour faible source gardant `eta-2C` Lorentzien, le principal symbol reste celui d'un Jacobi operator GR : pas de nouvelle high-frequency spin-2 polarization à cet ordre.

### 8. Premier benchmark tensoriel sphérique

Un exact static localized free-KG lump sur Minkowski n'existe pas (`KNOWN_THEOREM`), donc le benchmark statique a été remplacé proprement par une source sphérique conservée frozen.

Pour masse `M` par secteur, l'opérateur effectif extérieur correspond à un weak Schwarzschild avec

\[
\boxed{M_{eff}=2M.}
\]

`PROVED_HERE` : dans le régime faible, le Regge-Wheeler axial potential est positif et le Zerilli exterior potential aussi. Pas de growing/zero-boundary hard axial mode ni d'instabilité polaire supportée uniquement par l'extérieur à cet ordre.

### 9. KG exact : Schur complement complet et amplitude hard corrigée

Pour deux backgrounds KG identiques neutres,

\[
\boxed{
P_{N,eff}-D=2(P_{1,eff}-D)
}
\]

après inclusion de la réponse scalaire `VL^{-1}V^dagger`.

Le facteur 2 est donc structurel au **background par secteur fixé**, pas un artefact de frozen matter.

La formule primaire massive-scalar/two-graviton a été revérifiée : le bon prefactor est

\[
\boxed{\kappa^2/16},
\]

et l'ancienne normalisation `kappa^2/4` est `REFUTED`.

Au seuil non relativiste,

\[
\boxed{|\mathcal M_N^{++}|=\kappa^2m^2=32\pi Gm^2},
\qquad
\boxed{|\mathcal M_N^{-+}|=0.}
\]

Le ratio exact est

\[
\boxed{
\frac{|\mathcal M_N^{-+}|}{|\mathcal M_N^{++}|}
=\left(\frac pm\right)^4\sin^4\theta.
}
\]

### 10. Premier Bogoliubov hard classiquement normalisé

Sur le hard TT canonique, pour

\[
S^{(2)}=\frac12\langle h,Dh\rangle+\frac12\langle h,\mathcal Vh\rangle,
\]

le premier Born pair kernel est

\[
\boxed{
\beta_{\lambda'\lambda}(k',k)
=-i\int d^4x\,u_{k'\lambda'}\,\mathcal V u_{k\lambda}.
}
\]

Pour Hessien réel symétrique,

\[
\boxed{\beta_{12}=\beta_{21}}
\]

modulo phases d'hélicité : c'est un falsificateur variationnel direct.

L'observable optimisé naturel est

\[
\boxed{s_{max}(\beta)},
\]

la plus grande valeur singulière du kernel packet-restricted.

### 11. Gaussian KG packet : le weak-pump resonance falsifier passe

Pour un pump isotrope gaussien non relativiste de largeur `sigma << m`, norme KG positive-frequency `A^2` par secteur,

\[
\boxed{
s_{max}^{++}
=\frac{\kappa^2A^2\sigma^2}{4\pi}[1+o(1)]
=8GA^2\sigma^2[1+o(1)].
}
\]

À énergie totale neutre fixée,

\[
E_{tot}=2mA^2[1+O((\sigma/m)^2)],
\]

\[
\boxed{
s_{max}^{++}
=\frac{4GE_{tot}\sigma^2}{m}[1+o(1)].
}
\]

Sous amplitude scaling `a->eta a`,

\[
\boxed{s_{max}=O(\eta^2).}
\]

Donc le scénario dangereux

\[
\boxed{s_{max}=O(1)\quad\text{quand}\quad\eta\to0}
\]

est `REFUTED` dans le hard first-Born Gaussian regime.

Le reduced operator tend vers

\[
\boxed{(KF)(u)=e^{-u^2/2}F(-u),}
\]

de norme 1. La discrétisation Nyström confirme `lambda_max -> 1` (`NUMERICAL_EVIDENCE`).

### 12. Nuance énergie totale

Le factor-two neutral kernel disparaît à **énergie totale pump fixée**. Il ne faut donc pas annoncer « deux fois plus fort » comme signature physique universelle.

La signature candidate réellement robuste à cet ordre est :

\[
\boxed{
\text{linear parent background}\sim j_+-j_-=0,
\qquad
\text{hard fluctuation kernel}\sim j_++j_-\neq0.
}
\]

## Verrou P0 actuel

Le P0 se déplace maintenant vers trois tests plus globaux :

1. **soft/Coulomb/BMS gluing** : définir `R_0/Gamma_E`, charges, memory, zero modes et Møller boundary conditions dans un même quotient ;
2. **two-boundary nonlinear existence/uniqueness** : démontrer qu'un seul hard datum gravitationnel plus les deux matter data détermine une unique history modulo Diff ;
3. **finite-amplitude / strong-field spectrum** : chercher le premier zero-boundary physical mode au-delà du first-Born weak Gaussian regime, puis Schwarzschild/Kerr/compact sources.

Un physical zero mode à arbitrairement faible source serait toujours un no-go sévère ; le benchmark gaussien montre seulement que ce danger **n'apparaît pas** dans le canal hard perturbatif contrôlé testé.

## QFT

Toujours en pause. Les no-go quantiques standards restent valables sous leurs hypothèses, mais ils ne doivent pas être transposés automatiquement à la présente completion two-boundary/scattering-space. Le `beta` calculé ici est un coefficient **classique symplectique** ; aucune interprétation de particle production quantique n'est promue avant une quantification cohérente.

## Dernières notes détaillées

- `research/derivations/2026-08-31_moller_scattering_janus_deck.md`
- `research/derivations/2026-08-31_two_boundary_variational_candidate_offshell_ambiguity.md`
- `research/derivations/2026-08-31_moller_two_KG_mixed_kernel_cauchy_cost.md`
- `research/derivations/2026-08-31_moller_residual_intertwining_diff_quotient.md`
- `research/derivations/2026-08-31_two_boundary_lagrangian_graph_dof_count.md`
- `research/derivations/2026-09-01_neutral_pair_graviton_hessian_birman_schwinger.md`
- `research/derivations/2026-09-01_neutral_spherical_axial_stability_and_kg_benchmark_no_go.md`
- `research/derivations/2026-09-01_exact_kg_wavepacket_transient_resonance.md`
- `research/derivations/2026-09-01_kg_full_schur_complement_and_threshold_kernel.md`
- `research/derivations/2026-09-01_classical_symplectic_bogoliubov_normalization.md`
- `research/derivations/2026-09-01_gaussian_kg_beta_operator_singular_value_asymptotics.md`
