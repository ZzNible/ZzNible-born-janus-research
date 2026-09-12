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

## D-066 — Same-parameter inverse-soldering reversing lapse

Pour l'anti-symplectic deck `R_s`, la conjugaison same-parameter du flow impose

\[
\boxed{N_-=-J_sN_+}
\]

et non `+J_sN_+`. Le defect résiduel est purement configurational :

\[
\boxed{\mathcal D_s[N;q]=\frac1{2\kappa}\int N\sqrt q\,[J_s^2R[q_-]-R[q]].}
\]

Un witness TT montre qu'il est génériquement non nul.

## D-067 — Cross-Moller deck

Avec Møller maps symplectiques `W_in,W_out` et grading libre anti-symplectique `R_0` :

\[
\boxed{\mathscr J_{+-}=W_{out}R_0W_{in}^{-1}},
\qquad
\boxed{\mathscr J_{-+}=W_{in}R_0W_{out}^{-1}}.
\]

Alors

\[
\boxed{\mathscr J_{-+}\mathscr J_{+-}=I}
\]

et le doubled-sheet exchange est une involution exacte sans demander `R_0SR_0=S^{-1}`.

## D-068 — Moller action and off-shell ambiguity

Pour

\[
S_{BJ}=S_G[g]+S_m^+[g,\psi_+]+S_m^-[\widehat J[g],\psi_-],
\]

\[
\boxed{\frac{\delta S}{\delta g}=E_G+\Pi_++(D\widehat J)^\dagger\Pi_-.}
\]

Au hard vacuum, `D Jhat=-I` donne `T_+-T_-`. Mais

\[
\widehat J_A=\widehat J_0+A E_G
\]

partage le même deck on-shell : la donnée scattering seule ne fixe pas l'extension off-shell.

## D-069 — Residual intertwining selection

Sur quotient réduit :

\[
\boxed{\bar E\circ\bar J=\Gamma_E\circ\bar E.}
\]

Sur hard odd :

\[
\boxed{\bar E(\bar Jq)=-\bar E(q).}
\]

Même residual intertwining + mêmes cross-boundary data + unicité Møller locale sélectionnent `J` modulo Diff.

## D-070 — First Moller nonlinear term and KG cross kernel

Avec

\[
E_G[h]=Dh+\frac12B(h,h)+\cdots,
\qquad G_S=\frac12(G_R+G_A),
\]

\[
\boxed{\widehat J(h)=-h-G_SB(h,h)+O(h^3).}
\]

Pour deux sources gelées :

\[
\boxed{h_2^{+-}=-G_SB(G_Sj_+,G_Sj_-).}
\]

Pour KG minimal :

\[
\boxed{Dh_{2,KG}^{+-}=-B(A,C)-U_+C+U_-A.}
\]

Le cross effective action est

\[
\boxed{S_{eff,+-}^{(2)}=\langle j_+,G_Sj_-\rangle.}
\]

## D-071 — Two-boundary variational cost

Pour une action réelle quadratique `I[J]=1/2<J,KJ>`, seule la partie symétrique intervient :

\[
\boxed{K\mapsto\frac12(K+K^\dagger).}
\]

Donc `K=G_R` donne

\[
\boxed{G_S=\frac12(G_R+G_A)}.
\]

Le raw Møller action est intrinsèquement time-symmetric/two-boundary à ce niveau.

## D-072 — Lagrangian scattering graph and DOF

Boundary phase space :

\[
\Omega_\partial=-\Omega_{in}+\Omega_{out}.
\]

Pour scattering symplectique `S` :

\[
\boxed{\Lambda_S=\{(a,Sa)\}}
\]

est Lagrangien, donc

\[
\boxed{\dim\Lambda_S=\dim\mathcal P_{GR}}.
\]

Pas de second graviton hard caché par les deux frontières.

## D-073 — Neutral-pair graviton Hessian

Pour

\[
\boxed{j_+=j_-=j},\qquad C=G_Sj,
\]

le background parent linéaire s'annule mais

\[
\boxed{P_{neutral}=D+U_++U_- -2B(C,\cdot).}
\]

Frozen source :

\[
\boxed{P_{neutral}^{frozen}=D-2B(C,\cdot).}
\]

et

\[
\boxed{D-2B(C,\cdot)=P_{GR}[\eta-2C]+O(C^2).}
\]

## D-074 — Neutral spherical tensor benchmark

Pour un weak compact spherical source de masse `M` par secteur, le Hessien effectif extérieur correspond à un weak Schwarzschild de

\[
\boxed{M_{eff}=2M}.
\]

Le Regge-Wheeler axial potential et le Zerilli exterior potential sont positifs dans le régime faible contrôlé ; aucun growing/zero-boundary hard axial mode ni exterior-only polar instability n'apparaît à cet ordre.

## D-075 — Exact KG packet versus Floquet

Un finite-energy free KG packet est non périodique génériquement. Si les coefficients hard du pump satisfont `c(t)->0`, alors

\[
\lambda_+\le\limsup_{t\to\infty}\frac1t\int_0^tc(s)ds=0.
\]

Le bon objet est une finite Bogoliubov/scattering map, pas un eternal Floquet exponent.

## D-076 — Full KG Schur complement

Pour un secteur :

\[
P_{1,eff}=D+K-VL^{-1}V^\dagger.
\]

Pour deux backgrounds KG identiques neutres :

\[
\boxed{P_{N,eff}=D+2K-2VL^{-1}V^\dagger}
\]

et donc

\[
\boxed{P_{N,eff}-D=2(P_{1,eff}-D).}
\]

## D-077 — Corrected scalar-graviton threshold kernel

La formule primaire vérifiée porte `kappa^2/16`. Au seuil non relativiste :

\[
\boxed{|\mathcal M_{GR}^{++}|=\frac{\kappa^2m^2}{2}},
\qquad
\boxed{|\mathcal M_N^{++}|=\kappa^2m^2=32\pi Gm^2}.
\]

L'ancienne valeur `128 pi G m^2` est réfutée.

Le ratio d'hélicités reste

\[
\boxed{\frac{|\mathcal M_N^{-+}|}{|\mathcal M_N^{++}|}=\left(\frac p m\right)^4\sin^4\theta.}
\]

## D-078 — Classical symplectic Bogoliubov normalization

Pour hard TT canonique :

\[
u_{k\lambda}=\frac{\epsilon^{(\lambda)}}{\sqrt{2\omega(2\pi)^3}}e^{-i\omega t+i\mathbf k\cdot\mathbf x}.
\]

Pour `S^(2)=1/2<h,Dh>+1/2<h,Vh>` :

\[
\boxed{\beta_{\lambda'\lambda}(k',k)=-i\int d^4x\,u_{k'\lambda'}Vu_{k\lambda}.}
\]

Pour Fourier-normalisation locale :

\[
\boxed{\beta=-\frac{i}{2\sqrt{\omega\omega'}}\widetilde V^{norm}(\omega+\omega',\mathbf k+\mathbf k').}
\]

## D-079 — Reciprocity and matched packets

Pour Hessien réel symétrique :

\[
\boxed{\beta_{12}=\beta_{21}}
\]

modulo phases d'hélicité. Pour kernel compact packet-restricted :

\[
\boxed{\max_{\|f\|=\|g\|=1}|\beta[g,f]|=s_{max}(\beta).}
\]

Les singular vectors donnent les matched packets optimaux.

## D-080 — Gaussian KG beta operator

Pour

\[
a_\sigma(\mathbf p)=N_\sigma e^{-p^2/(4\sigma^2)},
\qquad
N_\sigma^2=\frac{A^2}{(2\pi)^{3/2}\sigma^3},
\]

le leading equal-helicity beta kernel nonrelativiste est

\[
\boxed{
\beta_{++}(\mathbf k,\mathbf k')
=-i\frac{\kappa^2N_\sigma^2m}{16\pi}\rho\,
\exp\left[-\frac{m(\omega+\omega'-2m)}{2\sigma^2}\right]
\Theta(\rho^2)
}
\]

avec

\[
\boxed{\rho^2=m(\omega+\omega'-2m)-\frac{|\mathbf k+\mathbf k'|^2}{4}.}
\]

## D-081 — Reduced singular-value asymptotics

Après angular reduction et scaling `k=m+sigma u`, `epsilon=sigma/m`, le radial operator se factorise :

\[
\boxed{\mathcal B_0=s_0K_\epsilon},
\qquad
\boxed{s_0=\frac{\kappa^2A^2\sigma^2}{4\pi}.}
\]

Sur smooth compact tests :

\[
\boxed{(K_\epsilon F)(u)\to e^{-u^2/2}F(-u).}
\]

Donc

\[
\boxed{\|K_\epsilon\|_{op}\to1}
\]

et

\[
\boxed{s_{max}^{++}=\frac{\kappa^2A^2\sigma^2}{4\pi}[1+o(1)]}.
\]

## D-082 — Energy form and weak-pump falsifier

Avec énergie totale neutre

\[
E_{tot}=2mA^2[1+O((\sigma/m)^2)],
\]

\[
\boxed{s_{max}^{++}=\frac{4GE_{tot}\sigma^2}{m}[1+o(1)].}
\]

Sous `a->eta a` :

\[
\boxed{s_{max}=O(\eta^2).}
\]

Le scénario `s_max=O(1)` à amplitude matière arbitrairement faible est donc réfuté dans le hard first-Born Gaussian regime.
## D-083 — Exact relative-log reduction of published fixed-era FLRW

With `A=sqrt(ab)`, `q=(1/2)log(a/b)` and `H=dot A/A`, the identity

`q_ddot = (1/2)(a_ddot/a-b_ddot/b)-2H q_dot`

gives from the published matter equations

`q_ddot+2Hq_dot = -CE A^(-3) cosh(3q)`,

and from the source-audited 2021 radiation equations

`q_ddot+2Hq_dot = kappa_R A^(-4) cosh(4q)`.

Correction: the earlier `A^-2 cosh(2q)` expression used the discrepant 2025 printed `a a_ddot=-CE` law, already known not to be equivalent to the 2021 radiative system.

Status: `PROVED_HERE`.

## D-084 — Symmetric-locus dichotomy

At `q=q_dot=0`, nonzero signed `E` gives direct relative acceleration, so the fixed-era symmetric locus is not an equilibrium. For `E=0`, `A^2 q_dot=const`; no negative quadratic source coefficient is generated.

Status: `PROVED_HERE`.

## D-085 — Primordial instability target relocated to variable-constants parent Hessian

The 2025 source states a fully symmetric precursor and an exponential instability in the variable-constants regime, but supplies no relative Hessian. The next calculation must derive the reduced physical odd kinetic norm and Hessian from the one-parent Cartan/Holst source-target system; the generalized scaling laws alone underdetermine them.

Status: source statement `SOURCE_JANUS`; completion mechanism `CONJECTURE`.

## D-095 — Variable-constants relative generalized-gauge rank-one tangent

After source audit, the coherent logarithmic relative constitutive direction is `v_rel=2w deltaQ`, with `w=(-1/2,-1,1,3/2,1/2,3/2,1)` for `(c,G,m,h,e,t,mu0)`. The 2025 printed `2/3` entries for `h,t` are internally inconsistent.

## D-096 — Constrained Schur instability threshold

For `H2=x^TKx/2+x^TLy+y^TMy/2`, regular elimination gives `M_red=M-L^TK^-1L`. Under `K>0`, this lowers the potential quadratic form. In one mode, `B_eff=M-L^2/K`; instability requires `L^2>KM` together with a healthy physical kinetic coefficient.

## D-097 — Relational Jacobi amplifier

On the exact reduced radiation pair `(D,tau)`, deck parity permits `Q_rel=D f1(tau)+O(D^3)`. A generic linear relational law `Q_rel'=alpha Q_rel+beta D` gives `f1'=alpha f1+beta`, so `G=exp(int alpha)` is the direct amplification diagnostic without a new homogeneous canonical pair.

## D-098 — Fixed-radiation baseline and junction target

For `a_+^2=u^2+D`, `a_-^2=u^2-D`, `Q_rel=(1/4)log((u^2+D)/(u^2-D))=D/(2u^2)+O(D^3)`. Thus the classical radiation sensitivity is algebraic. A no-surface-layer transition requires continuity of `Q_rel` and its normal derivative, fixing the outgoing boundary data for any proposed primordial amplifier.

## D-099 — Operational log-time ambiguity

The coherent source law `t_hat proportional a^(3/2)` implies `a/a*=exp(2 nu/3)` for `nu=log(t_hat/t_hat*)`. Thus a power law in the source time scale becomes exponential in the operational logarithmic clock. A physical primordial instability must therefore be defined through the reduced Jacobi/linear-flow map in a specified relational clock rather than by exponential wording alone.

## D-100 — Source audit correction of 2025 generalized-gauge exponents

The 2025 print `t_hat,h_hat proportional a^(2/3)` is internally inconsistent. From `a proportional c_hat t_hat` and `c_hat proportional a^-1/2`, one gets `t_hat proportional a^(3/2)`; the orbital clock independently gives `p proportional a^(3/2) proportional t_hat`. Appendix Eq. (31) then gives `h_hat proportional a^(3/2)`. This matches the 2021 generalized-gauge derivation. Consequently `Q_rel=(1/3)(nu_+-nu_-)` for `nu=log t_hat`, not `3/4`.

## D-101 — Relative generalized-gauge kernel theorem

If each own-sheet equation is invariant under the coherent generalized-gauge scaling, the scaling tangent is a Jacobi zero mode. If the cross-coupling is separately invariant under both sheet scalings, the relative tangent `(v,-v)` is also a zero mode. Therefore a physical primordial amplifier in this class requires breaking the product scaling to a diagonal/common scaling.

## D-102 — Minimal projective relative invariant

For isotropic inverse-coframe soldering, `K=-2 A^-1 sinh(q) I_3`, hence `Irel=(A^2/12)tr(K^T K)=sinh^2 q`. A deck-even potential begins `U_rel=mu(C) q^2+...`, so the missing physical sign is exactly the sign of `mu(C)` after constraint reduction. Inverse-coframe kinematics alone does not select it.

## D-103 — CITV 2007 odd Jacobi branch and singular-origin nonuniqueness

Linearizing the source equations `R_+^2 R_+''+1-R_+^3/R_-^3=0`, `R_-^2 R_-''+1-R_-^3/R_+^3=0` around `R_+=R_-=vx` with `R_+=R exp q`, `R_-=R exp(-q)` gives `q''+2q'/x-6q/(v^3x^3)=0`. The exact solutions are modified-Bessel branches. The `K_1` branch behaves `x^-1/4 exp(-mu/sqrt x)`, is finite-action in a simple self-adjoint quadratic representative, and is flat at the singular origin; its amplitude is not fixed even by a C-infinity zero jet.

## D-104 — Matching-sign no-go for direct 2007-to-2021 identification

For the regular 2007 branch `F_K=x^-1/2 K_1(mu/sqrt x)`, `x F_K'/F_K=(z/2)K_0(z)/K_1(z)>0`. The audited expanding radiation sensitivity has `f1_rad=1/(2u^2)` with `u f1_rad'/f1_rad=-2`. Therefore no same-orientation monotone time map can make a nonzero regular 2007 branch C1-match the 2021 radiation fold. The 2007 instability is a valuable sign benchmark, but not the complete primordial-to-radiation interpolation.

## D-105 — Determinant-ratio primordial selector and scale-weight condition

For `Phi=(1/6)log(nu_+/nu_-)` and `nu_0=sqrt(nu_+nu_-)`, the candidate `S_V=int nu_0 mu Phi^2` is deck-even and diagonal-Diff covariant. Under common generalized scaling `e_sigma->Omega e_sigma`, covariance requires `mu->Omega^-4 mu`. The 2007 Jacobi matching independently gives `mu_2007=-3A^-4`, exactly this scale weight. Positive own-sheet barotropic matter does not generate the negative Hessian: its direct relative curvature is nonnegative. In the exponential trace/TT split the determinant selector is exactly blind to pure traceless TT at primitive level. The unresolved problem is to derive the weight-minus-four coefficient from the constrained/source-target sector and verify the scalar/HDA bracket after elimination.
## D-106 — Exact half-density form of the old relative potential

The CITV-2007 relative profile can be written covariantly as `nu0[1-cosh(sigma/2)]`, with `sigma=log(nu_+/nu_-)`. Algebraically this is exactly `-(1/2)(sqrt(nu_+)-sqrt(nu_-))^2`, the negative arithmetic-geometric-mean deficit of the two four-volume densities. This explains the old half-angle profile without a TT-sensitive Frobenius norm.

## D-107 — Ultralocal determinant potential HDA pass

For a parent scalar deformation `V[N]=int N v(q)` with `v` ultralocal in configurations and independent of momenta/spatial derivatives, `VV=0` and the `C0V+VC0` cross contribution is proportional to `NM-MN`, hence vanishes. On the enlarged graph master the half-density interaction is of this form; regular second-class graph reduction preserves the surviving first-class algebra.

## D-108 — Weyl compensator is canonically trivial, so it cannot be the physical freezeout switch

For `phi!=0`, `e_tilde=phi e` maps `phi^2 e e R` exactly to ordinary Holst. If the readout graph is scale-equivariant, `nu0 phi^4` and the determinant ratio become independent of `phi` in invariant coframes. Thus `p_phi≈0` is the pure scale-gauge generator and no scalar pole is added. The same theorem refutes a phase boundary defined only by `dot phi=0` or frozen varying constants: a separate gauge-invariant selector is required.
## D-109 — Exact generalized-gauge selector no-go

The source scalings imply `d_h/lambda_C`, `v/c`, `ell_mfp/lambda_C`, and `tau_coll/t_*` are all constant on the exact variable-constants branch. More generally, every dimensionless gauge-invariant algebraic selector is constant along a pure gauge orbit. Therefore these source-motivated ratios can label a matching surface but cannot dynamically cross a threshold while the exact generalized-gauge laws remain valid.

## D-110 — Hessian-inertia freezeout theorem and Schur criterion

For an invariant action, Hessians at regular gauge-related points are connected by congruence and have identical inertia. Thus a physical odd negative direction cannot switch sign under pure generalized-gauge motion. A zero-new-DOF escape is possible if existing matter constitutive data vary transversely and move the reduced Schur matrix `M_eff=M-L^T K^-1 L` through marginality. For `K,M>0`, the invariant threshold is `lambda_max(M^-1/2 L^T K^-1 L M^-1/2)=1`; realization in Born-Janus remains open.
## D-111 — Continuous freezeout implies a marginal odd mode

For positive reduced kinetic coefficient `A(C)>0`, a continuous physical transition from `B_eff<0` to `B_eff>0` necessarily crosses `B_eff=0`; the local linear eigenvalues obey `lambda^2=-A B_eff`, so the crossing contains a marginal odd mode. This gives a concrete candidate mechanism for the required turnover between the growing 2007 benchmark and the decreasing 2021 radiation sensitivity, but its realization from the coefficient-complete parent is still open.
## D-112 — Constrained-Hessian scope correction

For genuine constraints `F_a=0`, the physical second variation at a constrained stationary point is `(D^2H-lambda^aD^2F_a)|ker DF`, not a universal negative Schur complement. The latter is recovered only when the eliminated block is fixed by stationarity of the same Hamiltonian.

## D-113 — Primordial/radiation turnover theorem

For `f''+Gamma f'+Omega^2f=0`, `f>0`, a first turnover from increasing to decreasing has `f'=0`, `f''<=0`, hence `Omega^2>=0`. The 2007-growing to radiation-decreasing matching therefore forces loss of the tachyonic sign before or at turnover; friction alone cannot turn the branch while `Omega^2<0`.

## D-114 — Exact half-density source and action-sign correction

Varying the half-density square gives opposite pure-trace sheet sources and no primitive TT term. A sign audit shows that the CITV-2007 potential is `U=(2/3A)(1-cosh 3q)` while the action contains `-U`; the covariant interaction reproducing the 2007 force is therefore the positive half-density square, not the previously written negative square.

## D-115 — Covariant quartic half-density stabilizer and common-trace obstruction

The minimal derivative-free quartic completion is `V=-kappa d^2/2+lambda kappa d^4/(4nu0)` with `d=sqrt(nu_+)-sqrt(nu_-)`. It yields a bounded double well but, by degree-one homogeneity in the volume densities, any nonzero minimum necessarily sources the common trace mode; a standalone volume potential cannot be purely relative.

## D-116 — Regular `mu:0->2` instability-to-stability corridor

For the existing reduced radiation scalar family, `x>5/(1+sqrt(8Lambda/3))` keeps the auxiliary determinant nonzero and kinetic coefficient positive for every `mu in [0,2]`. Near this threshold `U_mu` changes sign between `mu=0` and `mu=2`, proving existence of a regular marginal crossing without ghost or constraint pole.

## D-117 — Full CITV-2007 natural-Lagrangian metrizability no-go

Solving `nabla G=0` for the nonlinear `(A,q)` source equations gives the complete candidate kinetic metric family. Requiring the non-geodesic force to be a metric gradient makes its curl vanish only for the degenerate zero metric. The exact 2007 nonlinear two-scale-factor system therefore has no regular natural Lagrangian in this class.

## D-118 — Radiation trace no-go and normal-jet escape

For `N_±=N exp(n_2 q^2/2+...)`, `a_±=A exp(±q+s_2q^2/2+...)`, the barotropic matter curvature is `2NPA^-3w[9w^2+n_2-3ws_2]`. A conformal common jet `n_2=s_2` drops out of exact radiation; a negative bare radiation curvature requires the normal anisotropy `Delta_2=s_2-n_2>1` in the current normalization.

## D-119 — Exact generalized-scale tangent kills the radiation chain-rule instability

The coherent source weights imply `g_±=exp(±2q)g0` on the homogeneous relative generalized-scale tangent. The common second jet is proportional to `g0`; exact radiation is traceless, so `T:D^2g=0`. The instability must be transverse to the exact scale orbit.

## D-120 — Source temperature-unit audit

Direct Boltzmann conversion gives `10^12 K ~=86.2 MeV`, whereas `10 TeV ~=1.16x10^17 K`. The source Kelvin scale is hadronic/QCD-like but the printed TeV conversion is wrong by about `1.16x10^5`.

## D-121 — Trace anomaly as stabilizer, not primordial driver

For a conformal common second jet, the new matter term is proportional to `rho-3p`: it is absent in the exactly radiative precursor and can grow only as the medium becomes nonconformal. Its natural Born--Janus role is therefore a candidate stabilizer of a separately generated negative relative curvature.

## D-122 — Local relative-amplitude selector reactivation no-go

The stabilized half-density potential has a nonzero zero that can satisfy a free-boundary energy-matching condition, but any local rule controlled only by `Y=cosh(3q)-1` reactivates near present-day weak vacuum where `Y` is also small. Relative amplitude alone cannot encode the primordial/fixed-era phase memory.

## D-123 — Triple generalized-gauge no-go

Exact generalized-scale motion cannot simultaneously provide a changing dimensionless threshold, change physical Hessian inertia, or source the radiation chain-rule through a conformal common jet. The coupled parent must contain a transverse physical datum or reduce the product scaling to a diagonal one.

## D-124 — Isotropic common-second-jet classification

Given one covariant unit normal, the isotropic algebraic second jet is `q^2[a_2 g+Delta_2 u u]`. Exact radiation removes `a_2` by tracelessness, leaving a single normal-anisotropy coefficient `Delta_2` as the sharp homogeneous chain-rule target.

## D-125 — General-EOS constitutive Hessian

For an isentropic homogeneous EOS `rho=rho(n)` with conserved comoving scalar `n`, the exact matter contribution is `2NV[9((rho+p)c_s^2-p)+n_2 rho-3s_2p]`. For a 4D-conformal common jet this becomes `2NV[9 C_s+c_2(rho-3p)]`, `C_s=(rho+p)c_s^2-p`. At zero chemical potential one may take `n=s` (entropy density), making lattice-QCD EOS data directly usable.

## D-126 — Nonstationary constrained Jacobi scope correction

A primordial FLRW background is a constrained trajectory, not a stationary point. After gauge fixing and reduction, the physical odd perturbation obeys `udot=A(t)u`; the finite-interval invariant is the time-ordered symplectic propagator `Phi=T exp int A dt`, not a pointwise static Hessian sign. The bordered Hessian remains a local ingredient, not the final instability observable.

## D-127 — Lattice-ready marginal equation

If the completion-specific relative term is normalized as `B_rel=-2NV rho kappa(T)`, the general-EOS conformal-jet benchmark gives marginality at `9 Xi_m(T_*)+c_2 Delta_tr(T_*)=kappa(T_*)`, where `Xi_m=(1+p/rho)c_s^2-p/rho` and `Delta_tr=1-3p/rho`. Once `c_2,kappa` are independently derived, this is a falsifiable temperature equation.

## D-128 — Zero-DOF embedding normal is not a primitive physical tensor

The embedding/Stueckelberg normal changes under the first-class refoliation generators. A bare physical common jet `Delta_2 q^2 u u` therefore violates embedding-gauge invariance. A `u u` component may survive only as a gauge-fixed representative of a full FP/reference-leaf second jet whose observer variations cancel.

## D-129 — `Delta_2` chart-dependence and invariant normal class

Quadratic redefinitions `A->A exp(kappa q^2/2)` and `N->N exp(ell q^2/2)` shift `s_2->s_2-kappa`, `n_2->n_2-ell`, so the raw `Delta_2` is not invariant. The invariant common second jet is `D^2E(v,v)` modulo `Im(DE)`, equivalently its constraint-normal second fundamental form after the gauge/constraint geometry is fixed.

## D-130 — Adapted-clock reduction: canonical form versus original gravitational source

The exact reduction of `L=N[Pi(v-1)-h(v)]` gives both `C_can=P_T+h(1)` and `Pi=P_T+h_v(1)`. The previous inference that the first identity makes the source reaction trivial was over-broad. In the original gravitational scalar variable the equation is `Pi+h-h_v=0`. For the projective isotropic extension, `h_v=-(Omega-1)b^3S`, yielding the exact dust/radiation projector source law. Status: algebra `PROVED_HERE`; previous triviality inference `REFUTED`; 3+1 HDA realization `OPEN`.

## D-131 — Constraint-normal source transvection is second-order visible

A first normal coefficient multiplying the reference scalar constraint is invisible in the linear source law but feeds the reduced second-order source after solving the constraint. In `C=(1+epsilon A1)Pi+epsilon H1+epsilon^2H2+...`, one gets `Hphys=epsilon H1+epsilon^2(H2-A1 H1)+...`. This explains why the split-sensitive radiation mismatch first appears at `O(epsilon^2)` while the linear `T_+-T_-` source sign remains correct. Status: `PROVED_HERE`.

## D-132 — Projective transvection HDA covariance

For `U=exp(ad_G)` with `G=int T h_v`, canonicality gives `{UA,UB}=U{A,B}`. Hence a first-class base parent stays first class exactly; if `G` is spatial-Diff invariant the momentum constraint is unchanged and the scalar structure function is canonically transformed. The projective source reaction is therefore not an independent HDA anomaly. Status: `PROVED_HERE` conditional on the base parent.

## D-133 — Regular local auxiliary collapse

If a gravity-only zero-DOF auxiliary satisfies `F(a,K,s)=0`, `F_s!=0`, then `s=S(a,K)` locally and every reduced homogeneous readout belongs to the already-refuted instantaneous `(a,K)` class. A regular local first-order auxiliary does not create a new homogeneous transverse direction. Status: `PROVED_HERE` / NG-145.

## D-134 — Second-class matching is nonpredictive without an independent selector

Given a localizer `C=0`, `D_nC!=0`, the regular graph `log(s/s0)-lambda C=0` can realize any prescribed normal derivative by choosing `lambda`. Therefore matching the Janus radiation jet can be engineered and is not a prediction unless `lambda` is fixed independently by the parent geometry. Status: `PROVED_HERE` / NG-146.
## D-135 — Anchored relational FLRW O(E^2) PASS

Define `R=(1/2)log(a/b)` and `C=(1/2)log(ab/x^2)` on the deck-symmetric weak branch. The stored one-parent dust and radiation constraints reproduce the same first-order odd equation and the same second-order common forcing as the audited Janus targets. With identical anchor data at `T0`, ODE uniqueness gives identical `R,C` through `O(E^2)` on the common regular interval. This is a readout-level relational PASS, not merely a constraint-representative match. Status: `PROVED_HERE`.
## D-136 — Exact finite-amplitude homogeneous projective completion

The synchronized cross-phase endpoint with charge-independent `Delta=0` gives exact radiation `a=sqrt(t^2+D), b=sqrt(t^2-D)` and an exact implicit dust endpoint. Combining this endpoint layer with the distinct projective clock-normal transvection yields the audited dust/radiation source factors and both FLRW histories with one gravitational pair. Status: `PROVED_HERE` in minisuperspace.

## D-137 — Regular scalar representative equivalence and three-layer factorization

Two regular one-scalar minisuperspace constraints with the same zero hypersurface differ locally by a nonzero factor and generate the same unparametrized gauge orbits. This motivates the separation Base constraint/readouts (B), canonical source transvection (T), and on-shell solution deck (D). Status: theorem `KNOWN_THEOREM`/`PROVED_HERE`; exact 3+1 Base remains `OPEN`.

## D-138 — Exact mixed dust+radiation phase completion

Linearity of the projective stress map gives `rho_m+Omega rho_r`. The mixed first integrals `dot a^2=1-A/a-D/a^2`, `dot b^2=1+A/b+D/b^2` have elementary log/square-root phases and admit one generalized Dollard synchronization. Radiation dominates at small scale, dust at large scale, with no sharp ordinary-era reset. Status: `PROVED_HERE` for the homogeneous completion.## D-139 — Exact background + linear TT fibered groupoid

For signed cosmological charges `beta=(A,D)`, the exact synchronized background arrow and the hard TT cross-Moller family combine as `J(beta,xi)=(-beta,W_-beta R0 W_beta^-1 xi)`. The reverse arrow is the inverse and the TT fiber is anti-symplectic. This is an exact finite-amplitude background / linear-TT PASS on the regular cosmological stratum.

## D-140 — Manifest projective source-target 3-form current

With `Lambda=e_-e_+^-1`, internal spatial stress `tau_-` and minus volume form `eta_-`, the projective source transvection is generated by `F3=-tr[tau_-(Lambda-I)] eta_-`, `G=int T F3`. The trace is one-Lorentz invariant and the 3-form is spatial-Diff covariant.

## D-141 — Tubular endpoint/source separation

A boundary/Moller endpoint can be extended off the physical constraint surface by `e(v)^-1=e_+^-1-v Kcal`. The endpoint value `e(1)=e_-` may be global while the independent normal jet `partial_v e|1=e_-Kcal e_-` is local and yields the Janus dust/radiation source map. This is outside the finite-rank boundary no-go hypotheses.

## D-142 — Dynamic anti-symplectic graph inheritance

For a parametrized anti-symplectic involution preserving the constraint ideal, its oriented doubled graph has pullback symplectic form `2 Omega`; graph constraints are second-class, remove the auxiliary copy, and the reduced `1/2` Poisson factor exactly compensates `C_diag=2C`. The diagonal HDA/Gauss/Diff algebra is inherited.

## D-143 — Hard-scalar `O_2` lift and small finite-background continuation

The healthy `mu>3/2` hard-scalar family combines with the explicit zero-DOF local Dirac parent and exact section-map equivariant lift, so there is no scalar HDA/DOF obstruction through `O_2` on the regular nonzero-mode patch. By continuity, auxiliary rank and reduced kinetic signature persist for sufficiently small finite exact Janus charges on compact regular time intervals. The unresolved quantity is the independently selected invariant hard-scalar second jet.
## D-144 — Born-metric normal-graph selector theorem

For opposite first jets `D E_+=L`, `D E_-=-L` and a common even Hessian `B_2`, differentiating the isometric-immersion condition `E_sigma^* G_A=G_B+O(x^2)` gives `T(u,v,w)=G_A(B_2(u,v),Lw)` symmetric in `(u,v)` and antisymmetric in `(v,w)`, hence `T=0`. Thus `B_2` is normal to the physical tangent image. If this is the same normal splitting as the constraint adjoint, the affine solution `B_2=-A^dagger(AA^dagger)^-1J_2+k_2` collapses to `k_2=0`. Status: implication `PROVED_HERE`; existence/physical selection of the required Born/Souriau pairing `CONJECTURE`.

## D-145 — Moller complex structure / Born metric TT PASS and scalar-kernel limit

For a free hard-TT oscillator complex structure `J_0` and Janus reflection `R_0(Q,P)=(-Q,P)`, `J_0R_0=-R_0J_0`. Symplectic Moller transport gives `J_sigma=W_sigma J_0 W_sigma^-1` and `G_sigma=Omega_sigma(.,J_sigma .)`. Hence the cross-Moller deck `W_-R_0W_+^-1` is anti-symplectic and a `G`-isometry. This concretely realizes the Born-metric selector hypothesis on hard TT. It does not constrain `ker L` directions, so a full coupled gravity+matter/constraint complex structure or another independent selector is still required for the scalar modulus. Status: `PROVED_HERE` / NG-151.

## D-146 — Coupled scalar Kähler no-go and complex/para spectral split

A positive compatible complex structure `J` with `[A,J]=0` makes a Hamiltonian generator `A` skew-adjoint for `g=Omega(.,J.)`, hence excludes nonzero real spectrum. The healthy reduced scalar dust+radiation block contains the physical dust pair `s=+-1`, so a single positive Kähler extension of the TT Born metric is impossible on the whole scalar system. Hyperbolic directions instead admit a natural para-complex involution; on a gapped autonomous block `S=A|A^2|^-1/2` gives a complex/para split. The prescription loses regularity/selection when the dust gap closes at the Dollard/free asymptotic. Status: `PROVED_HERE` / NG-152.

## D-147 — Graded Born full-observable embedding local rescue

A pseudo-Riemannian Born selector needs nondegeneracy on the physical tangent, not positivity. The full dust canonical plane is nondegenerate for the natural para-metric. Replacing the metric-only map by the full observable embedding `(g_sigma,psi_+,psi_-)` with identity on the two independent matter sectors removes the pure-matter kernel without constraining `psi_+=psi_-`. On the primitive gapped scalar asymptotic, the direct sum of radiation complex metric and dust para-metric is nondegenerate, so a conditional isometric-immersion normal-graph theorem survives locally. The coefficient-complete equality with the Dirac constraint normal remains `OPEN`.

## D-148 — Transport-defined Born pairing predictivity no-go

For symplectic `W_lambda`, the transported polarization `S_lambda=W_lambda S0 W_lambda^-1` satisfies `S_lambda W_lambda=W_lambda S0` and the induced metric isometry identically. Hence if `W_lambda` is generated by the unknown readout-dependent scalar dynamics, transported Born compatibility cannot select the readout parameter. A genuine selector must compare against a parent pairing or in/out polarizations fixed independently of that parameter. The Dollard/free dust endpoint still carries a residual para-polarization ambiguity unless extra boundary physics fixes it. Status: `PROVED_HERE` / NG-153.

## D-149 — Parent Legendre pairing null-normal no-go

For a constrained first-order Lagrangian `L(x,xdot,a)` with no `adot`, the principal Legendre Hessian has block form `diag(K_x,0)` and is degenerate on multiplier directions. In the stored dust+radiation scalar action the nonlinear readout coefficient `mu` enters precisely the algebraic lapse/shift normal block. Hence a pairing derived only from the one-Holst + matter principal kinetic/symplectic structure cannot define the required scalar normal. Using `M_aux^(mu)` instead is readout-dependent and not independently predictive. After Dirac reduction the remaining Born metric is intrinsic and cannot by itself reconstruct the eliminated extrinsic normal. Status: `PROVED_HERE` / NG-154.

## D-150 — DeWitt-null scalar normal and gauge-quotient rescue

At the flat time-symmetric point, the standard ADM DeWitt metric gives `L^{dag_DW} alpha=partial_i partial_j alpha` for `Lh=partial_i partial_jh_ij-Delta tr h`, hence `LL^{dag_DW}=0`: the scalar constraint hypersurface is null for strict DeWitt orthogonality. For the ultralocal family `G_c=u:v-cuv`, `LL^{dag_c}=2(1-c)/(1-3c)Delta^2`; after solving a fixed constraint source, all regular `c` representatives differ only by scalar spatial-Diff gauge. The momentum-constraint companion shows the analogous `c`-dependence is a normal/Hamiltonian gauge Hessian. Thus the full HDA quotient normal class agrees with the stored York/L2 normal, although standard DeWitt alone cannot choose a representative. Status: `PROVED_HERE` / NG-155; nonlinear source-rich FP-fixed selector remains `OPEN`.

## D-151 — Source-rich FP/Born isometry scope correction and extrinsic readout modulus

For `E_sigma=r_sigma o iota`, the exact second-jet chain rule is `D2E=Dr D2iota + D2r(Diota,Diota)`. The full source-rich FP-fixed parent constraint determines the normal class of `D2iota`; it does not determine `D2r` for a generic graph-master readout. The Gauss formula for an isometric immersion fixes the tangential connection term but leaves the normal second fundamental form `II` as extrinsic data. Hence the recent Born normal-graph theorem applies directly only to the parent constraint embedding or an explicitly constraint-preserving readout subclass. A normal-valued quadratic readout deformation preserves value, first jet and first nonlinear isometry while shifting `II`; even minimality fixes only `tr II`. Status: `PROVED_HERE` / NG-156.

## D-152 — Totally-geodesic readout candidate and hard-TT calibration

After separating the parent constraint embedding from the physical readout, the strongest local zero-new-DOF selector is `II_r=0` for independently fixed parent/ambient connections. The Gauss equation then fixes the covariant second jet of `r` from its first jet while allowing nonzero common corrections inherited from `D2 iota`. The stored hard-TT DeWitt calculation calibrates this candidate to `mu_TT=1/2`. A necessary integrability condition is the curvature intertwiner `R_A(DrX,DrY)DrZ=Dr(R_P(X,Y)Z)`. Physical use of total geodesy is `CONJECTURE`; scalar/mixed/FLRW tests remain `OPEN`.
## D-153 — FLRW radial non-affinity scope correction for total geodesy

The exact radiation endpoint relation is non-affine in the bare spatial DeWitt radial coordinate: `u=a^(3/2)`, `J_D(u)=(u^(4/3)-2D)^(3/4)`, `J_D''!=0` for `D!=0`. But this does not yet falsify `II_r=0`, because varying `u` at fixed `D` moves along the synchronized history rather than an independent reduced physical coordinate. The exact covariant phase-space reduction gives `Omega_red=-(3/kappa)dD wedge d tau`, with time-origin phase `c` gauge and fold `(D,tau)->(-D,tau)`. Since a symplectic form does not select a unique compatible affine connection, the invariant FLRW total-geodesy test remains open until an upstream reduced/observable connection and relational section are fixed. Status: radial algebra `PROVED_HERE`; naive no-go inference `REFUTED`.
## D-154 — Reduced radiation full-observable total-geodesy test

At fixed relational clock `T_0`, the exact `D>0` radiation solution gives `a=sqrt(D) cosh(T_0-tau)` and DeWitt radial observable `r_+=D^(3/4) cosh^(3/2)(T_0-tau)`. On the reduced plane with constant symplectic form, a generic torsion-free symplectic connection has four local coefficient functions and total geodesy of the metric radial component alone supplies only three equations, leaving one modulus. For the full observable embedding `(r_+,D,tau)`, however, the direct-product ambient choice bare-DeWitt radial plus flat matter/relational connection forces the source connection flat through the identity components, while `partial_D^2 r_+ != 0`. Hence that simplest product connection is `REFUTED`; a coupled non-product connection fixed upstream remains `OPEN`.
## D-155 — Exact radiation deparametrized para-Kahler connection; dust Hessian obstruction

For the standard homogeneous radiation clock benchmark, solving the scalar constraint for the clock momentum gives `H_T=3a^2/kappa-kappa p_a^2/12`, `D=(kappa/3)H_T`. The constant Hamiltonian generator `K` squares to `+I`, is anti-symplectic, and defines the neutral metric `eta=Omega(.,K)=D^2H_T`. At equal relational clock the exact charge flip is exactly `K`, so the radiation deck is affine/totally geodesic for this upstream candidate connection. In `(D,tau)` the same flat geometry becomes the non-product charge-dressed metric `3 dD^2/(2kappa D)-6D d tau^2/kappa`, compatible with the exact reduced symplectic form. For dust the analogous Hamiltonian Hessian is rank-deficient, so the simple universal Hessian selector is refuted. Status: radiation construction `PROVED_HERE`; universal dust+radiation Hessian rule `REFUTED` / NG-161.
## D-156 — Hamilton--Jacobi affine-deck class and even phase-shear ambiguity

On any regular one-DOF deparametrized branch, local Hamilton--Jacobi constants `(E,tau)` are canonical. Declaring their affine connection flat makes the energy-reflection deck `(E,tau)->(-E,tau)` affine/anti-symplectic, so an exact dust-compatible connection class exists. But the canonical shear `tau->tau+f(E)` with even `f` preserves both Darboux form and the same linear deck while changing the flat connection. Therefore HJ linearization alone is not predictive; an independent phase/boundary normalization is required. Status: local HJ existence `KNOWN_THEOREM`; ambiguity `PROVED_HERE` / NG-162.
