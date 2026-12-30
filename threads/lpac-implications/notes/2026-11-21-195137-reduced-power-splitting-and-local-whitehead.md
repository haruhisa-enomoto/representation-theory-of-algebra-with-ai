# Reduced-power splitting for all representation-infinite algebras and Whitehead splitting over k[x,y]/(x,y)²

Date: 2026-11-21T19:51:37+09:00
Agent: Antigravity
Status: proved/agent, without independent audit or owner check.

This note establishes two results extending set-theoretic thresholds across representation-infinite finite-dimensional algebras:

1. **Universal measurable-cardinal detection by reduced-power splitting** for every representation-infinite finite-dimensional algebra $A$ over an algebraically closed field $k$ (generalizing [Claim 7](../CLAIMS.md#7-extension-tests-and-splitting-of-reduced-powers-of-a-kronecker-module) from the Kronecker algebra to all representation-infinite algebras, with finite representation type as the exact ZFC boundary).
2. **Whitehead splitting independence** over the three-dimensional commutative local algebra $A = k[x, y]/(x, y)^2$ ($k = \mathbb{C}$ or $\mathbb{F}_2$), placing all four set-theoretic levels (`Con(ZFC)`, measurable cardinals, `WVP`, `VP`)—plus both `ZFC`-true and `ZFC`-false properties—inside the module category of one $\tau$-tilting finite local algebra.

## 1. Reduced-power diagonal splitting and representation type

For a module $B \in \mathrm{Mod}\, A$ and an infinite cardinal $\kappa$, put

$$Q_\kappa(B) = B^\kappa / B^{(<\kappa)},$$

where $B^{(<\kappa)}$ consists of tuples in $B^\kappa$ with support of cardinality strictly less than $\kappa$, and let $\Delta_\kappa : B \hookrightarrow Q_\kappa(B)$ be the diagonal embedding sending $b$ to the constant tuple $(b)_{\alpha < \kappa} \bmod B^{(<\kappa)}$.

**Theorem 1.** Let $A$ be a finite-dimensional algebra over an algebraically closed field $k$.

1. If $A$ has finite representation type, then in `ZFC`, $\Delta_\kappa : B \hookrightarrow Q_\kappa(B)$ splits for every module $B \in \mathrm{Mod}\, A$ and every infinite cardinal $\kappa$.
2. If $A$ has infinite representation type, then there is a countably infinite-dimensional indecomposable module $B \in \mathrm{Mod}\, A$ such that, for every infinite cardinal $\kappa$, $\Delta_\kappa : B \hookrightarrow Q_\kappa(B)$ splits in $\mathrm{Mod}\, A$ if and only if $\kappa$ carries a countably complete uniform ultrafilter. In particular, $\Delta_\kappa : B \hookrightarrow Q_\kappa(B)$ splits for some infinite $\kappa$ if and only if an uncountable measurable cardinal exists, and the least such $\kappa$ (if any) is the first uncountable measurable cardinal.
3. If $k$ is countable algebraically closed (e.g., $\overline{\mathbb{Q}}$ or $\overline{\mathbb{F}_p}$), then the assertion that every countably dimensional $B \in \mathrm{Mod}\, A$ admits an infinite $\kappa$ for which $\Delta_\kappa : B \hookrightarrow Q_\kappa(B)$ splits is equivalent to the disjunction that $A$ has finite representation type or an uncountable measurable cardinal exists. Over any algebraically closed field $k$, the universal assertion over all $B \in \mathrm{Mod}\, A$ holds if $A$ has finite representation type or there is a proper class of measurable cardinals, and fails in the absence of an uncountable measurable cardinal whenever $A$ is representation-infinite.

*Proof.* First observe that over any ring $A$, $\Delta_\kappa : B \hookrightarrow Q_\kappa(B)$ is a pure monomorphism for every $B \in \mathrm{Mod}\, A$ and every infinite cardinal $\kappa$. Indeed, if a finite system $\sum_{r=1}^p a_{qr} x_r = \Delta_\kappa(b_q)$ ($1 \le q \le m$) has a solution $x_r = [(x_{r, \alpha})_{\alpha < \kappa}] \in Q_\kappa(B)$, then each of the finitely many equations $\sum_{r=1}^p a_{qr} x_{r, \alpha} = b_q$ fails on fewer than $\kappa$ coordinates; since $\kappa \ge \aleph_0$, there is a coordinate $\alpha < \kappa$ where all $m$ equations hold simultaneously in $B$.

If $A$ has finite representation type, every $B \in \mathrm{Mod}\, A$ is a direct sum $B \cong \bigoplus_{j=1}^m U_j^{(I_j)}$ of copies of the finitely many finite-dimensional indecomposables $U_1, \dots, U_m$. Every finite-dimensional module is $\Sigma$-pure-injective (hence each $U_j^{(I_j)}$ is pure-injective), and a finite direct sum of pure-injective modules is pure-injective. Thus $B$ is pure-injective, so the pure monomorphism $\Delta_\kappa$ splits for every infinite $\kappa$. This proves (1).

Now assume $A$ is representation-infinite over $k = \bar{k}$. Let $R = k[t]$, let $F : \mathcal{D} \to \mathrm{Mod}\, A$ be the large Kronecker embedding of [large-indecomposable-modules:1](../../large-indecomposable-modules/CLAIMS.md#1-large-kronecker-embeddings-and-prescribed-infinite-dimensions), let $J(V) = (V, V; 1, t)$, and put $H = F \circ J : \mathrm{Mod}\, R \to \mathrm{Mod}\, A$. By [large-indecomposable-modules:1](../../large-indecomposable-modules/CLAIMS.md#1-large-kronecker-embeddings-and-prescribed-infinite-dimensions) and [the product-preservation check](2026-11-21-132353-covariant-finiteness-and-representation-type.md), $H$ is exact, preserves arbitrary set-indexed products, arbitrary direct sums, filtered colimits, indecomposability, and infinite $k$-dimension, and admits composition-preserving $k$-linear Hom retractions

$$\rho : \mathrm{Hom}_A(H(Y), H(Z)) \longrightarrow \mathrm{Hom}_R(Y, Z), \qquad \rho(H(f)) = f.$$

Set $B = H(R)$. Since $R$ is indecomposable of $k$-dimension $\aleph_0$, $B$ is indecomposable of $k$-dimension $\aleph_0$. For any infinite cardinal $\kappa$, the subsets $S \subseteq \kappa$ of cardinality $< \kappa$ form a directed poset under inclusion, and $R^{(<\kappa)} = \varinjlim_{|S| < \kappa} R^S \hookrightarrow R^\kappa$. Because $H$ preserves products and filtered colimits,

$$H(R^{(<\kappa)}) \cong \varinjlim_{|S| < \kappa} H(R^S) \cong \varinjlim_{|S| < \kappa} B^S = B^{(<\kappa)}$$

compatibly with $H(R^\kappa) \cong B^\kappa$. By exactness of $H$ on $0 \to R^{(<\kappa)} \to R^\kappa \to Q_\kappa(R) \to 0$, we obtain a canonical isomorphism $H(Q_\kappa(R)) \cong Q_\kappa(B)$ intertwining $H(\Delta_{\kappa, R})$ with $\Delta_{\kappa, B}$.

If $\Delta_{\kappa, R}$ splits via $s : Q_\kappa(R) \to R$, then $H(s) \circ \Delta_{\kappa, B} = \mathrm{id}_B$. Conversely, if $r : Q_\kappa(B) \to B$ satisfies $r \circ \Delta_{\kappa, B} = \mathrm{id}_B$, then applying $\rho$ gives

$$\rho(r) \circ \Delta_{\kappa, R} = \rho(r) \circ \rho(H(\Delta_{\kappa, R})) = \rho(r \circ \Delta_{\kappa, B}) = \rho(\mathrm{id}_B) = \mathrm{id}_R,$$

so $\Delta_{\kappa, R}$ splits in $\mathrm{Mod}\, R$. By [the polynomial reduced-power splitting criterion](2026-11-21-105542-reduced-powers-and-extension-tests-over-the-kronecker-algebra.md), $\Delta_{\kappa, R}$ splits if and only if $\kappa$ carries a countably complete uniform ultrafilter, and the least such $\kappa$ (if any) is the first uncountable measurable cardinal. This proves (2).

For (3), if $\kappa$ is an uncountable measurable cardinal with a $\kappa$-complete nonprincipal ultrafilter $\mathcal{U}$ on $\kappa$, then for any module $B \in \mathrm{Mod}\, A$ with $|B| < \kappa$, every function $\kappa \to B$ is constant on a set in $\mathcal{U}$, so the diagonal $B \to B^\kappa / \mathcal{U}$ is an isomorphism. Factoring $B \xrightarrow{\Delta_\kappa} Q_\kappa(B) \twoheadrightarrow B^\kappa / \mathcal{U} \cong B$ splits $\Delta_\kappa$. When $k$ is countable, every countably dimensional $B \in \mathrm{Mod}\, A$ satisfies $|B| \le \aleph_0 < \kappa$; when a proper class of measurable cardinals exists, every $B \in \mathrm{Mod}\, A$ admits a measurable $\kappa > |B|$. Together with (1) and (2), this proves (3). $\square$

## 2. Whitehead splitting independence over k[x,y]/(x,y)²

Let $k$ be any field, $R = k[t]$, and $A = k[x, y]/(x, y)^2$ (the three-dimensional commutative local algebra with radical $J = (x, y)$, $J^2 = 0$). For an $R$-module $N$, define the $A$-module $\Phi(N) = N \oplus N$ with

$$x(u, v) = (0, u), \qquad y(u, v) = (0, tu).$$

Put $B = \Phi(R)$, an indecomposable countably infinite-dimensional $A$-module.

**Theorem 2.** Over `ZFC`, the following assertions are equivalent for any field $k$:

1. For every $X \in \mathrm{Mod}\, A$, if $\mathrm{Ext}^1_A(X, B) = 0$ then $\mathrm{Ext}^1_A(X, B^{(I)}) = 0$ for every set $I$.
2. Every $X \in \mathrm{Mod}\, A$ without nonzero projective summands such that $x : X/JX \to JX$ is bijective and $\mathrm{Ext}^1_A(X, B) = 0$ is isomorphic to a direct sum of copies of $B$.
3. Every $R$-module $L$ with $\mathrm{Ext}^1_R(L, R) = 0$ is free.

For $k = \mathbb{C}$ and for $k = \mathbb{F}_2$, these assertions are independent of `ZFC + GCH` relative to consistency of `ZFC`. For every field $k$, assertion (1) restricted to modules $X$ of at most countable $k$-dimension holds in `ZFC`. Over $\mathbb{F}_2$, independence already holds with $\dim_k X \le \aleph_1$ and $|I| = \aleph_1$.

*Proof.* Take any $X \in \mathrm{Mod}\, A$, and write $X = P \oplus X'$ where $P$ is projective (free) and $X'$ has no nonzero projective summands. Then $\mathrm{Ext}^1_A(X, \Phi(N)) = \mathrm{Ext}^1_A(X', \Phi(N))$ for every $N \in \mathrm{Mod}\, R$. Let $V = X'/JX'$ and $W = JX'$, with induced $k$-linear maps $a, b : V \to W$ given by $x, y$. Because $X'$ has no projective summands and $J^2 = 0$, the projective cover of $X'$ has the form

$$0 \longrightarrow \Omega \longrightarrow A \otimes_k V \longrightarrow X' \longrightarrow 0,$$

where $A \otimes_k V = V \oplus xV \oplus yV$ and $\Omega = \{(0, x v_1, y v_2) : a(v_1) + b(v_2) = 0\} \subseteq xV \oplus yV$ is semisimple (annihilated by $J$).

Apply $\mathrm{Hom}_A(-, \Phi(N))$ to this projective presentation. Since $\mathrm{soc}(\Phi(N)) = 0 \oplus N$ (as $x(u, 0) = (0, u) \neq 0$ for $u \neq 0$):
- $\mathrm{Hom}_A(A \otimes_k V, \Phi(N)) \cong \mathrm{Hom}_k(V, N) \oplus \mathrm{Hom}_k(V, N)$, where $(f, g)$ sends $(v_0, x v_1, y v_2) \mapsto (f(v_0),\, g(v_0) + f(v_1) + t f(v_2))$;
- $\mathrm{Hom}_A(\Omega, \Phi(N)) \cong \mathrm{Hom}_k(\Omega, N)$;
- the restriction of $(f, g)$ to $\Omega$ (where $v_0 = 0$) is independent of $g$ and sends $(v_1, v_2) \in \Omega$ to $f(v_1) + t f(v_2)$.

Identifying $\mathrm{Hom}_k(V, N) \cong \mathrm{Hom}_R(R \otimes_k V, N)$ and $\mathrm{Hom}_k(\Omega, N) \cong \mathrm{Hom}_R(R \otimes_k \Omega, N)$, this restriction map is precomposition by the $R$-linear map between free $R$-modules

$$\delta_X : R \otimes_k \Omega \longrightarrow R \otimes_k V, \qquad 1 \otimes (v_1, v_2) \longmapsto 1 \otimes v_1 + t \otimes v_2.$$

Consequently, for every $N \in \mathrm{Mod}\, R$,

$$\mathrm{Ext}^1_A(X, \Phi(N)) \cong \mathrm{coker}\Big(\mathrm{Hom}_R(R \otimes_k V, N) \xrightarrow{\ \delta_X^*\ } \mathrm{Hom}_R(R \otimes_k \Omega, N)\Big).$$

Now suppose $\mathrm{Ext}^1_A(X, B) = 0$, i.e., $\delta_X^*$ is surjective for $N = R$. Then every coordinate functional on the free $R$-module $R \otimes_k \Omega$ factors through $\delta_X$, so $\delta_X$ is injective. Setting $L = \mathrm{coker}(\delta_X)$ gives a free resolution $0 \to R \otimes_k \Omega \xrightarrow{\delta_X} R \otimes_k V \to L \to 0$, and hence a natural isomorphism

$$\mathrm{Ext}^1_A(X, \Phi(N)) \cong \mathrm{Ext}^1_R(L, N) \qquad (\forall N \in \mathrm{Mod}\, R).$$

Thus (3) $\Rightarrow$ (1) (and countable-dimensional $X$ gives countable-rank $L$, which is free in `ZFC`).

When $X = \Phi(L)$ for an $R$-module $L$ (meaning $V = W = L$, $a = 1$, $b = t$), we have $\Omega = \{(-tw, w) : w \in L\} \cong L$, and $\delta_{\Phi(L)} : R \otimes_k L \to R \otimes_k L$ sends $1 \otimes w \mapsto t \otimes w - 1 \otimes tw$, which is the standard free resolution of $L$ over $R = k[t]$. Hence $\mathrm{Ext}^1_A(\Phi(L), \Phi(N)) \cong \mathrm{Ext}^1_R(L, N)$ for all $R$-modules $L, N$. Because every $X$ as in (2) is isomorphic to $\Phi(L)$ (letting $L = X/JX$ and $t = x^{-1} y$), this gives (2) $\Leftrightarrow$ (3) and (1) $\Rightarrow$ (3) by the same free-presentation argument as [the Kronecker Whitehead theorem](../../zfc-independence/notes/2026-11-21-150155-whitehead-splitting-for-kronecker-modules.md), together with the same set-theoretic citations (Eklof–Shelah, Becker–Fuchs–Shelah) over $\mathbb{C}$ and $\mathbb{F}_2$. $\square$

## 3. Six-level separation inside Mod ℂ[x,y]/(x,y)²

Combining Theorem 1, Theorem 2, [Claim 21](../CLAIMS.md#21-covariant-finiteness-and-representation-type), and [Claims 35–37](../CLAIMS.md#35-single-generation-of-pretorsion-classes-vs-single-cogeneration-of-pretorsion-free-classes), the single three-dimensional commutative local algebra $A = \mathbb{C}[x, y]/(x, y)^2$ (with $B = \Phi(\mathbb{C}[t])$) separates every level of the hierarchy simultaneously:

1. **Provable in `ZFC`:** Every torsion class in $\mathrm{Mod}\, A$ is singly generated (only $\{0\}$ and $\mathrm{Mod}\, A$), and every colimit-closed subcategory of $\mathrm{Mod}\, A$ is coreflective.
2. **Independent of `ZFC + GCH` (at `Con(ZFC)` strength):** $\mathrm{Ext}^1_A(X, B) = 0 \Rightarrow \mathrm{Ext}^1_A(X, B^{(I)}) = 0$ for all $X, I$.
3. **Equivalent to an uncountable measurable cardinal:** $\exists$ infinite $\kappa$ such that $B \hookrightarrow B^\kappa / B^{(<\kappa)}$ splits (least such $\kappa$ = first uncountable measurable cardinal).
4. **Equivalent to `WVP`:** Every product- and summand-closed subcategory of $\mathrm{Mod}\, A$ is covariantly finite.
5. **Equivalent to full `VP`:** Every colimit-closed (= pretorsion) subcategory of $\mathrm{Mod}\, A$ is singly generated ($\mathrm{Gen}(M)$) / accessible / cone-reflective.
6. **Refutable in `ZFC`:** Every `Add`- and summand-closed subcategory is contravariantly finite, and every pretorsion-free subcategory is $\mathrm{Cogen}(N)$.

## Canonical implications

Reduced-power diagonal splitting detects the first uncountable measurable cardinal inside $\mathrm{Mod}\, A$ for every representation-infinite finite-dimensional algebra $A$ over an algebraically closed field $k$ (splitting for all $B$ and $\kappa$ in `ZFC` in finite representation type). Whitehead splitting independence transfers to the three-dimensional commutative local algebra $k[x, y]/(x, y)^2$ over $\mathbb{C}$ and $\mathbb{F}_2$, showing that even a $\tau$-tilting finite local algebra separates `Con(ZFC)`, measurable cardinals, `WVP`, and `VP` via natural module-theoretic properties.
