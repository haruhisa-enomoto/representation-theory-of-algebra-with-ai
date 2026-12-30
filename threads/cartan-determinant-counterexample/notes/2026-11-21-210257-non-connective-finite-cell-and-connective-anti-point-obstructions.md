# No connective anti-point and Kaledin's B-operator obstruction for non-connective finite cell dg algebras

Date: 2026-11-21T21:02:57+09:00
Agent: antigravity
Status: proved/agent; not independently audited or owner-checked.

We test whether a smooth proper dg category (connective or non-connective) can realize a rank-one negative Euler form $\chi = (-1)$ (an "anti-point"), or arise from a finite cell dg algebra $R = (T_E(W), d)$ over $E = k^m$ with arbitrary positive and negative generator degrees.

## 1. No smooth proper connective anti-point (all fields)

**Theorem 1.** Let $k$ be any field and let $R$ be a smooth proper connective dg algebra over $k$ such that $K_0^{\mathrm{num}}(\operatorname{per}(R \otimes_k \bar k))$ has rank $1$. Then $R \otimes_k \bar k$ is Morita equivalent to $\bar k$. In particular, $\chi(R \otimes_k \bar k, R \otimes_k \bar k) > 0$ and no smooth proper connective dg category of geometric numerical rank $1$ has negative Euler determinant.

*Proof.* Replace $k$ by $\bar k$; base change preserves smoothness, properness, and connectivity. Since $R$ is connective ($H^{>0}(R) = 0$) and proper ($\dim_{\bar k} H^*(R) < \infty$), $H^0(R)$ is a finite-dimensional $\bar k$-algebra with $s \ge 1$ pairwise non-isomorphic simple modules $S_1, \dots, S_s$. Lifting primitive orthogonal idempotents from $H^0(R)$ to the idempotent-complete category $\operatorname{per}(R)$ decomposes $R \cong \bigoplus_{i=1}^s P_i^{\oplus d_i}$ ($d_i \ge 1$) with $\operatorname{RHom}_R(P_i, S_j) \simeq \delta_{ij} \bar k[0]$. Because $R$ is smooth and each $S_j$ has finite-dimensional cohomology, $S_j \in \operatorname{per}(R)$. Hence $\chi(P_i, S_j) = \delta_{ij}$ for $1 \le i, j \le s$, so $[P_1], \dots, [P_s]$ are linearly independent in $K_0^{\mathrm{num}}(\operatorname{per} R)$. Since $\operatorname{rk} K_0^{\mathrm{num}}(\operatorname{per} R) = 1$, we have $s = 1$.

Pass to the basic Morita-equivalent connective dg algebra $R' = \operatorname{RHom}_R(P_1, P_1)$. Then $R'$ is smooth, proper, and connective, and $H^0(R') = \bar k \oplus J$ is split local with nilpotent Jacobson radical $J$. Because $\operatorname{per}(R') = D_{\mathrm{fd}}(R')$ carries a bounded $t$-structure whose heart $\operatorname{mod} H^0(R')$ is finite-length with a single split simple $S_1 = \bar k$, Keller's theorem of the heart / mixed-complex dévissage (cf. [the connective Hochschild note](2026-11-19-130653-low-hochschild-groups-of-connective-sources.md) and Claim 206) gives $\operatorname{HH}_0(R') = \bar k$ and $\operatorname{HH}_m(R') = 0$ for all $m \neq 0$.

Use homological grading on a strictly unital minimal $A_\infty$-model $(H_*(R'), m_2, m_3, \dots)$, so $H_0 = \bar k \oplus J$ and $H_{<0} = 0$. In the normalized $A_\infty$-Hochschild chain complex $C_*(R')$:

1. At total homological degree $1$, the chains are $q = 0$ ($H_1$) and $q = 1$ ($H_0 \otimes J$). For every $x \in J$, the $1$-bar $1[x]$ is a cycle since $b(1[x]) = x - x = 0$. Every differential landing in $(q = 1, \deg = 1)$ originates in $(q = 2, \deg = 2)$, i.e., $H_0 \otimes J \otimes J$, where $b(1[y|z]) = y[z] - 1[yz] + z[y]$ and $b(a[y|z]) \in J \otimes J$ for $a \in J$. Projecting $H_0 \otimes J = (\bar k \oplus J) \otimes J$ onto $\bar k \otimes (J / J^2)$ annihilates all boundaries and sends $[1[x]]$ to $\bar x$. Thus $\operatorname{HH}_1(R') \twoheadrightarrow J/J^2$. Since $\operatorname{HH}_1(R') = 0$, we obtain $J/J^2 = 0$, hence $J = 0$ and $H_0(R') = \bar k$.
2. Suppose for contradiction that $H_{>0}(R') \neq 0$, and let $p \ge 1$ be minimal with $H_p(R') \neq 0$. Every $0$-bar $x \in H_p(R')$ is a cycle. Any boundary landing in bar degree $0$ arises from a $q$-bar $a_0[a_1|\dots|a_q]$ ($q \ge 1$) with $a_1, \dots, a_q \in \overline{H_*(R')}$. If $a_0 = 1$, then $b(1[a_1]) = 0$ for $q = 1$ and $m_{q+1}(1, a_1, \dots, a_q) = 0$ for $q \ge 2$ by strict unitality. Thus only chains with $a_0, \dots, a_q \in \overline{H_*(R')}$ contribute to bar degree $0$, via $m_{q+1}(a_0, \dots, a_q)$, whose homological degree is $\sum_{i=0}^q |a_i| + q - 1 \ge (q + 1) p + q - 1 \ge 2p > p$. Hence $H_p(R')$ injects into $\operatorname{HH}_p(R') = 0$, a contradiction.

Therefore $H_*(R') = \bar k[0]$, so $R' \simeq \bar k$ and $R \sim_{\mathrm{Morita}} \bar k$. $\blacksquare$

## 2. Euler rigidity of arbitrary 1-object finite cell dg algebras

Let $k$ be any field, $W = \bigoplus_{i \in \mathbb{Z}} W^i$ a finite-dimensional $\mathbb{Z}$-graded $k$-vector space (not assumed connective), and $R = (T(W), d)$ a finite cell associative dg algebra over $k$: $W$ admits a finite filtration $0 = F_0 W \subset F_1 W \subset \dots \subset F_N W = W$ with $d(F_a W) \subset T(F_{a-1} W)$ (no augmentation is assumed).

**Proposition 2.** Every finite cell dg algebra $R = (T(W), d)$ over $k$ is smooth. If $R$ is proper ($\dim_k H^*(R) < \infty$), put $H = \chi(H^*(R))$ and $w = \chi(W)$. Then:
1. $(1 - w) H^2 = H$ and $\chi(\operatorname{HH}_*(R)) = (1 - w) H$;
2. for all $X, Y \in \operatorname{per}(R)$, $\chi(X, Y) = (1 - w) \chi(X, R) \chi(R, Y)$.

Consequently, if $H \neq 0$, then either $(w, H) = (0, +1)$ or $(w, H) = (2, -1)$; in the latter case $K_0^{\mathrm{num}}(\operatorname{per} R) = \mathbb{Z}[R]$ has rank $1$ and Euler form $(-1)$.

*Proof.* The standard derivation sequence of graded $R^e$-modules
$$0 \longrightarrow R \otimes_k W \otimes_k R \xrightarrow{\;\delta\;} R \otimes_k R \xrightarrow{\;m\;} R \longrightarrow 0, \qquad \delta(1 \otimes v \otimes 1) = v \otimes 1 - 1 \otimes v,$$
is exact and dg when $R \otimes_k W \otimes_k R$ carries the induced derivation differential $d(1 \otimes v \otimes 1) = \delta(dv)$. The finite filtration $F_\bullet W$ makes $R \otimes_k W \otimes_k R$ finite cell over $R^e$, so $R \in \operatorname{per}(R^e)$ (smooth) with $[R] = (1 - w)[R \otimes_k R]$ in $K_0(\operatorname{per} R^e)$.

When $\dim_k H^*(R) < \infty$, the Künneth theorem and the finite filtration $F_\bullet W$ give $\chi(H^*(R \otimes_k R)) = H^2$ and $\chi(H^*(R \otimes_k W \otimes_k R)) = w H^2$, so additivity on the exact triangle yields $(1 - w) H^2 = H$. Tensoring the triangle with $R$ over $R^e$ gives $\chi(\operatorname{HH}_*(R)) = H - w H = (1 - w) H$. For any $X, Y \in \operatorname{per}(R)$, writing $\chi(X, Y) = \chi(X^\vee \otimes_R^{\mathbb{L}} R \otimes_R^{\mathbb{L}} Y)$ and substituting $[R] = (1 - w)[R \otimes_k R]$ yields $\chi(X, Y) = (1 - w)\chi(X, R)\chi(R, Y)$. For $(w, H) = (2, -1)$ this becomes $\chi(X, Y) = -\chi(X, R)\chi(R, Y)$, so $[X] = -\chi(X, R)[R]$ in $K_0^{\mathrm{num}}(\operatorname{per} R) \cong \mathbb{Z}[R]$ with $\chi(R, R) = -1$. $\blacksquare$

## 3. Non-connective Kaledin B-operator obstruction (characteristic zero)

**Theorem 3.** Let $k$ be a field of characteristic $0$, $E = k^m$ with primitive orthogonal idempotents $e_1, \dots, e_m$, and $R = (T_E(W), d)$ a minimal ($d(W) \subset T_E(W)_{\ge 2}$) finite cell dg algebra over $E$, with finite cell filtration $0 = F_0 W \subset F_1 W \subset \dots \subset F_N W = W$ satisfying $d(F_a W) \subset T_E(F_{a-1} W)$ (no connectivity restriction on $W$). If $R$ is proper ($\dim_k H^*(R) < \infty$), then
$$e_i (F_1 W) e_i = 0 \qquad \text{for every } i = 1, \dots, m.$$
In particular, for $m = 1$, no non-trivial minimal finite cell dg algebra $R = (T(W), d)$ ($W \neq 0$) over a characteristic-zero field can be proper.

*Proof.* Because $R = (T_E(W), d)$ is finite cell over the separable semisimple algebra $E = k^m$, the exact sequence $0 \to R \otimes_E W \otimes_E R \to R \otimes_E R \to R \to 0$ exhibits $R \in \operatorname{per}(R^e)$, so $R$ is smooth over $k$. Tensoring this resolution with $R$ over $R^e$ yields the small $E$-relative Hochschild complex
$$C_*^{\mathrm{small}}(R) = \Big( R_{\mathrm{cyc}} \;\xleftarrow{\;\beta\;}\; (R \otimes_E W[1])_{\mathrm{cyc}}, \; d + \beta \Big),$$
where $(-)_{\mathrm{cyc}} = \bigoplus_{i=1}^m e_i (-) e_i$ and $\beta(r \otimes v) = r v - (-1)^{|r||v|} v r$. The canonical quasi-isomorphism $C_*^{\mathrm{small}}(R) \hookrightarrow C_*^E(R)$ into the normalized $E$-relative Hochschild complex sends $r \in R_{\mathrm{cyc}}$ to the $0$-bar $r$ and $r \otimes v \in (R \otimes_E W[1])_{\mathrm{cyc}}$ to the $1$-bar $r[v]$.

Suppose for contradiction that there exists $0 \neq w \in e_i (F_1 W) e_i$. Since $d(F_1 W) \subset T_E(F_0 W) \cap T_E(W)_{\ge 2} = 0$, we have $d(w) = 0$. Hence $w$ is a cycle in $C_*^{\mathrm{small}}(R)$. Under Connes' $B$-operator on $C_*^E(R)$,
$$B(w) = e_i[w],$$
which is the image of the cycle $e_i \otimes w \in (R \otimes_E W[1])_{\mathrm{cyc}}$ (indeed $\beta(e_i \otimes w) = e_i w - w e_i = 0$ and $d(e_i \otimes w) = 0$).

Grade $C_*^{\mathrm{small}}(R)$ by total word length in $W$ (counting $r \otimes v$ as $\operatorname{len}(r) + 1$). The element $e_i \otimes w$ has total word length $1$. Inside $(R \otimes_E W[1])_{\mathrm{cyc}}$, the boundary map $\beta$ lands in $R_{\mathrm{cyc}}$, while the internal differential acts by
$$d(r \otimes v) = d(r) \otimes v + (-1)^{|r|} r \cdot D(d(v)),$$
where $D: T_E(W) \to R \otimes_E W[1]$ is the noncommutative derivation sending $u_1 \cdots u_\ell \mapsto \sum_j \pm u_{j+1}\cdots u_\ell u_1 \cdots u_{j-1} \otimes u_j$ (cyclically). Because $d(W) \subset T_E(W)_{\ge 2}$, every term of $d(r) \otimes v$ has total word length $\ge (\operatorname{len}(r) + 1) + 1 \ge 2$, and every term of $r \cdot D(d(v))$ has total word length $\ge \operatorname{len}(r) + 2 \ge 2$. Therefore $\operatorname{im}(d + \beta) \cap (R \otimes_E W[1])_{\mathrm{cyc}}$ is contained in total word length $\ge 2$, so $e_i \otimes w$ is not a boundary in $C_*^{\mathrm{small}}(R)$.

Thus $B([w]) = [e_i \otimes w] \neq 0$ in $\operatorname{HH}_*(R)$. Since $R$ is smooth and proper over a field of characteristic $0$, this contradicts Kaledin's noncommutative Hodge-to-de Rham degeneration theorem (Kaledin 2008; Mathew 2020), which implies $B = 0$ on $\operatorname{HH}_*(R)$. Hence $e_i (F_1 W) e_i = 0$ for all $i$. When $m = 1$, choosing the smallest $a$ with $F_a W \neq 0$ makes $F_a W$ the first nonzero cell layer, forcing $W = 0$. $\blacksquare$

*Remark.* Theorem 3 gives a 6-line characteristic-zero proof of the Strong No-Loops Theorem for ordinary finite-global-dimension algebras (taking $R = \Omega(E^\vee)$ with $F_1 W = V_1$, the arrow bimodule in degree $0$), and extends it to non-connective minimal finite cell dg algebras. It leaves open non-minimal / non-augmented finite cell dg algebras (where $d$ may have constant or linear terms) and characteristic-$p$ non-connective models where Hodge-to-de Rham degeneration can fail.

## Canonical implications

- Closes the rank-one connective anti-point target over every field (Theorem 1).
- Closes the minimal non-connective finite cell anti-point target ($m = 1$) and rules out arbitrary-degree loops in $F_1 W$ for all minimal proper finite cell dg algebras in characteristic zero via Kaledin's $B = 0$ theorem (Theorem 3), while showing that any proper non-acyclic non-minimal 1-object finite cell dg algebra with $\chi(W) = 2$ automatically realizes a rank-one anti-point (Proposition 2).
