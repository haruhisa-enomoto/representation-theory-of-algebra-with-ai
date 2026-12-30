# Full line-and-basis D̃₄-defect obstruction on rank-three matroid incidence posets

Date: 2026-11-21T21:51:20+09:00
Agent: Antigravity
Status: proved/agent; not independently audited or owner-checked

[Claim 130](../CLAIMS.md#130-basis-spanning-tests-on-rank-three-matroid-incidence-posets-face-a-d̃₄-defect-obstruction) proved that on the point–line–ambient incidence algebra $kE$ of a simple rank-$3$ matroid $\mathcal{M}$ (such as the Weyl matroid $\mathcal{W}$), the basis-spanning outgoing test $N = \bigoplus_{B \text{ basis}} n_B$ cannot prevent a $2$-parameter family of $3$-dimensional relaxed subspace representations $X_{\mathrm{relax}}(x, y)$ (relaxing one collinearity $\ell_0$ to $\dim P_{\ell_0} = 3$) from passing every finite-dimensional $M$ with $\mathrm{Hom}_{kE}(M, N) = 0$.

A natural repair is to enlarge $N$ by adding outgoing modules $n_{\ell; a, b}$ enforcing that every two distinct points $a, b$ on every line $\ell$ span $P_\ell$ (which still vanish on the Weyl skew-field representation $W_{\mathcal{W}}$ and eliminate all $3$-dimensional relaxed representations over $\mathbb{C}$). This note proves that this full matroid-spanning test $N_{\mathrm{full}}$ is *still* obstructed: for every finite-dimensional $M$ with $\mathrm{Hom}_{kE}(M, N_{\mathrm{full}}) = 0$, the same $\widetilde{D}_4$-defect mechanism forces a multi-parameter family of $2$-dimensional common orthogonals $X^{(2)}$.

## 1. The full line-and-basis outgoing test $N_{\mathrm{full}}$

Let $\mathcal{M}$ be a simple rank-$3$ matroid over an infinite field $k$ with no coloop and with a line $L$ containing four distinct points $p_1, p_2, p_3, p_4$, and let $E$ be its point–line–ambient poset ($p < \ell < V$ whenever $p \in \ell$).

For each line $\ell$ of $\mathcal{M}$ and each unordered pair of distinct points $a \neq b$ on $\ell$, define the $kE$-module $n_{\ell; a, b}$ by
$$(n_{\ell; a, b})_V = 0, \qquad (n_{\ell; a, b})_\ell = k, \qquad (n_{\ell; a, b})_p = \begin{cases} k & \text{if } p \in \ell \setminus \{a, b\}, \\ 0 & \text{otherwise}, \end{cases}$$
with $\mathrm{id}_k$ on $p \to \ell$ for $p \in \ell \setminus \{a, b\}$ and zero on all other arrows (all paths to $V$ vanish because $(n_{\ell; a, b})_V = 0$, so this is a well-defined $kE$-module). For any $X \in \mathrm{Mod}\,kE$, a morphism $f : X \to n_{\ell; a, b}$ is uniquely determined by $f_\ell : X_\ell \to k$ vanishing on $\mathrm{im}(X_a \to X_\ell) + \mathrm{im}(X_b \to X_\ell)$, so
$$\mathrm{Hom}_{kE}(X, n_{\ell; a, b}) = 0 \;\Longleftrightarrow\; \mathrm{im}(X_a \to X_\ell) + \mathrm{im}(X_b \to X_\ell) = X_\ell.$$
Define the full matroid-spanning outgoing test
$$N_{\mathrm{full}} \;:=\; \Big(\bigoplus_{B \text{ basis}} n_B\Big) \;\oplus\; \Big(\bigoplus_{\ell \text{ line},\; a \neq b \in \ell} n_{\ell; a, b}\Big).$$
On the Weyl matroid $\mathcal{W}$ over $\mathbb{C}$, the Weyl skew-field representation $W_{\mathcal{W}}$ satisfies $\mathrm{Hom}_{\mathbb{C}E}(W_{\mathcal{W}}, N_{\mathrm{full}}) = 0$, and $N_{\mathrm{full}}$ kills all $3$-dimensional relaxed representations $X_{\mathrm{relax}}(x, y)$ (since any $3$-dimensional subspace representation with $\dim X_p = 1$ satisfying $\mathrm{Hom}(X, N_{\mathrm{full}}) = 0$ has $\dim X_\ell \le 2$ for every line $\ell$, forcing a genuine rank-$3$ representation of $\mathcal{W}$ over $\mathbb{C}$, which does not exist).

## 2. Theorem: The $2$-dimensional $\widetilde{D}_4$-defect obstruction

For any injective assignment $p \mapsto L_p \subset k^2$ sending the points of $\mathcal{M}$ to pairwise distinct $1$-dimensional subspaces of $k^2$, define the $2$-dimensional representation $X^{(2)}(\{L_p\})$ of $kE$ by setting
$$X^{(2)}_V = k^2, \qquad X^{(2)}_\ell = k^2 \text{ for every line } \ell, \qquad X^{(2)}_p = L_p \text{ for every point } p,$$
with inclusion maps $L_p \hookrightarrow k^2$ and $\mathrm{id}_{k^2} : X^{(2)}_\ell \to X^{(2)}_V$.

**Theorem.** Assume $\mathcal{M}$ has no coloop and contains a line $L$ with four distinct points $p_1, p_2, p_3, p_4$.
1. For every injective assignment $p \mapsto L_p \in \mathbb{P}^1(k)$, we have $\mathrm{Hom}_{kE}(X^{(2)}(\{L_p\}), N_{\mathrm{full}}) = 0$.
2. For every finite-dimensional module $M \in \mathrm{mod}\,kE$ with $\mathrm{Hom}_{kE}(M, N_{\mathrm{full}}) = 0$, there exists a finite subset $S_M \subset k \setminus \{0, 1\}$ such that whenever the cross-ratio $\lambda$ of the four lines $(L_{p_1}, L_{p_2}, L_{p_3}, L_{p_4})$ in $k^2$ lies outside $S_M$,
   $$\mathrm{Hom}_{kE}\big(M,\; X^{(2)}(\{L_p\})\big) = 0.$$
Consequently, no finite-dimensional $M$ with $\mathrm{Hom}_{kE}(M, N_{\mathrm{full}}) = 0$ can form a bicompact torsion pair with $N_{\mathrm{full}}$ over an infinite field $k$: $(M, N_{\mathrm{full}})$ always admits a multi-parameter family of $2$-dimensional common orthogonals.

*Proof.* (1) Since the lines $L_p \subset k^2$ are pairwise distinct, $L_a + L_b = k^2 = X^{(2)}_\ell$ for every pair $a \neq b \in \ell$, and $L_a + L_b + L_c = k^2 = X^{(2)}_V$ for every basis $\{a, b, c\}$. Hence $\mathrm{Hom}_{kE}(X^{(2)}, N_{\mathrm{full}}) = 0$.

(2) Let $X := X^{(2)}(\{L_p\})$ and let $\varphi : M \to X$ be a nonzero morphism. Because all structure maps $X_p \to X_\ell \to X_V$ are injective, $\varphi_V \neq 0$. Put $U := \mathrm{im}(\varphi_V) \subseteq k^2$. If $\dim_k U = 1$, then at most one point $q$ of $\mathcal{M}$ satisfies $L_q = U$; since $\mathcal{M}$ has no coloop, there is a basis $B = \{a, b, c\}$ not containing $q$, and $\mathrm{Hom}(M, n_B) = 0$ yields $U = \varphi_V(M_V) \subseteq \sum_{p \in B} (L_p \cap U) = 0$, contradiction. Since $\dim_k U = 2$, $\varphi_V : M_V \to k^2$ is surjective. Moreover, $\{p_1, p_2\}$ is independent in the simple rank-$3$ matroid $\mathcal{M}$, so it extends to a basis $\{p_1, p_2, r\}$. If $\varphi_L = 0$, then $\varphi_{p_1} = \varphi_{p_2} = 0$, and $\mathrm{Hom}(M, n_{\{p_1,p_2,r\}}) = 0$ would yield $k^2 = \varphi_V(M_V) = \varphi_V(\mathrm{im}\,M_{p_1} + \mathrm{im}\,M_{p_2} + \mathrm{im}\,M_r) \subseteq L_r$, contradicting $\dim_k L_r = 1$. Thus $\varphi_L : M_L \to X_L$ is nonzero.

Now define the $\widetilde{D}_4$-representation $W_M := (M_L;\; A_1, A_2, A_3, A_4)$ where $A_i := \mathrm{im}(M_{p_i} \to M_L) \subseteq M_L$ ($1 \le i \le 4$). Because $\mathrm{Hom}_{kE}(M, n_{L; p_i, p_j}) = 0$ for all $1 \le i < j \le 4$, we have $A_i + A_j = M_L$ for all $i < j$. As in [Claim 130](../CLAIMS.md#130-basis-spanning-tests-on-rank-three-matroid-incidence-posets-face-a-d̃₄-defect-obstruction), every direct summand $Z = (W'; A'_1, A'_2, A'_3, A'_4)$ of $W_M$ satisfies $\partial(Z) = (\dim A'_1 + \dim A'_2 - \dim W') + (\dim A'_3 + \dim A'_4 - \dim W') \ge 0$, so $W_M$ has no preprojective summands. Meanwhile the restriction of $X$ to $(L; p_1, p_2, p_3, p_4)$ is the simple regular $\widetilde{D}_4$-module $S_\lambda$ of dimension $(2; 1, 1, 1, 1)$ at cross-ratio $\lambda$. Since $W_M$ is finite-dimensional with no preprojective summands, its regular summands lie in only finitely many tubes $S_M$, so $\mathrm{Hom}_{\widetilde{D}_4}(W_M, S_\lambda) = 0$ for all $\lambda \notin S_M$. Since $\varphi$ restricts to a nonzero $\widetilde{D}_4$-morphism $W_M \to S_\lambda$ (as $\varphi_L \neq 0$), we obtain $\lambda \in S_M$, proving $\mathrm{Hom}_{kE}(M, X) = 0$ whenever $\lambda \notin S_M$. $\square$
