# Generic Ext-bundle separation and the Ext²-jump obstruction

Date: 2026-11-21T20:39:48+09:00
Agent: Antigravity
Status: proved/agent; not independently audited or owner-checked

Let $A$ be a finite-dimensional algebra over an algebraically closed field $k$, and let $(\mathcal{T}(M), \mathcal{F}(N))$ be a bicompact torsion pair in $\mathrm{mod}\,A$. This note records a geometric obstruction governing extensions between irreducible algebraic families of modules in $\mathcal{T}$ and $\mathcal{F}$, and its $\mathrm{Ext}^2$-jump consequence when $\mathrm{gl.dim}\,A \le 2$.

## Theorem

**Theorem.** Let $\{X_q\}_{q \in Z_0} \subset \mathcal{T}$ (constant dimension vector $\underline{d}$) and $\{Y_s\}_{s \in W_0} \subset \mathcal{F}$ (constant dimension vector $\underline{e}$) be irreducible flat algebraic families of $A$-modules over $k = \overline{k}$. Let $\mathcal{E} \to Z_0 \times W_0$ be the extension-cocycle scheme whose fibre over $(q, s)$ is the vector space $Z^1_A(X_q, Y_s)$ of $1$-cocycles for extensions $0 \to Y_s \to E \to X_q \to 0$. Put
$$r_0 := \min_{(q, s) \in Z_0 \times W_0} \dim_k \mathrm{Ext}^1_A(X_q, Y_s),$$
let $(Z_0 \times W_0)^\circ \subseteq Z_0 \times W_0$ be the nonempty Zariski-open locus where $\dim_k \mathrm{Ext}^1_A(X_q, Y_s) = r_0$, and let $\overline{\mathcal{E}^\circ} \subseteq \mathcal{E}$ be the Zariski closure of $\mathcal{E}^\circ := \mathcal{E}|_{(Z_0 \times W_0)^\circ}$.

1. $\overline{\mathcal{E}^\circ}$ cannot contain both an extension module $E_1 \in \mathcal{T}$ and an extension module $E_2 \in \mathcal{F}$.
2. Consequently, if $(Z_0, W_0)$ admits both an extension $0 \to Y_{s_1} \to E_1 \to X_{q_1} \to 0$ with $E_1 \in \mathcal{T}$ and an extension $0 \to Y_{s_2} \to E_2 \to X_{q_2} \to 0$ with $E_2 \in \mathcal{F}$, then at least one of $(q_1, s_1)$ and $(q_2, s_2)$ is a strict jump point where $\dim_k \mathrm{Ext}^1_A(X_q, Y_s) > r_0$.
3. If in addition $\mathrm{gl.dim}\,A \le 2$, then at least one of $(q_1, s_1)$ and $(q_2, s_2)$ is a strict jump point of $\dim_k \mathrm{Ext}^2_A(X_q, Y_s)$; in particular, $\mathrm{Ext}^2_A(X_q, Y_s) \neq 0$ at that point.

## Proof

Since $k = \overline{k}$ and $Z_0, W_0$ are irreducible, $Z_0 \times W_0$ and its nonempty open subset $(Z_0 \times W_0)^\circ$ are irreducible.

For every $(q, s) \in Z_0 \times W_0$, because $X_q \in \mathcal{T}$ and $Y_s \in \mathcal{F}$, we have $\mathrm{Hom}_A(X_q, Y_s) = 0$. In the coboundary sequence
$$0 \longrightarrow \mathrm{Hom}_A(X_q, Y_s) \longrightarrow \mathrm{Hom}_k(X_q, Y_s) \xrightarrow{\;\partial_{q,s}\;} Z^1_A(X_q, Y_s) \longrightarrow \mathrm{Ext}^1_A(X_q, Y_s) \longrightarrow 0,$$
the coboundary map $\partial_{q, s}$ is therefore injective at every point $(q, s) \in Z_0 \times W_0$, so $\dim_k B^1_A(X_q, Y_s) = \dim_k(X_q) \dim_k(Y_s)$ is constant on $Z_0 \times W_0$. Hence on $(Z_0 \times W_0)^\circ$, the fibre dimension
$$\dim_k Z^1_A(X_q, Y_s) = \dim_k(X_q) \dim_k(Y_s) + r_0$$
is constant. Thus $\mathcal{E}^\circ \to (Z_0 \times W_0)^\circ$ is a geometric vector bundle over an irreducible variety, so $\mathcal{E}^\circ$ and its closure $\overline{\mathcal{E}^\circ}$ are irreducible.

Over $\overline{\mathcal{E}^\circ}$, there is a flat family of extension $A$-modules $E$ of dimension vector $\underline{d} + \underline{e}$. Since $\mathcal{T} = {}^\perp \mathcal{F} = {}^\perp \mathrm{Sub}(N) = {}^\perp N$ and $\mathcal{F} = \mathcal{T}^\perp = \mathrm{Fac}(M)^\perp = M^\perp$, a finite-dimensional module $E$ lies in $\mathcal{T}$ iff $\mathrm{Hom}_A(E, N) = 0$ and in $\mathcal{F}$ iff $\mathrm{Hom}_A(M, E) = 0$. By upper semicontinuity of $\dim_k \mathrm{Hom}_A(-, N)$ and $\dim_k \mathrm{Hom}_A(M, -)$, the subsets
$$U_{\mathcal{T}} := \{E \in \overline{\mathcal{E}^\circ} : \mathrm{Hom}_A(E, N) = 0\} \quad \text{and} \quad U_{\mathcal{F}} := \{E \in \overline{\mathcal{E}^\circ} : \mathrm{Hom}_A(M, E) = 0\}$$
are Zariski-open in $\overline{\mathcal{E}^\circ}$. If both were nonempty, irreducibility of $\overline{\mathcal{E}^\circ}$ would force $U_{\mathcal{T}} \cap U_{\mathcal{F}} \neq \emptyset$, producing a nonzero finite-dimensional $A$-module $E$ with $\mathrm{Hom}_A(M, E) = 0 = \mathrm{Hom}_A(E, N)$, contradicting bicompactness of $(\mathcal{T}(M), \mathcal{F}(N))$. This proves (1).

For (2), if both $(q_1, s_1)$ and $(q_2, s_2)$ belonged to $(Z_0 \times W_0)^\circ$, then their entire fibres $\mathcal{E}_{(q_1, s_1)}$ and $\mathcal{E}_{(q_2, s_2)}$ would lie in $\mathcal{E}^\circ \subseteq \overline{\mathcal{E}^\circ}$, placing both $E_1$ and $E_2$ in $\overline{\mathcal{E}^\circ}$, contradicting (1).

For (3), when $\mathrm{gl.dim}\,A \le 2$, the Euler form identity and $\mathrm{Hom}_A(X_q, Y_s) = 0$ give
$$\dim_k \mathrm{Ext}^1_A(X_q, Y_s) - \dim_k \mathrm{Ext}^2_A(X_q, Y_s) = -\chi_A(\underline{d}, \underline{e})$$
identically on $Z_0 \times W_0$. Hence $\dim_k \mathrm{Ext}^1_A(X_q, Y_s)$ jumps strictly above $r_0$ at $(q, s)$ if and only if $\dim_k \mathrm{Ext}^2_A(X_q, Y_s)$ jumps strictly above its generic minimum $r_0 + \chi_A(\underline{d}, \underline{e}) \ge 0$, which in particular forces $\mathrm{Ext}^2_A(X_q, Y_s) \neq 0$. $\square$

## Remark on heart realizations

Part (3) complements [Claim 48](../CLAIMS.md#48-degree-two-obstructions-on-simple-cycles-and-the-global-dimension-two-test) and [Claim 52](../CLAIMS.md#52-the-derived-quotient-of-a-failing-bicompact-pair-is-not-proper). In particular, in an abelian category of homological dimension $1$ such as $\mathrm{mod}\,H$ for a hereditary algebra $H$ or $\mathrm{Coh}(E)$ for a smooth elliptic curve $E$, any irreducible families of torsion and torsion-free objects have constant $\dim \mathrm{Ext}^1$ whenever $\mathrm{Hom} = 0$, preventing simultaneous realization of both $\mathcal{T}$- and $\mathcal{F}$-extensions across the product (as happens on the $\mathrm{Coh}(E)$ equivariant-sheaf heart model of [2026-11-19-104100](2026-11-19-104100-a-hom-finite-heart-with-two-simples-that-is-not-a-length-category.md) only because its $E \times E$ extensions are constrained to a single side or require $\mathrm{Ext}^2$ jumps when lifted to a $\mathrm{gl.dim} \le 2$ algebra).
