# Architecture canonique candidate

## 1. Principe

Un seul état gravitationnel fondamental :

\[
z\in\mathcal P_{grav}.
\]

Deux métriques physiques sont reconstruites :

\[
\boxed{g_+=\mathscr E_+[z],\qquad g_-=\mathscr E_-[z].}
\]

Les deux secteurs matière sont indépendants et se couplent minimalement à leur propre métrique.

La relation entre les métriques **n'est plus supposée provenir d'une symétrie stationnaire du phase space parent**. Cette sous-piste est réfutée par le hard five-graviton/quintic no-go.

## 2. Action minimale

\[
S=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
\]

Une seule action gravitationnelle fondamentale. Deux actions matière.

## 3. Common/relative outputs

Définir exactement :

\[
C=\frac12(g_++g_-),
\qquad
R=\frac12(g_+-g_-),
\]

\[
\boxed{g_\pm=C\pm R.}
\]

`C[z]` est le common/midpoint reconstruction ; `R[z]` le relative reconstruction.

Avec `Pi_±=sqrt(|g_±|)T_±`, la variation matière est :

\[
\boxed{
\mathcal J_z
=\frac12(DC)^\dagger(\Pi_++\Pi_-)
+\frac12(DR)^\dagger(\Pi_+-\Pi_-).
}
\]

La somme des stress couple au common, la différence au relative.

## 4. Diff diagonal et graduation linéaire

Les deux maps doivent être Diff-équivariants :

\[
g_\pm[f^*z]=f^*g_\pm[z].
\]

Au vacuum `C[0]=gbar`, `R[0]=0`, une direction de gauge `R_0(ξ)` satisfait :

\[
DC_0[R_0(\xi)]=\mathcal L_\xi\bar g,
\qquad
DR_0[R_0(\xi)]=0.
\]

Donc les deux métriques ont **le même tangent sur les gauge directions**.

Le signe Janus ne s'applique qu'à des directions physiques sélectionnées. Écrire :

\[
T_0\mathcal P=\mathcal G\oplus V_-\oplus V_+,
\]

avec `G` gauge, `V_-` JSG-odd, `V_+` JSG-even.

Si `P_-` projette sur `V_-` et annule `G`, alors :

\[
\boxed{J_1=I-2P_-}
\]

et

\[
Dg_{+,0}=L,
\qquad
Dg_{-,0}=L\circ J_1.
\]

C'est la forme linéaire correcte du « conjugate but not independent ».

## 5. Benchmark TT et nonlocalité réduite

Sur une tranche Minkowski :

\[
\theta_{ij}=\delta_{ij}-\frac{k_i k_j}{|k|^2},
\]

\[
P^{TT}_{ij,kl}
=\frac12(\theta_{ik}\theta_{jl}+\theta_{il}\theta_{jk}-\theta_{ij}\theta_{kl}).
\]

Le benchmark radiatif :

\[
\boxed{h^-_{ij}=h^+_{ij}-2(P^{TT}h^+)_{ij}}
\]

flippe les TT et laisse les gauge directions identiques.

Le `1/|k|^2` montre qu'après réduction/gauge-fixing la reconstruction relative est naturellement pseudodifférentielle/nonlocale sur tranche. Cela n'implique pas encore qu'un parent covariant doive être fondamentalement nonlocal.

## 6. Gauge completion nonlinéaire

Avec

\[
C=\bar g+\epsilon c_1+\frac{\epsilon^2}{2}c_2+\cdots,
\qquad
R=\epsilon r_1+\frac{\epsilon^2}{2}r_2+\cdots,
\]

et `ξ=εξ1+ε²ξ2/2+...`, l'équivalence tensorielle impose :

\[
r_1'=r_1,
\]

\[
\boxed{r_2'=r_2+2\mathcal L_{\xi_1}r_1.}
\]

Le relative perturbation linéaire est gauge-invariant ; les higher jets doivent fournir la completion tensorielle requise.

## 7. Taylor jets indépendants au-delà du linéaire

Écrire :

\[
\mathscr E_\pm(z)=\bar g+L_\pm z+\frac12B_\pm(z,z)+\frac16C_\pm(z,z,z)+\cdots.
\]

Après le hard five-point no-go, **ne pas** imposer la parité qui suivrait d'un `z -> Rz` stationary parent symmetry.

Les jets `B_±,C_±,...` sont déterminés par :

- Diff/Lorentz equivariance ;
- single HDA/scalar constraint ;
- GR nonlinear dynamics ;
- JSG charge grading ;
- absence de seconde donnée homogène.

Ils ne sont pas contraints par un antipode parent exact.

## 8. Fiber Z2

Assembler :

\[
\mathbb G[z]=\mathrm{diag}(g_+[z],g_-[z]).
\]

Le sheet exchange agit sur le **fiber de reconstruction** :

\[
\tau=\begin{pmatrix}0&I\\I&0\end{pmatrix},
\qquad
\tau\mathbb G[z]\tau^{-1}
=\mathrm{diag}(g_-[z],g_+[z]).
\]

Aucun map `z -> Rz` n'est requis. Donc ce Z2 ne contraint pas le Hamiltonien parent par une sélection de parité et n'interdit pas les amplitudes impaires de GR.

## 9. Soldering/Born/exponential language

La relation inverse-soldering reste utile :

\[
g_-=s^Tg_+^{-1}s.
\]

Localement, quand le logarithme/midpoint existe :

\[
\boxed{g_\pm=g_0[z]e^{\pm X[z]}.}
\]

Le fiber exchange est `X -> -X` **au niveau des outputs**, sans action nécessaire sur `z`.

Au 2PM dans un odd TT sector :

\[
g_0=\bar g+S_2[X,P_X]+O(3),
\]

\[
 g_\pm=\bar g\pm\bar gX+S_2+\frac12\bar gX^2+O(3).
\]

Au cubic et au-delà, `g0` n'est pas obligé d'être even en `X`; des common odd-order jets sont autorisés et nécessaires pour éviter le hard five-point selection-rule no-go.

## 10. Auxiliaire doublé / réduction Dirac

Le doublement peut toujours être utilisé comme outil de réduction : deux copies auxiliaires plus contraintes second-class de non-indépendance peuvent produire un seul phase space réduit et la chain rule des sources.

Mais l'ancienne identification forte

\[
z_- = \mathcal J(z_+)
\]

comme **symétrie dynamique stationnaire exacte** n'est plus une exigence de l'architecture fondamentale. Le doublement auxiliaire doit être interprété comme représentation/constraint device, pas comme deux dynamiques Einstein indépendantes.

## 11. Jauge parentale

Un seul groupe Diff/Lorentz parent. Les reconstructions doivent être equivariantes. Le map état-dépendant des lapse/shift vers chaque metric branch doit former le morphisme d'algebroïde HDA requis.

Le parent doit avoir une seule contrainte scalaire :

\[
H_{BJ}[N]
=H_G[z;N]+C_+[z,\psi_+;N]+C_-[z,\psi_-;N],
\]

avec les branch lapse/shift pullbacks inclus dans `C_±`.

## 12. Frontière actuelle

Construire le grading operator linéaire complet `P_-` sur :

1. TT radiatif ;
2. scalar/Newtonian/Bardeen ;
3. vector/angular momentum ;
4. charges ADM/Bondi ;
5. gauge directions.

Benchmarks :

\[
\Phi_-=-\Phi_+,
\qquad
(M,J)\mapsto(-M,J),
\]

plus le radiative TT benchmark.

Puis construire `c2,r2` complets et tester le **single scalar constraint/HDA**. C'est désormais la vraie frontière classique.