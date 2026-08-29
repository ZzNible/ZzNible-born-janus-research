# STATUS — Born–Janus

**Date canonique : 2026-08-29**

## État en une phrase

La piste classique préférée reste **ONE gravitational phase space + TWO physical metric readouts + ONE parent Diff/Lorentz**, sans second graviton. L'exacte bivariation Janus 2015 est fermée comme loi all-order sous les hypothèses testées; la reconstruction corrigée `g_±=gbar±h+B_2+...` passe les tests 2PM gravitationnels hard disponibles. Le verrou P0 n'est plus `Omega_mix` en soi : par Moser/Darboux, la déformation symplectique se canonicalise localement. Le vrai test est désormais la compatibilité entre le **readout géométrique Janus complet** et l'action de Diff/HDA transportée par cette canonicalisation.

## Résultats consolidés

### 1. Exacte Eq.(14) Janus 2015

`SOURCE_JANUS`: `δg_+^{-1}+δg_-^{-1}=0`.

`PROVED_HERE`: elle s'intègre en `g_+^{-1}+g_-^{-1}=Q0`. Pour `Q0` fixe non nul, la feuille n'est pas background-free Diff-invariante.

`REFUTED`: `exact Eq.(14) + deux contraintes Einstein de vide` comme complétion générique; le benchmark TT 2PM donne un résidu non nul.

### 2. Reconstruction one-phase-space corrigée

Sur le hard/nonzero-mode perturbatif :

\[
\boxed{g_\pm=\bar g\pm h+B_2[z,z]+O(\epsilon^3)}
\]

avec

\[
\boxed{B_2=B_{constraint}+B_{TT}+B_{gauge/soft}.}
\]

`PROVED_HERE` sous les hypothèses d'inversibilité/bord déjà documentées :

- la projection scalaire est fixée par la contrainte ADM;
- le common TT forcé est pseudodifférentiel et ne porte pas de nouvelle paire homogène;
- le gauge/frame block est reconstruit par le lift relationnel/York;
- le 3-wave hard réel n'introduit pas d'obstruction résonante 2PM.

Le zero-mode/charges/bord reste ouvert.

### 3. Signe Janus matière — correction importante

Avec

\[
Dg_-=-Dg_+
\]

sur le tangent physique odd, les deux actions matière bulk doivent entrer avec le **même signe effectif** dans le parent. Alors la chain rule donne

\[
\boxed{T_+-T_-}.
\]

Ajouter aussi un signe `H_- -> -H_-` fait annuler les deux moins et donne `T_++T_-`.

Donc l'antichronie/JSG ne doit pas être codée comme un second signe bulk dans la scalar constraint. Elle reste portée par deck/orientation/charges/readout.

`PROVED_HERE` pour le bookkeeping de signe; l'interprétation globale JSG reste une question de complétion.

### 4. HDA / pull-over

Le geometric pull-over

\[
\Phi_{-,z}=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}
\]

est le bon transport d'une même déformation spacetime vers les deux readouts. `PROVED_HERE`: il satisfait le morphisme HDA avec les termes de réaction état-dépendants. Le benchmark York/TT vérifie explicitement l'annulation du premier mismatch non trivial.

Ainsi le mismatch de structure functions pour `q_+ != q_-` n'est pas, à lui seul, un no-go.

### 5. Symplectic / Legendre

Si un readout dépend de `K`, alors

\[
P=\pi_G+\mathcal A_++\mathcal A_-,
\]

et `Omega_mix` apparaît.

`KNOWN_THEOREM`: une petite déformation symplectique exacte et non dégénérée est localement Moser/Darboux-canonicalisable.

`PROVED_HERE`: la même transformation transporte les contraintes first-class. Le terme

\[
H_{mix}^{(1)}
=-\left\langle\frac{\delta H_G}{\delta P},\mathcal A_++\mathcal A_-\right\rangle
\]

est précisément la réaction Legendre/Moser du générateur normal; ce n'est pas une rustine indépendante.

## Architecture survivante

\[
\boxed{
S_{BJ}=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-]
}
\]

avec un seul état gravitationnel `z`, deux matières indépendantes, deux readouts physiques, et une seule Diff/Lorentz parentale.

Le chain-rule exact common/relative reste

\[
\mathcal J_z
=\frac12(DC)^\dagger(\Pi_++\Pi_-)
+\frac12(DR)^\dagger(\Pi_+-\Pi_-).
\]

Sur le tangent physique odd, le relative Jacobian donne la différence de sources; sur les directions de jauge, les deux readouts portent la même Diff parentale.

## Nouveau verrou P0

Après canonicalisation Moser, noter `X_u^M` l'action HDA transportée et `X_u^{geom}` l'action imposée par les deux readouts physiques. Définir

\[
\boxed{\Delta X_u=X_u^{geom}-X_u^M.}
\]

Le falsificateur local est

\[
\boxed{\mathfrak O_u=\mathcal L_{\Delta X_u}\Omega_{BJ}.}
\]

- si une composante physique compact-support non nulle subsiste : **no-go du readout candidat**;
- si `mathfrak O_u=0` modulo Gauss/Diff/bord : le scalar moment map existe localement et l'on passe au résidu de déformation cohérente 2PM

\[
\boxed{
\mathcal R_2[N,M]
=\{H_1[N],H_1[M]\}
+\{H_0[N],H_2[M]\}
-\{H_0[M],H_2[N]\}
-\text{Diff/Gauss pull-over}.
}
\]

Le but immédiat est donc de **construire ou réfuter le readout nonlinear time-local Diff/Lorentz-equivariant** qui réalise le grading Janus, plutôt que d'inventer une seconde scalar constraint.

## QFT

Toujours en pause. Les no-go quantiques standards déjà enregistrés ne doivent pas être réouverts avant fermeture ou no-go du parent classique.

## Dernières notes détaillées

- `research/derivations/2026-08-29_exact_bivariation_integrability_and_tt_constraint.md`
- `research/derivations/2026-08-29_opposite_normal_orientation_matter_hda.md` — contient une interprétation de signe ensuite corrigée
- `research/derivations/2026-08-29_sign_lock_and_symplectic_legendre_test.md`
- `research/derivations/2026-08-29_moser_transport_and_2pm_closure_reduction.md`
- `docs/claim_deltas/2026-08-29_scalar_moser_delta.md`
