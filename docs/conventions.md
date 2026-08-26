# Conventions

## Signatures

Le corpus Janus emploie souvent `(+---)`. Les références ADM/Ashtekar peuvent employer d'autres conventions. Chaque dérivation doit réannoncer sa convention.

## Différence de connexions

Par défaut dans ce dépôt :

\[
C^\rho{}_{\mu\nu}=\Gamma^\rho{}_{\mu\nu}[g_-]-\Gamma^\rho{}_{\mu\nu}[g_+].
\]

Changer cette définition change les signes des identités de transport ; ne jamais copier une formule sans vérifier ce point.

## Stress tensor

Les facteurs `1/2`, signes et densités dépendent de la convention :

\[
\delta S_m=\frac12\int\sqrt{|g|}T^{\mu\nu}\delta g_{\mu\nu}
\]

est la convention de travail schématique sauf mention contraire.

## 1PM / 2PM

`1PM` signifie ici premier ordre perturbatif gravitationnel autour du fond choisi ; `2PM` second ordre. Ce raccourci ne doit pas être confondu automatiquement avec une convention post-Minkowskienne normalisée en puissances exactes de `G` dans toutes les sections.

## Status discipline

Toute proposition importante doit avoir exactement un statut. Les résultats dépendant d'une jauge doivent le dire dans le claim.

## Branch orientation

Distinguer :

- charge orientée dans un repère commun ;
- Hamiltonien/énergie propre défini avec le futur propre d'une branche.

Ne pas conclure stabilité QFT à partir d'un simple changement d'orientation classique.
