# Claim delta — scalar/Moser pass — 2026-08-29

This delta is to be merged into `docs/claims_ledger.md` at the next ledger compaction. Every statement already has exactly one status.

| ID | Statut | Claim |
|---|---|---|
| BJ-C129 | PROVED_HERE | Avec un tangent physique odd `Dg_-=-Dg_+`, le bulk matter generator doit porter le même signe effectif pour les deux secteurs afin que la chain rule donne `T_+-T_-`; ajouter aussi un signe `H_- -> -H_-` annule le signe Janus et donne `T_++T_-`. |
| BJ-C130 | PROVED_HERE | Pour deux matières indépendantes sur une métrique commune, les choix `H_++H_-` et `H_+-H_-` ferment tous deux le sous-bracket `H-H` car le coefficient de chaque secteur apparaît au carré; la HDA seule ne sélectionne donc pas le signe Janus. |
| BJ-C131 | PROVED_HERE | Si `Theta=Theta_0+theta_A`, `Omega=delta Theta` et `L_X theta_A=delta F_X`, alors le moment map corrigé est `H=H_0+F_X-i_X theta_A`; en cas d'invariance stricte `H_mix=-i_X theta_A`. |
| BJ-C132 | KNOWN_THEOREM | Une petite déformation symplectique exacte/non dégénérée `Omega_epsilon=Omega_0+delta theta` est localement Moser/Darboux-canonicalisable; appliquée ici, `Omega_mix` seul ne peut être un no-go local ni ajouter un DOF. |
| BJ-C133 | PROVED_HERE | Une algèbre de contraintes first-class transportée par le même symplectomorphisme de Moser reste first-class; le vrai test est l'écart entre l'action géométrique imposée par les readouts et l'action Moser-transportée. |
| BJ-C134 | PROVED_HERE | Pour le readout perturbatif `g_±=gbar±h+B_2+O(epsilon^3)`, les blocs constraint, gauge et TT du `B_2` peuvent être assemblés formellement sur les modes hard/non nuls à partir du même parent state, sans nouvelle paire TT homogène, sous les hypothèses d'inversibilité et de bord déjà explicitées. |
| BJ-C135 | PROVED_HERE | Avec actions matière bulk de même signe et readouts odd/even `g_±=gbar±epsilon h+epsilon^2 c+...`, le couplage matière 1PM au tangent relatif est `T_+-T_-`, tandis que le common 2PM reçoit `T_++T_-` plus les Hessiennes matière even. |
| BJ-C136 | REFUTED | « `H_+-H_-` combiné à un odd metric readout produit la source Janus `T_+-T_-` ». Les deux signes se compensent et donnent une source somme. |
| BJ-C137 | CONJECTURE | Il existe un readout nonlinéaire time-local, Diff/Lorentz-équivariant et phase-space/nonlocal spatialement qui réalise le grading Janus sans second graviton et dont l'action géométrique coïncide avec l'action Moser-transportée. |
