# Derivation log

Ce fichier consigne les équations structurantes. Pour les détails historiques, voir `research/derivations/`.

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

Les contraintes fixent scalar/longitudinal ; l'évolution peut forcer un TT common sans nouvelle donnée homogène indépendante.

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

Sous équivariance, Gauss/Lorentz diagonal et Diff spatiales préservent le graphe de reconstruction.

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

donc `S_2^{TT}|_{res}=0`.

## D-018 — No-go finite-jet local via vertex cubique

Une identité bilinéaire finite-jet locale annulant le common TT tuerait l'amplitude complexe Einstein `M3(--+)`, contradiction.

## D-019 — Route pseudodifférentielle et zero mode

\[
\boxed{F_2^{TT}=-S_2^{TT}/D}
\]

hors zero mode. Le corner `K=0` porte charges/memory/backreaction DC.

## D-020 — Second-order gauge completion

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

alors `S_m[F_X^*hat g,F_X^*hat psi]=S_m[hat g,hat psi]`; la partie pure-frame est Noether-triviale.

## D-023 — Internal minus Diff no-go

\[
[-\mathcal L_\xi,-\mathcal L_\eta]
=\mathcal L_{[\xi,\eta]}
\neq-\mathcal L_{[\xi,\eta]}.
\]

## D-024 — Deck pushforward

\[
\boxed{\tau_*[\xi,\eta]=[\tau_*\xi,\tau_*\eta].}
\]

## D-025 — Geometric pull-over

\[
\rho_{\sigma,z}(N,N^i)=Nn_\sigma+N^ie_i^{(\sigma)},
\qquad
\boxed{\Phi_{-,z}=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.}
\]

## D-026 — Associated deck + fiber bundle

\[
\boxed{\mathcal E_{met}=\widetilde M\times_{Z_2}(\mathrm{Met}\times\mathrm{Met}).}
\]

Une section equivariant satisfait `Gtilde(tau x)=S Gtilde(x)`; le même `z` paramètre les deux outputs.

## D-027 — Pure deck insuffisant

Si `g_-=tau^*g_+` sans fiber twist, les deux métriques sont isométriques.

## D-028 — Folded linear source

\[
D(\tau^*\hat g_-)_{0}=L\circ J_1,
\qquad J_1=I-2P_-.
\]

\[
\boxed{\mathcal J_z^{(1)}=\frac12L^\dagger(\Pi_++J_1^\dagger\tau^*\Pi_-).}
\]

Sur un bloc odd : `Pi_+-tau^*Pi_-`.

## D-029 — Asymptotic PT grading

\[
\boxed{\tau_*P_\mu=-P_\mu,\qquad \tau_*J_{\mu\nu}=+J_{\mu\nu}.}
\]

## D-030 — Kerr under deck/JSG

\[
\boxed{(M,a)\to(-M,-a)}
\]

et donc `J=Ma -> J`.

## D-031 — Retarded variational adjoint

Un readout retarded produit un adjoint advanced dans une action ordinary same-orientation. Avec feuilles de temps opposé, le retarded propre minus peut se replier en advanced plus ; le no-go doit donc être restreint à la prescription same-orientation.

## D-032 — Physical K-dependence and symplectic correction

\[
\boxed{P^{ij}=\pi_G^{ij}+\mathcal A_+^{ij}+\mathcal A_-^{ij}.}
\]

\[
\boxed{\Omega_{mix}=\delta\int(\mathcal A_+^{ij}+\mathcal A_-^{ij})\delta q_{ij}.}
\]

## D-033 — 2PM DOF under deck/fiber

Tous les coefficients `c_n,r_n` sont des fonctionnels du même parent state `z`; le packaging deck/fiber n'ajoute aucune paire canonique gravitationnelle.

## D-034 — Oriented Green common/relative split

Avec source 3PM odd `S_3`, feuille plus retarded et feuille minus own-time-retarded repliée advanced :

\[
h_3^+=G_RS_3,\qquad h_3^-=-G_AS_3,
\]

\[
\boxed{C_3=\tfrac12(G_R-G_A)S_3,\qquad R_3=\tfrac12(G_R+G_A)S_3.}
\]

Au 2PM even, les rôles causal/time-symmetric sont échangés.

## D-035 — Operator-valued fiber grading

Un signe scalaire global échoue. Le minimum linéaire est

\[
\boxed{\Gamma_1=I-2P_{odd}.}
\]

Avec

\[
\mathcal K_\Gamma=\frac12[(x+i0)^{-1}I+(x-i0)^{-1}\Gamma],
\]

le bloc even donne `PV(1/x)` et le bloc odd `-i pi delta(x)`.

## D-036 — Reduced symplectic/JSG bridge

PT/deck :

\[
T_{PT}(Q,P)=(UQ,-UP),\qquad T_{PT}^*\Omega=-\Omega.
\]

Fiber odd : `S_fib(Q,P)=(-Q,-P)` symplectique. Après fold :

\[
\boxed{Q_-=-Q_+,\qquad P_-=+P_+.}
\]

Avec opposite sheet orientation :

\[
\boxed{P_-^\mu=-P_+^\mu,\qquad J_-^{\mu\nu}=+J_+^{\mu\nu}.}
\]

## D-037 — Bondi hard fold

Sous `v=-u`, hard shear odd implique news even. Le hard Ashtekar-Streubel fold est anti-symplectique et le news norm reste positif. Le Bondi flux est positif dans le futur propre de chaque feuille.

Le terme `N_AB N^AB` réfute une masse Bondi géométrique odd coefficient par coefficient ; fixed-soft-frame, le pattern odd/even/odd passe jusqu'au 3PM.

## D-038 — BMS hard/soft split

PT-conjugated supertranslation :

\[
\boxed{\alpha f=-\mathcal A^*f.}
\]

BMS equivariance force : hard shear odd, Goldstone soft even, memory even. Le hard block est anti-Poisson et le soft block Poisson ; une map globale canonique/anti-canonique PT/JSG sur le minimal extended BMS phase space est impossible.

## D-039 — Standard-QFT Janus trilemma

- positive-energy species + manual opposite spin-2 coupling : incompatible avec Weinberg universality ;
- actual backward-common-energy minus kets : spectral condition/vacuum stability échouent ;
- JSG `P odd/J even` n'est pas une standard Wigner symmetry generator grading sur un Hilbert positive-energy non trivial.

## D-040 — Two-boundary sign cancellation

Pour un process ket-bra :

\[
\mathcal L[z]=H_+[g_+[z]]^L-H_-[g_-[z]]^R.
\]

Donc

\[
\delta_z\mathcal L=(Dg_+)^\dagger T_+^L-(Dg_-)^\dagger T_-^R.
\]

Avec `Dg_-=-Dg_+` :

\[
\boxed{\delta_z\mathcal L\propto T_++T_-}
\]

au lieu de la source Janus relative.

## D-041 — Minimal process / Stinespring edge

Un process positif minimal sur seulement `H_+,H_-` retombe sur state ket-ket ou channel ket-bra. Un hidden edge lisse autour d'un canal unitaire a tangent

\[
V_1=A\otimes|0\rangle+B\otimes|1\rangle,\qquad A+A^\dagger=0,
\]

mais après trace :

\[
\boxed{\frac{d\mathcal E_z}{dz}\Big|_0(\rho)=-i[K,\rho].}
\]

Le tangent réellement entangling `B` n'agit pas au premier ordre ; la réparation linéaire exige donc un nouveau vertex direct ou un vrai edge DOF/nonunitary process.

## D-042 — Scalar constraint as moment-map problem

Pour un readout time-local `K`-dependent :

\[
P=\pi_G+\mathcal A_++\mathcal A_-.
\]

En variables canoniques :

\[
\boxed{H_G[N;q,P-\mathcal A]}
\]

et donc, au premier ordre en `A`,

\[
\boxed{
H_{mix}^{(1)}[N]
=-\left\langle\frac{\delta H_G[N]}{\delta P},\mathcal A_++\mathcal A_-\right\rangle.
}
\]

Dans la convention ADM standard :

\[
\boxed{
H_{mix}^{(1)}[N]
=-\int d^3x\,\frac{4\kappa N}{\sqrt q}
(P_{ij}-\tfrac12q_{ij}P)(\mathcal A_+^{ij}+\mathcal A_-^{ij}).
}
\]

La fermeture doit inclure simultanément descriptor reaction + symplectic/Legendre reaction.

## D-043 — Integrability falsifier for the parent scalar

Sur le phase space corrigé, définir

\[
\boxed{\alpha_N:=\iota_{X_N^{diag}}\Omega_{BJ}.}
\]

Une scalar constraint `H_BJ[N]` existe localement seulement si

\[
\boxed{\delta\alpha_N=0}
\]

modulo contraintes de jauge et termes de bord contrôlés. Un résidu compact-support physique non nul après toutes les corrections est un no-go direct avant même le calcul `\{H,H\}`.

## D-044 — Exact bivariation leaves

L'exacte règle 2015 sur les inverses s'intègre en

\[
\boxed{g_+^{-1}+g_-^{-1}=Q_0.}
\]

Une feuille avec `Q_0` fixe non nul n'est pas invariante sous la Diff diagonale complète. La famille peut être rendue covariante seulement en faisant transformer `Q_0` comme background/spurion, ou en promouvant `Q_0[z]`, ce qui réintroduit un common readout dynamique.

## D-045 — Exact Eq.(14) fixes un common 2PM

Autour de `gbar`, si

\[
g_+=gbar+\epsilon h+\epsilon^2a+\cdots,
\]

alors la feuille exacte impose

\[
g_-=gbar-\epsilon h+\epsilon^2(2hgbar^{-1}h-a)+\cdots.
\]

Donc

\[
\boxed{C^{(2)}=hgbar^{-1}h.}
\]

## D-046 — 2PM TT scalar mismatch of exact bivariation

Pour `h_xx=H(z), h_yy=-H(z)`, `p=0` :

\[
R^{(2)}[h,h]=2HH''+\frac32(H')^2,
\]

\[
R^{(1)}[h^2]=-4[(H')^2+HH''].
\]

Deux contraintes scalaires Einstein de vide + exacte Eq.(14) exigeraient

\[
R^{(1)}[h^2]+R^{(2)}[h,h]=0,
\]

mais

\[
\boxed{-2HH''-\frac52(H')^2\neq0}
\]

génériquement.

## D-047 — Corrected common reflection passes scalar 2PM

Pour

\[
q_\pm=\delta\pm\epsilon h+\epsilon^2c,
\qquad
p_-^{(1)}=p_+^{(1)}=p^{TT},
\]

les deux contraintes scalaires ADM coïncident à 2PM :

\[
\boxed{R^{(1)}[c]=p^{ij}p_{ij}-R^{(2)}[h,h].}
\]

Cette équation ne fixe que la projection scalaire de `c`; `c^{TT}` reste dans le noyau et doit être fixé par l'évolution/invariant graph/bord sans nouvelle paire homogène. Pour `H=A cos(kz)`, ansatz `c_ij=f delta_ij`, le mode non nul est

\[
\boxed{f_{2k}=\frac{7A^2}{32}\cos 2kz,}
\]

alors que le mode DC requiert des données globales/charges/bord.

## D-048 — Embedding-groupoid deck

La relation globale correcte est une famille entre fibres d'embeddings,

\[
\boxed{R_{\tau i}R_i=I},
\qquad
\boxed{R_jU_{j\leftarrow i}=U_{\tau j\leftarrow\tau i}R_i}.
\]

Le représentant `t<->-t` n'est qu'un chart particulier de cette naturalité.

## D-049 — Parametrized clock autonomization

Pour une famille anti-symplectique `J_t`, sur `T*R x P` :

\[
\mathcal C=p_t+H_t(z),
\]

\[
\boxed{\widetilde J(t,p_t,z)=(-t,p_t+H_t(z)-H_{-t}(J_tz),J_tz)}.
\]

Alors `C o J~=C`, `J~*Omega~=-Omega~`, `J~^2=I`; une paire clock + une contrainte first-class n'ajoute aucun DOF physique.

## D-050 — Holst normal-equivariance defect

Pour un coframe readout `E_sigma[E,K]` :

\[
\boxed{
\mathfrak E_{\sigma,N}
=D\mathcal E_\sigma[X_N]
-\mathcal L_{\rho_{\sigma,z}(\Phi_\sigma N)}\mathcal E_\sigma
-\lambda_{\sigma,N}\cdot\mathcal E_\sigma.
}
\]

Une physical compact-support component non absorbable par Gauss/Diff est un no-go.

## D-051 — Maurer-Cartan reaction identity

Pour une deck family intégrée, le reaction Hamiltonian `K_u` satisfait

\[
\boxed{
\delta_uK_v-\delta_vK_u+\{K_u,K_v\}=K_{[u,v]}+c_\partial.
}
\]

Pour deux normals, `[N,M]` produit le tangential HDA shift `beta`.

## D-052 — Raw curvature falsifier

Pour un candidat non présupposé intégrable :

\[
\boxed{
\widehat{\mathfrak F}_{N,M}
=\delta_N\widehat K_M-\delta_M\widehat K_N
+\{\widehat K_N,\widehat K_M\}-\widehat K_\beta.
}
\]

`P_phys Fhat != 0` en compact support est un no-go local décisif.

## D-053 — Matter-stress York drift

Pour un clock York gravity-only au fond flat time-symmetric avec deux KG :

\[
\boxed{
\delta_NT_Y
=N-\frac\kappa2\Delta^{-1}[N(S_+{}^i{}_i+S_-{}^i{}_i)]+\cdots.
}
\]

Le clock gauge reçoit le stress spatial en somme même si la source physique odd est `T_+-T_-`.

## D-054 — Stress-degeneracy clock no-go

A `(rho,j)` fixes, des données KG font varier `S_ij` sur le full local symmetric tensor space. Pour gravity-only `T`,

\[
\{T,H_m[N]\}
=\frac12\int N\sqrt q\,\frac{\delta T}{\delta\pi^{ij}}S^{ij}.
\]

Universal unit-clock force `delta T/delta pi=0`, incompatible avec `{T,H_G[N]}=N` au background `pi=0`.

## D-055 — Induced readout Poisson kernel

\[
\boxed{\Pi_{\sigma\tau}:=\{q_\sigma,q_\tau\}_G.}
\]

Pour minimal matter,

\[
\boxed{
\mathcal A_{+-}[N,M]
=\langle\mathcal E_+,(N\Pi_{+-}M-M\Pi_{+-}N)\mathcal E_-\rangle.
}
\]

Stress polarization à `(rho,j)` fixes isole ce terme de toute gravity-only descriptor reaction.

## D-056 — Common `C_2` mixed/self brackets

Pour

\[
q_\pm=q_0\pm Q+C_2[Q,P]+\cdots,
\qquad A=D_PC_2,
\]

\[
\boxed{\Pi_{+-}=A+A^T},
\]

alors que les self brackets voient `A-A^T` à signe près selon la feuille. HDA separable force les parties stress-visible nonlocales à disparaître.

## D-057 — Principal-symbol 2PM contradiction

La vacuum scalar relation

\[
R^{(1)}[C_2]=P^2-R^{(2)}[Q,Q]
\]

donne après variation en `P`

\[
\boxed{R^{(1)}[D_PC_2\,\delta P]=2P:\delta P.}
\]

Un `D_PC_2` order-zero ne peut transformer sous l'opérateur second-order `R^(1)` en une multiplication order-zero pour tout high-frequency `delta P`; le principal symbol force `D_PC_2=0`, contradiction pour `P!=0`.

## D-058 — Regular auxiliary Dirac invariant

Pour une reduced Poisson tensor régulière

\[
\Pi_D=\Pi_0+\Pi_1+\cdots,
\]

la first correction `Pi_1` entre deux linear configuration readouts contribue antisymétriquement. Donc

\[
\boxed{\operatorname{Sym}\Pi_{+-}^{(1)}=EA^*+AE^*}
\]

est invariant sous le regular pure-gravity auxiliary Dirac repair à cet ordre. La symétrie du quadratic momentum kernel empêche une nonlocalité purement skew.

## D-059 — One-parent configuration-only escape

Si la deuxième generic vacuum Einstein readout equation est abandonnée et

\[
\boxed{D_Pq_+=D_Pq_-=0},
\]

alors

\[
\boxed{\{H_+[N],H_-[M]\}_G=0}
\]

et les gravity-induced self matter brackets vanish. Le mixed stress obstruction disparaît dans le hard bulk.

## D-060 — Benchmark-submanifold lemma

Pour une parent solution family `g_+(lambda)` et une involution `iota` des paramètres :

\[
\boxed{g_-(lambda)=g_+(iota lambda)}.
\]

Aucune donnée de Cauchy minus indépendante n'est ajoutée. Si les deux membres de la famille sont vacuum GR, les deux readouts sont Einstein vacuum sur cette sous-variété sans que deux equations fondamentales soient imposées.

## D-061 — Inverse-soldering anti-cotangent lift

Pour positive symmetric `s` :

\[
q_-=s q_+^{-1}s,\qquad A=q_+^{-1}s,
\]

\[
\boxed{\pi_-=A^{-1}\pi_+A^{-T}}.
\]

Alors

\[
\boxed{R_s^2=I,\qquad R_s^*\Omega=-\Omega}.
\]

## D-062 — DeWitt kinetic matching

\[
\boxed{
\pi_-^{ij}\pi^-_{ij}-\frac12\pi_-^2
=
\pi_+^{ij}\pi^+_{ij}-\frac12\pi_+^2.
}
\]

Avec

\[
J_s=\sqrt{\det q_-/\det q_+},
\]

\[
\boxed{\mathcal T_-=J_s^{-1}\mathcal T_+},
\qquad
\boxed{N_-=J_sN_+}.
\]

Le défaut GR restant est

\[
\boxed{\mathcal V_s[q]=J_s^2R[q_-]-R[q_+]}.
\]

## D-063 — Exact inverse-soldering matter source

Pour spacetime inverse soldering à `s` fixe sur la physical variation :

\[
\boxed{T_{eff}=T_+-JAT_-A^T}.
\]

Au common background `A=I,J=1` :

\[
\boxed{T_{eff}^{(1)}=T_+-T_-}.
\]

## D-064 — Pure-gauge soldering transport no-go

Après exact kinetic matching le Hamiltonian defect est configuration-only, donc le required deck reaction a `X_Kq=0`. Or varying positive symmetric `s` donne

\[
Y^q=\dot s q^{-1}s+s q^{-1}\dot s.
\]

Avec `M=q^{-1/2}s q^{-1/2}>0`, `D=q^{-1/2}\dot s q^{-1/2}` :

\[
Y^q=0\iff DM+MD=0\iff D=0.
\]

Donc `dot s=0`, puis naturality exigerait `V_s=0`, fausse génériquement (déjà conformal benchmark).

## D-065 — Dynamic soldering tautology

Pour toute paire positive `(q,qbar)`, l'unique positive symmetric solution de

\[
qbar=s q^{-1}s
\]

est

\[
\boxed{s=q\#qbar
=q^{1/2}(q^{-1/2}qbar q^{-1/2})^{1/2}q^{1/2}}.
\]

Donc l'existence d'un `s` dynamique ne sélectionne aucun second readout. Le vrai objet à construire est `q_-=F_X[q_+]`.
