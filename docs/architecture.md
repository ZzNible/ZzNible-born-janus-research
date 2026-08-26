# Architecture canonique candidate

## 1. Principe

Le projet abandonne la lecture « deux gravitons indépendants ». Le contenu fondamental doit être un unique état gravitationnel `z` :

\[
z\in\mathcal P_{grav}.
\]

Deux métriques physiques sont reconstruites :

\[
g_+=\mathscr E_+[z],\qquad g_-=\mathscr E_-[z].
\]

Les matières sont indépendantes :

\[
\psi_+\perp\psi_-.
\]

Elles se couplent minimalement à leur propre métrique et suivent leurs propres géodésiques.

## 2. Action minimale

\[
S=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
\]

Une seule action gravitationnelle fondamentale. Deux actions matière.

La variation matière dans le parent est :

\[
\mathcal J_m=(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_-.
\]

Le cross-source n'est donc pas un ajout arbitraire : il est imposé par la chain rule dès que les deux métriques sont fonctions du même `z`.

## 3. Linéaire

Dans le secteur JSG-odd autour du vide :

\[
g_+=\eta+h+O(h^2),\qquad g_-=\eta-h+O(h^2),
\]

d'où :

\[
\mathcal E h=8\pi G(T_+-T_-).
\]

Pour deux KG ordinaires, les Hamiltoniens propres des deux matières restent positifs ; le signe gravitationnel vient du Jacobien de reconstruction.

## 4. Soldering / Born

On utilise localement :

\[
g_-=s^Tg_+^{-1}s,
\]

\[
A=g_+^{-1}s,
\qquad g_-=A^Tg_+A,
\]

\[
J=\sqrt{|g_-|/|g_+|}=|\det A|,
\]

\[
Q_\mu=A^{-1}\nabla^{(+)}_\mu A.
\]

À `s` fixe :

\[
\delta g_-=-A^T(\delta g_+)A.
\]

À `s` dynamique :

\[
\delta g_-=-A^T\delta g_+A+(\delta s)^TA+A^T\delta s.
\]

Le fixed-soldering est utile au 1PM mais insuffisant génériquement au 2PM.

## 5. Langue exponentielle

Quand un logarithme relatif existe :

\[
g_+=g_0e^X,\qquad g_-=g_0e^{-X}.
\]

Donc :

\[
g_-=g_0g_+^{-1}g_0.
\]

`g0` est un midpoint/reconstruction, pas automatiquement un second champ dynamique.

La règle DOF est : **aucune donnée de Cauchy homogène indépendante pour `g0`/common sector**.

## 6. Graduation JSG

La conjugaison physique n'est pas `-I` sur tout le tangent.

Le Janus Symplectic Group impose sous PT :

\[
P^\mu\mapsto-P^\mu,
\qquad
J^{\mu\nu}\mapsto J^{\mu\nu}.
\]

On cherche donc une décomposition :

\[
T\mathcal S=V_-\oplus V_+,
\]

avec caractères `-1` et `+1` respectivement.

Kerr fournit le benchmark :

\[
(M,J)\mapsto(-M,J).
\]

## 7. Système auxiliaire doublé et réduction

Pour comprendre la non-indépendance, on peut introduire deux copies auxiliaires et la forme orientée :

\[
\Omega_D=\tfrac12(\Omega_+-\Omega_-).
\]

Si la conjugaison `\mathcal J` est anti-symplectique :

\[
\mathcal J^*\Omega_-=-\Omega_+,
\]

les contraintes :

\[
C=z_- -\mathcal J(z_+)\simeq0
\]

sont second-class et éliminent exactement la seconde copie. La réduction donne un seul phase space et le Hamiltonien chain-rule :

\[
H_{red}=H_G[z]+H_+[z,\psi_+]+H_-[\mathcal J z,\psi_-].
\]

Les brackets matière restent indépendants puisque `C` ne dépend pas des variables matière.

## 8. Jauge parentale

La conjugaison doit être équivariante :

\[
D\mathcal J\,R_\xi^+=R_{\alpha(\xi)}^-\circ\mathcal J.
\]

Alors la jauge diagonale/tordue préserve le graphe. Une seule jauge parentale est autorisée ; `Diff_+×Diff_-` est abandonné.

Gauss/Lorentz diagonal et Diff spatiales passent conditionnellement sous cette équivariance.

## 9. Frontière

Le parent doit avoir **une seule contrainte scalaire** :

\[
H_{BJ}[N]=H_G[z;N]+H_m^+[g_+[z],\psi_+;N]+H_m^-[g_-[z],\psi_-;N].
\]

À démontrer :

\[
\{H_{BJ}[N],H_{BJ}[M]\}_D
=V_{BJ}[\beta(N,M)]+G_{BJ}[\ldots].
\]

C'est la frontière actuelle. Une construction à deux contraintes scalaires indépendantes recréerait l'ancien mismatch des HDA.
