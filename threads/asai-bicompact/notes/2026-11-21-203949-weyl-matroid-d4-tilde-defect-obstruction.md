# The D̃₄-defect obstruction on rank-three matroid incidence posets

Date: 2026-11-21T20:39:49+09:00
Agent: Antigravity
Status: proved/agent; not independently audited or owner-checked

The rank-$3$ Weyl matroid $\mathcal{W}$ of Kühne–Pendavingh–Yashfe (cf. [2026-11-18-115332](2026-11-18-115332-the-weyl-matroid-and-the-four-path-hom-tests.md)) is representable over the Weyl skew field in characteristic zero (giving an infinite-dimensional representation over $\mathbb{C}$) and over finite fields, but has no finite-dimensional rank-$3$ representation over $\mathbb{C}$. A natural counterexample attempt on the incidence algebra $kE$ of its point–line–ambient poset $E$ takes the outgoing test $N = \bigoplus_{B \text{ basis}} n_B$ enforcing that every basis spans the ambient space $V$, and asks for a finite-dimensional incoming test $M$ with $\mathrm{Hom}_{kE}(M, N) = 0$ that detects all non-matroid finite-dimensional representations while vanishing on the Weyl skew-field representation $W_{\mathcal{W}}$.

This note proves that **no** finite-dimensional $M$ with $\mathrm{Hom}_{kE}(M, N) = 0$ can detect a $1$-parameter (or $2$-parameter) family of $3$-dimensional relaxed subspace representations whose cross-ratio on a $4$-point line varies nonconstantly. Hence $N = \bigoplus_B n_B$ alone cannot serve as the outgoing generator of a bicompact counterexample on $kE$: any viable outgoing generator must include additional summands detecting the relaxed collinearity while still vanishing on $W_{\mathcal{W}}$.

## 1. Setup and the basis-spanning outgoing test

Let $\mathcal{M}$ be a simple rank-$3$ matroid with no coloop and with a $4$-point frame (four points, every three forming a basis). Let $E$ be its point–line–ambient poset, with points $p$, lines (rank-$2$ flats) $\ell$, and top element $V$, ordered by $p < \ell < V$ whenever $p \in \ell$. A representation $X$ of the incidence algebra $kE$ consists of vector spaces $X_p, X_\ell, X_V$ and commuting linear maps $X_p \to X_\ell \to X_V$ (write $\iota_x : X_x \to X_V$ for the composite map).

For each basis $B = \{a, b, c\}$ of $\mathcal{M}$, define the $kE$-module $n_B$ by
$$(n_B)_a = (n_B)_b = (n_B)_c = 0, \qquad (n_B)_y = k \text{ for all } y \in E \setminus B,$$
with zero maps out of $a, b, c$ and $\mathrm{id}_k$ on all remaining relations (valid because points are minimal in $E$). Then for any $X \in \mathrm{Mod}\,kE$, a morphism $f : X \to n_B$ is uniquely determined by $f_V : X_V \to k$ vanishing on $\mathrm{im}\,\iota_a + \mathrm{im}\,\iota_b + \mathrm{im}\,\iota_c$, so
$$\mathrm{Hom}_{kE}(X, n_B) = 0 \iff \mathrm{im}\,\iota_a + \mathrm{im}\,\iota_b + \mathrm{im}\,\iota_c = X_V.$$
Set $N := \bigoplus_{B \text{ basis}} n_B$.

## 2. The Rank-Drop Killer Lemma

Call a $kE$-module $R$ a *relaxed $3$-dimensional subspace representation* of $\mathcal{M}$ if $\dim_k R_V = 3$, all structure maps $R_p \to R_\ell \to R_V$ are injective, each $R_p \subset R_V$ is a $1$-dimensional subspace with $R_p \neq R_q$ for $p \neq q$, and $R_a + R_b + R_c = R_V$ for every basis $\{a, b, c\}$ of $\mathcal{M}$ (so some lines $\ell$ are allowed to have $\dim_k R_\ell = 3$ rather than $2$). In particular $\mathrm{Hom}_{kE}(R, N) = 0$.

**Lemma (Rank-Drop Killer).** Let $R$ be a relaxed $3$-dimensional subspace representation of $\mathcal{M}$, and let $X \in \mathrm{Mod}\,kE$ satisfy $\mathrm{Hom}_{kE}(X, N) = 0$. Then every nonzero morphism $\varphi : X \to R$ is surjective at $V$ ($\mathrm{rank}\,\varphi_V = 3$).

*Proof.* Since $R$ is a subspace representation, $\varphi_V = 0$ implies $\varphi = 0$. Assume $\varphi_V \neq 0$ and put $U := \mathrm{im}\,\varphi_V \subseteq R_V$. For every basis $B = \{a, b, c\}$, the basis-spanning condition $\sum_{p \in B} \mathrm{im}\,\iota_{X, p} = X_V$ gives
$$U = \varphi_V(X_V) \subseteq (R_a \cap U) + (R_b \cap U) + (R_c \cap U).$$
- If $\dim_k U = 1$, since the lines $R_p$ are pairwise distinct, at most one point $p_0$ satisfies $R_{p_0} = U$. Because $\mathcal{M}$ has no coloop, there is a basis $B$ not containing $p_0$; then $R_p \cap U = 0$ for all $p \in B$, contradicting $U \neq 0$.
- If $\dim_k U = 2$, at most two points of a $4$-point frame can lie in the plane $U$, leaving two distinct points $q_1, q_2$ with $R_{q_1}, R_{q_2} \not\subset U$. Since $\mathcal{M}$ is simple, $\{q_1, q_2\}$ is independent and extends to a basis $B = \{q_1, q_2, r\}$. Then $R_{q_1} \cap U = R_{q_2} \cap U = 0$, so $\dim_k \sum_{p \in B} (R_p \cap U) = \dim_k(R_r \cap U) \le 1 < 2 = \dim_k U$, contradiction.

Hence $\dim_k U = 3$, i.e. $\varphi_V$ is surjective. $\square$

## 3. Theorem: The $\widetilde{D}_4$-defect obstruction

**Theorem.** Assume $\mathcal{M}$ contains a line $L$ with four distinct points $p_1, p_2, p_3, p_4$ and an external point $y_\infty \notin L$ (so $\{p_i, p_j, y_\infty\}$ is a basis of $\mathcal{M}$ for all $1 \le i < j \le 4$). Let $M \in \mathrm{mod}\,kE$ be any finite-dimensional module with $\mathrm{Hom}_{kE}(M, N) = 0$. Then there exists a finite subset $S_M \subset k \setminus \{0, 1\}$ such that for every relaxed $3$-dimensional subspace representation $R$ of $\mathcal{M}$ in which the four lines $R_{p_1}, R_{p_2}, R_{p_3}, R_{p_4}$ project modulo $R_{y_\infty}$ to four distinct lines in $R_V / R_{y_\infty} \cong k^2$ of cross-ratio $\lambda \notin S_M$, we have
$$\mathrm{Hom}_{kE}(M, R) = 0.$$

*Proof.* Define a representation $\overline{W}_M = (W; A_1, A_2, A_3, A_4)$ of the four-subspace quiver $\widetilde{D}_4$ (four sources $1, 2, 3, 4$ pointing to one sink $0$) by
$$W := M_V / \mathrm{im}\,\iota_{M, y_\infty}, \qquad A_i := \mathrm{im}(M_{p_i} \to W) \subseteq W \quad (1 \le i \le 4).$$
Because $\{p_i, p_j, y_\infty\}$ is a basis for all $i \neq j$ and $\mathrm{Hom}_{kE}(M, N) = 0$, we have $\mathrm{im}\,\iota_{M, p_i} + \mathrm{im}\,\iota_{M, p_j} + \mathrm{im}\,\iota_{M, y_\infty} = M_V$, and hence
$$A_i + A_j = W \qquad \text{for all } 1 \le i < j \le 4.$$
This pairwise-spanning property passes to every direct summand $Z = (W'; A'_1, A'_2, A'_3, A'_4)$ of $\overline{W}_M$, yielding $\dim_k A'_i + \dim_k A'_j \ge \dim_k W'$ for all $i < j$. Adding $(1, 2)$ and $(3, 4)$ gives a nonnegative $\widetilde{D}_4$-defect on every summand:
$$\partial(Z) := \sum_{i=1}^4 \dim_k A'_i - 2 \dim_k W' = (\dim_k A'_1 + \dim_k A'_2 - \dim_k W') + (\dim_k A'_3 + \dim_k A'_4 - \dim_k W') \ge 0.$$
Recall that for the four-subspace quiver $\widetilde{D}_4$, an indecomposable module has $\partial < 0$ iff it is preprojective, $\partial = 0$ iff it is regular, and $\partial > 0$ iff it is preinjective. Hence $\overline{W}_M$ has **no preprojective direct summands**; every indecomposable summand of $\overline{W}_M$ is regular or preinjective.

For any relaxed $3$-dimensional representation $R$ as in the statement, the corresponding quotient $\overline{R} = (R_V / R_{y_\infty}; \overline{R}_{p_1}, \dots, \overline{R}_{p_4})$ is the simple regular $\widetilde{D}_4$-module $S_\lambda$ of dimension $(2; 1, 1, 1, 1)$ lying at the mouth of the homogeneous tube parametrized by the cross-ratio $\lambda$. Since $\overline{W}_M$ is finite-dimensional and has no preprojective summands, its regular summands lie in only finitely many tubes $S_M \subset \mathbb{P}^1(k)$, and there are no nonzero morphisms from preinjective modules to regular modules or between distinct regular tubes. Therefore $\mathrm{Hom}_{\widetilde{D}_4}(\overline{W}_M, S_\lambda) = 0$ whenever $\lambda \notin S_M$.

Now suppose $\varphi : M \to R$ is a nonzero morphism in $\mathrm{mod}\,kE$. By the Rank-Drop Killer Lemma, $\varphi_V : M_V \to R_V$ is surjective, so the induced $\widetilde{D}_4$-morphism $\overline{\varphi} : \overline{W}_M \to \overline{R} = S_\lambda$ is surjective at the sink, hence nonzero. Thus $\lambda \in S_M$, proving $\mathrm{Hom}_{kE}(M, R) = 0$ for all $\lambda \notin S_M$. $\square$

## 4. Application to the Weyl matroid $\mathcal{W}$

In the Weyl matroid $\mathcal{W}$ (built via von Staudt arithmetic on the projective plane over $\mathbb{C}$ with independent coordinates $x, y$ on the coordinate line $L_{01}$ carrying $\{O, x_\infty, e_{01}, p_x\}$ and external point $y_\infty \notin L_{01}$), relaxing only the final commutator collinearity $\ell_0$ (setting $R_{\ell_0} = \mathbb{C}^3$ while keeping every other line of rank $2$) produces for generic $(x, y) \in \mathbb{C}^2$ a $2$-parameter family $X_{\mathrm{relax}}(x, y)$ of relaxed $3$-dimensional subspace representations of $\mathcal{W}$ with cross-ratio $x$ on $L_{01}$.

By the Theorem, for every finite-dimensional $M \in \mathrm{mod}\,\mathbb{C}E$ with $\mathrm{Hom}_{\mathbb{C}E}(M, N) = 0$, we have $\mathrm{Hom}_{\mathbb{C}E}(M, X_{\mathrm{relax}}(x, y)) = 0 = \mathrm{Hom}_{\mathbb{C}E}(X_{\mathrm{relax}}(x, y), N)$ for all generic $(x, y) \in \mathbb{C}^2$ (all $x \notin S_M$). Thus $(M, N)$ always admits a $2$-parameter family of $3$-dimensional common orthogonals and can never form a bicompact torsion pair. Moreover, by the Rank-Drop Killer Lemma, any morphism from $X_{\mathrm{relax}}(x, y)$ to a genuine rank-$3$ representation of $\mathcal{W}$ (such as $W_{\mathcal{W}}$ over the Weyl skew field) would be surjective at $V$ and hence force the three non-collinear points of $\ell_0$ to map into a $2$-dimensional plane, contradiction; so $\mathrm{Hom}(X_{\mathrm{relax}}(x, y), W_{\mathcal{W}}) = 0$ as well.
