# Plane quartic realization, cyclic Ext²-smoothness, and castled models for generic (3,4,4) chains

Date: 2026-11-21T20:39:50+09:00
Agent: Antigravity
Status: proved/agent; not independently audited or owner-checked

By [Claim 61](../CLAIMS.md#61-surviving-paths-and-castling-of-relation-tensors-give-additional-every-field-cases), [Claim 67](../CLAIMS.md#67-three-arrows-on-each-cut-satisfy-asai-over-every-field-for-every-space-of-quadratic-relations), and [Claim 68](../CLAIMS.md#68-two-ordinary-pencils-with-a-single-rational-graph-give-uniform-arithmetic-openness-in-arbitrary-arrow-counts), all three-vertex quadratic chains with $(3, 3, *)$ arrow-and-relation counts satisfy Asai's conjecture over every field, and the first generic terminal tensor left unresolved by castling and two-pencil markings has sizes $(3, 4, 4)$. This note establishes the algebraic geometry of generic $(3, 4, 4)$ chains, their cyclic partner $(4, 4, 3)$, their castled $14$-dimensional algebra $(3, 4, 8)$, their cyclic $\mathrm{Ext}^2$-smoothness in small dimension vectors, and an explicit verified smooth non-symmetrizable integer witness.

## 1. Smooth plane quartic realization and dual Ulrich bundles

Let $k = \overline{k}$, and let $T \in U_0 \otimes U_1 \otimes U_2$ be a tensor of dimensions $(3, 4, 4)$, encoded by three $4 \times 4$ matrices $M_1, M_2, M_3$ with $M(x) = x_1 M_1 + x_2 M_2 + x_3 M_3$ for $x \in \mathbb{P}(U_0^*) = \mathbb{P}^2$. Write $A_{(3,4,4)}$ for the split three-vertex quadratic chain $0 \to 1 \to 2$ with $3$ arrows $X_1, X_2, X_3 : 0 \to 1$, $4$ arrows $Y_1, \dots, Y_4 : 1 \to 2$, and $4$ relations $\sum_{i,j} T_{ij\ell} Y_j X_i = 0$ ($\ell = 1, \dots, 4$), where $(M_i)_{\ell j} = T_{ij\ell}$. Write $A_{(4,4,3)}$ for the cyclic placement with $4$ arrows $Y_j : 0 \to 1$, $4$ arrows $Z_\ell : 1 \to 2$, and $3$ relations $\sum_{j,\ell} T_{ij\ell} Z_\ell Y_j = 0$ ($i = 1, 2, 3$).

Assume the generic condition that the plane quartic
$$C := \{x \in \mathbb{P}^2 : \det M(x) = 0\}$$
is smooth (genus $g = 3$). Then $\mathrm{rank}\,M(x) = 3$ for every $x \in C$ (since a point of rank $\le 2$ would make all $3 \times 3$ cofactors, hence $\nabla(\det M)$, vanish, giving a singular point of $C$).

**Proposition 1 (Determinantal realization and very ample Ulrich embeddings).**
1. The cokernel sheaves $\mathcal{L} := \mathrm{coker}(M(x) : \mathcal{O}_{\mathbb{P}^2}(-1)^4 \to \mathcal{O}_{\mathbb{P}^2}^4)$ and $\mathcal{M} := \mathrm{coker}(M(x)^T : \mathcal{O}_{\mathbb{P}^2}(-1)^4 \to \mathcal{O}_{\mathbb{P}^2}^4)$ are Ulrich line bundles of degree $6$ on $C$ ($h^0(\mathcal{L}(-1)) = h^0(\mathcal{M}(-1)) = 0$, $h^0(\mathcal{L}) = h^0(\mathcal{M}) = 4$) related by $\mathcal{L} \otimes \mathcal{M} \cong \mathcal{O}_C(3)$.
2. Both $|\mathcal{L}|$ and $|\mathcal{M}|$ are very ample embeddings $C \hookrightarrow \mathbb{P}^3$ of degree $6$.
3. The algebra $A_{(3,4,4)}$ is canonically isomorphic to the endomorphism algebra
   $$A_{(3,4,4)} \cong \mathrm{End}_C\big(\mathcal{O}_C \oplus \mathcal{O}_C(1) \oplus \mathcal{L}(1)\big)$$
   (equivalently, its $4$-dimensional relation space $R \subset U_0 \otimes U_1$ is $\ker\big(H^0(\mathcal{O}_C(1)) \otimes H^0(\mathcal{L}) \to H^0(\mathcal{L}(1))\big)$).
4. For each $s \in C$, the linear system $|\mathcal{L}(-1) \otimes \mathcal{O}_C(s)|$ contains a unique effective degree-$3$ trisecant divisor $D_s$ of $C \subset \mathbb{P}^3$, giving a canonical isomorphism $H^0(\mathcal{L}(-D_s)) \cong H^0(\mathcal{O}_C(1) - s)$ whose exterior square $\wedge^2 H^0(\mathcal{O}_C(1) - s) \subset R$ is the unique rank-$2$ relation in $\ker M(s)^T$. The rank-$\le 2$ locus in $\mathbb{P}(R) = \mathbb{P}^3$ is precisely $C_2 := \phi_{|\mathcal{M}|}(C)$.
5. The tensor $T$ is symmetrizable (i.e., there exists $S \in \mathrm{GL}_4(k)$ with $S M_i = M_i^T S^T$ for $i = 1, 2, 3$) if and only if $\mathcal{L} \cong \mathcal{M}$, i.e., $\mathcal{L}^{\otimes 2} \cong \mathcal{O}_C(3)$.

*Proof.* (1) is Beauville's classical correspondence for smooth determinantal plane curves: since $M(x)$ has rank $3$ everywhere on smooth $C$, $\mathcal{L}$ is a line bundle on $C$ with minimal resolution $0 \to \mathcal{O}_{\mathbb{P}^2}(-1)^4 \xrightarrow{M(x)} \mathcal{O}_{\mathbb{P}^2}^4 \to \mathcal{L} \to 0$, giving $h^0(\mathcal{L}(-1)) = 0$, $h^0(\mathcal{L}) = 4$, and $\chi(\mathcal{L}) = 4 = \deg \mathcal{L} - 3 + 1$, so $\deg \mathcal{L} = 6$. Applying $\mathcal{H}om_{\mathbb{P}^2}(-, \mathcal{O}_{\mathbb{P}^2}(-1))$ gives $\mathcal{E}xt^1_{\mathbb{P}^2}(\mathcal{L}, \mathcal{O}_{\mathbb{P}^2}(-1)) \cong \mathcal{L}^{-1}(3) \cong \mathcal{M}$.

(2) Since $C$ is a smooth plane quartic, $K_C \cong \mathcal{O}_C(1)$. For any two points $p, q \in C$ (possibly equal), Riemann–Roch gives $h^0(\mathcal{L}(-p-q)) = 2 + h^0(K_C \otimes \mathcal{L}^{-1}(p+q))$. Since $\deg(K_C \otimes \mathcal{L}^{-1}(p+q)) = 4 - 6 + 2 = 0$, this $h^0$ is nonzero iff $\mathcal{L}(-1) \cong \mathcal{O}_C(p+q)$, which would force $h^0(\mathcal{L}(-1)) \ge 1$, contradicting the Ulrich property. Hence $h^0(\mathcal{L}(-p-q)) = h^0(\mathcal{L}) - 2$ for all $p, q \in C$, so $|\mathcal{L}|$ is very ample; identically for $|\mathcal{M}|$.

(3) From the resolution of $\mathcal{L}$ twisted by $\mathcal{O}(1)$ we get $\deg \mathcal{L}(1) = 10$, $h^0(\mathcal{L}(1)) = 8$, and an exact sequence $0 \to H^0(\mathcal{O}_{\mathbb{P}^2})^4 \xrightarrow{M} H^0(\mathcal{O}_{\mathbb{P}^2}(1))^4 \to H^0(\mathcal{L}(1)) \to 0$. Since $H^0(\mathcal{O}_{\mathbb{P}^2}(1)) = H^0(\mathcal{O}_C(1)) \cong k^3$ and $H^0(\mathcal{L}) \cong k^4$, the multiplication map $H^0(\mathcal{O}_C(1)) \otimes H^0(\mathcal{L}) \to H^0(\mathcal{L}(1))$ is surjective with $4$-dimensional kernel given by the columns of $M(x)$, identifying $A_{(3,4,4)}$ with $\mathrm{End}_C(\mathcal{O}_C \oplus \mathcal{O}_C(1) \oplus \mathcal{L}(1))$.

(4) For $s \in C$, $\deg(\mathcal{L}(-1)(s)) = 3 = g$. Since $\mathcal{O}_C(1) \otimes \mathcal{L}^{-1}(1)(-s) = \mathcal{M}(-1)(-s)$ has degree $1$ and $h^0(\mathcal{M}(-1)) = 0$, we have $h^0(\mathcal{M}(-1)(-s)) = 0$, so Riemann–Roch gives $h^0(\mathcal{L}(-1)(s)) = 1$ for *every* $s \in C$. Let $D_s$ be the unique effective divisor in $|\mathcal{L}(-1)(s)|$; then $\mathcal{L}(-D_s) \cong \mathcal{O}_C(1)(-s)$ has $h^0 = 2$, so $D_s$ is a trisecant of $C \subset \mathbb{P}^3$ and $\wedge^2 H^0(\mathcal{O}_C(1)(-s)) \subset \ker(H^0(\mathcal{O}_C(1)) \otimes H^0(\mathcal{L}) \to H^0(\mathcal{L}(1)))$ is a rank-$2$ relation annihilated by evaluation at $s$. Conversely, a $3 \times 4$ matrix in $R$ has rank $\le 2$ iff it has a nonzero left kernel vector $s \in \mathbb{P}^2$, which forces $\det M(s) = 0$, so $s \in C$ and the relation is the unique element of $\ker M(s)^T$, giving $C_2 = \phi_{|\mathcal{M}|}(C) \subset \mathbb{P}(R)$.

(5) An isomorphism $\mathcal{L} \xrightarrow{\sim} \mathcal{M} = \mathcal{E}xt^1_{\mathbb{P}^2}(\mathcal{L}, \mathcal{O}_{\mathbb{P}^2}(-1))$ corresponds to a nondegenerate bilinear pairing $\mathcal{L} \otimes \mathcal{L} \to \mathcal{O}_C(3)$, which is automatically symmetric since $\mathcal{L}$ is a line bundle; lifting it to the minimal $\mathbb{P}^2$-resolution of $\mathcal{L}$ yields $S \in \mathrm{GL}_4(k)$ with $S M(x) = M(x)^T S^T$, and conversely. $\square$

## 2. Cyclic $\mathrm{Ext}^2$-duality and small-dimension smoothness

For any module $M = (V_0, V_1, V_2; X, Y)$ over $A_{(3,4,4)}$, computing $\mathrm{Ext}^2_{A_{(3,4,4)}}(M, M)$ from the minimal projective resolution of the quadratic algebra $A_{(3,4,4)}$ (whose $2$-syzygy space is $R \cong U_2^*$ at paths $0 \to 2$) yields the canonical identification
$$\mathrm{Ext}^2_{A_{(3,4,4)}}(M, M)^* \cong \big\{ Z \in \mathrm{Hom}_k(V_2, V_0)^4 : T(X, Z) = 0 \text{ and } T(Z, Y) = 0 \big\},$$
i.e., triples $(X, Y, Z)$ forming critical points of the cyclic cubic superpotential $W = \sum_{i,j,\ell} T_{ij\ell} \mathrm{tr}(Z_\ell Y_j X_i)$. Dually, for a module $M' = (V_1, V_2, V_0; Y, Z)$ over the cyclic partner $A_{(4,4,3)}$,
$$\mathrm{Ext}^2_{A_{(4,4,3)}}(M', M')^* \cong \big\{ X \in \mathrm{Hom}_k(V_0, V_1)^3 : T(X, Y) = 0 \text{ and } T(X, Z) = 0 \big\}.$$
Thus a module with nonzero $\mathrm{Ext}^2(M, M)$ over $A_{(3,4,4)}$ corresponds symmetrically to one over $A_{(4,4,3)}$.

For $z \in k^4$ and $y \in k^4$, write $N(z)$ and $N'(y)$ for the $3 \times 4$ matrices with entries $N(z)_{i\ell} = \sum_j T_{ij\ell} z_j = (M_i z)_\ell$ and $N'(y)_{ij} = \sum_\ell T_{ij\ell} y_\ell = (M_i^T y)_j$.

**Proposition 2 (Absence of small faithful critical points).** Assume $C = \{\det M(x) = 0\}$ is smooth (hence $M(x)$ has empty rank-$\le 2$ locus in $\mathbb{P}^2$).
1. Every faithful $(1, 1, 1)$ module over $A_{(3,4,4)}$ (parametrized by $C$) and every faithful $(1, 1, 1)$ module over $A_{(4,4,3)}$ has $\mathrm{Ext}^2(M, M) = 0$.
2. If in addition the rank-$\le 1$ loci of $N(z)$ and $N'(y)$ in $\mathbb{P}^3$ are empty (generic codimension $6 > 3$), then there is no indecomposable faithful critical point of $W$ (with $X, Y, Z$ all nonzero and no simple summands) in dimensions $(1, 2, 1)$, $(1, 1, 2)$, or $(2, 1, 1)$.

*Proof.* (1) A $(1, 1, 1)$ critical point has nonzero $x \in k^3$, $y \in k^4$, $z \in k^4$ satisfying $M(x)^T y = 0$, $M(x) z = 0$, and $y^T M_i z = 0$ ($i = 1, 2, 3$). The first two force $x \in C$ and $\mathrm{rank}\,M(x) = 3$, so the adjugate matrix satisfies $\mathrm{adj}(M(x)) = c \cdot z y^T$ with $c \neq 0$. By Jacobi's derivative formula,
$$\frac{\partial \det M}{\partial x_i}(x) = \mathrm{tr}\big(\mathrm{adj}(M(x)) M_i\big) = c \cdot y^T M_i z = 0 \qquad (i = 1, 2, 3),$$
contradicting smoothness of $C$.

(2) At $(1, 2, 1)$ on $A_{(3,4,4)}$, if $X : k \to (k^2)^3$ has rank $2$ (otherwise the module splits off a simple summand or has a $1$-dim image reducing to $(1, 1, 1)$), then $T(X, Z) = 0$ says the $2$-dimensional row space of $X$ in $k^3$ lies in the left kernel of $N'(z)$ (or $N(z)$ depending on convention), forcing $\mathrm{rank}\,N(z) \le 1$, impossible for $z \neq 0$. At $(2, 1, 1)$, $T(X, Y) = 0$ forces $\mathrm{rank}\,N'(y) \le 1$, impossible for $y \neq 0$. At $(1, 1, 2)$, $X = x \in \mathbb{P}^2$ is a single point, and $T(X, Y) = 0$ places both components of $Y$ inside $\ker M(x)^T$, which has dimension $\le 1$ since $M(x)$ has empty rank-$\le 2$ locus; hence the two components of $Y$ are linearly dependent and the $(1, 1, 2)$ module splits off $S_2$. $\square$

## 3. Castled 14-dimensional model $A'_{(3,4,8)}$ and cyclic partner $A_{(4,4,3)}$

By [Claim 61](../CLAIMS.md#61-surviving-paths-and-castling-of-relation-tensors-give-additional-every-field-cases), castling $A_{(3,4,4)}$ on its relation mode replaces $r = 4$ relations by $3 \cdot 4 - 4 = 8$ relations (leaving $4$ surviving paths), yielding a $14$-dimensional three-vertex algebra $A'_{(3,4,8)}$ (3 vertices + 3 arrows + 4 arrows + 4 surviving paths) that shares the exact same Asai status as $A_{(3,4,4)}$.

**Proposition 3.**
1. For smooth $C$, $A'_{(3,4,8)}$ has no faithful $(1, 1, 1)$ modules, and its faithful $(1, 2, 1)$ bricks (up to isomorphism) are parametrized by the smooth degree-$6$ genus-$3$ curve $C_2 = \phi_{|\mathcal{M}|}(C) \subset \mathbb{P}^3$.
2. On the cyclic partner $A_{(4,4,3)}$, choosing $M_1$ invertible and setting $A = M_1^{-1} M_2$, $B = M_1^{-1} M_3$, [Claim 69](../CLAIMS.md#69-full-rectangular-matrix-factors-preserve-the-hereditary-arithmetic-openness-test) identifies modules with injective first cut and surjective second cut with pairs of subspaces $U \subseteq W \subseteq k^4 \otimes V$ satisfying $(A \otimes 1_V)(U) \subseteq W$ and $(B \otimes 1_V)(U) \subseteq W$.

*Proof.* (1) A faithful $(1, 1, 1)$ module over $A'_{(3,4,8)}$ is a rank-$1$ element $x \otimes y \in k^3 \otimes k^4$ annihilating the $8$-dimensional orthogonal complement $R^\perp$, i.e., a rank-$1$ element of $R$. By Proposition 1(4), every nonzero element of $R$ has rank $2$ or $3$ (if a rank-$1$ tensor $x \otimes y$ lay in $R$, then $M(x')$ would vanish on a rank-$1$ slice for a whole line of $x' \in \mathbb{P}^2$, contradicting $\mathrm{rank}\,M(x) \ge 3$ on $\mathbb{P}^2$). Similarly, a $(1, 2, 1)$ module over $A'_{(3,4,8)}$ with $X : k \to (k^2)^3$ surjective and $Y : (k^2)^4 \to k$ injective gives a rank-$2$ element $\sum_{i,j} (Y_j X_i) e_i \otimes f_j \in R$, whose projectivization lies in $C_2 = \phi_{|\mathcal{M}|}(C) \subset \mathbb{P}(R)$ by Proposition 1(4); conversely each rank-$2$ tensor in $\mathbb{P}(R)$ has a unique factorization $Y X$ up to $\mathrm{GL}_2(k)$, giving a faithful $(1, 2, 1)$ brick.

(2) Immediate from [Claim 69](../CLAIMS.md#69-full-rectangular-matrix-factors-preserve-the-hereditary-arithmetic-openness-test), taking $U = \mathrm{im}(Y : V_0 \to k^4 \otimes V_1)$ and $W = \ker(Z : k^4 \otimes V_1 \to V_2)$ with the three relation matrices $I_4, A, B$. $\square$

## 4. Explicit verified smooth non-symmetrizable integer witness

Over $\mathbb{Q}$, consider the $(3, 4, 4)$ tensor $M(x) = x_1 M_1 + x_2 M_2 + x_3 M_3$ with
$$M_1 = I_4, \qquad M_2 = \begin{pmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 1 & 0 & 0 & 0 \end{pmatrix}, \qquad M_3 = \begin{pmatrix} 0 & 0 & 1 & 1 \\ 1 & 0 & 0 & 2 \\ 0 & -1 & 0 & 1 \\ 2 & 1 & -1 & 0 \end{pmatrix}.$$
Exact symbolic computation over $\mathbb{Q}$ (SymPy Gröbner bases and linear algebra) verifies all five generic properties simultaneously:
1. **Smooth plane quartic:** $\det M(x) = x_1^4 - 3 x_1^2 x_3^2 + 4 x_1 x_2^2 x_3 + 8 x_1 x_2 x_3^2 + 4 x_1 x_3^3 - x_2^4 - 3 x_2^3 x_3 - 4 x_2^2 x_3^2 - 2 x_2 x_3^3 + 2 x_3^4$, whose Jacobian ideal contains $x_3^7$ and has empty zero locus in $\mathbb{P}^2_{\overline{\mathbb{Q}}}$.
2. **Empty rank-$\le 2$ locus of $M(x)$:** the ideal of $3 \times 3$ minors of $M(x)$ has Gröbner basis generating $(x_1, x_2, x_3)^3$.
3. **Empty rank-$\le 1$ loci of $N(z)$ and $N'(y)$:** the ideals of $2 \times 2$ minors of both $N(z)$ and $N'(y)$ contain pure powers of each coordinate $z_1, z_2, z_3, z_4$ in $\mathbb{Q}[z_1, z_2, z_3, z_4]$.
4. **Non-symmetrizable:** the linear system $S M_i = M_i^T S^T$ ($i = 1, 2, 3$) has only the trivial solution $S = 0$, so $\mathcal{L}^{\otimes 2} \not\cong \mathcal{O}_C(3)$ in $\mathrm{Pic}(C)$.
5. **Brick as a $K_3$-module:** the $(4, 4)$ representation $(k^4, k^4; M_1, M_2, M_3)$ has scalar endomorphism ring $k$.

Whether generic $(3, 4, 4)$ chains satisfy universal arithmetic openness (and whether non-torsion of $\mathcal{L} \otimes \mathcal{M}^{-1} = \mathcal{L}^{\otimes 2}(-3) \in \mathrm{Jac}(C)$ produces arithmetic jumps in higher dimensions) remains open.
