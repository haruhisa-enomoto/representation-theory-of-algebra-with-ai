# Abelian-group-graded Cartan determinants and the complete rank-two global-dimension-three theorem

Date: 2026-11-21T21:02:57+09:00
Agent: antigravity
Status: proved/agent; not independently audited or owner-checked. Arbitrary field $k$.

## 1. General $\mathbb{Z}$-graded and $\mathbb{Z}/2$-graded Cartan reduction

Let $k$ be any field, $G$ an abelian group (written additively), and $A = \bigoplus_{g \in G} A_g$ a finite-dimensional split basic $G$-graded $k$-algebra with primitive orthogonal idempotents $e_1, \dots, e_n \in A_0$ and **$G$-homogeneous Jacobson radical $J(A)$** (automatic whenever $G$ has no $\operatorname{char}(k)$-torsion, e.g., always in $\operatorname{char} 0$, always for every torsion-free abelian group $G$ such as $\mathbb{Z}^r$ in every characteristic, and always for $G = \mathbb{Z}/2$ in $\operatorname{char} k \neq 2$; in modular characteristic $p \mid |G|$, non-homogeneous $J(A)$ can violate basicness and global dimension of $B_G$, e.g., $\mathbb{F}_2[x]/(x^2 - 1)$ with $\deg x = 1 \in \mathbb{Z}/2$). Let $C_A \in M_n(\mathbb{Z}_{\ge 0}[G])$ be the graded Cartan matrix, with entry $(C_A)_{ij} = \sum_{g \in G} \dim_k(e_i A_g e_j) \cdot g$ (left-module convention: $P_j = A e_j$, $[P_j : S_i]_G = \dim_G \operatorname{Hom}_A(P_i, P_j) = \dim_G(e_i A e_j)$).

**Proposition 1.** Assume $\operatorname{gldim}(A) < \infty$.
1. Every graded simple $S_j$ (placed in degree $0$) admits a finite minimal $G$-graded projective resolution, so $C_A \in \operatorname{GL}_n(\mathbb{Z}[G])$ and $\det C_A \in \mathbb{Z}[G]^\times$.
2. When $G = \mathbb{Z}$, $\det C_A(t) = \epsilon t^k$ for some $\epsilon \in \{+1, -1\}$ and $k \in \mathbb{Z}$ (with $k = \operatorname{Tr}(C_A'(1) C_A(1)^{-1})$).
   - If the $\mathbb{Z}$-grading is nonnegative ($A_d = 0$ for $d < 0$), then $C_A(t)^{-1} \in M_n(\mathbb{Z}[t])$, forcing $k = 0$.
   - If $A_{\bar k}$ admits **any** positive grading with semisimple degree-zero part (not necessarily compatible with the given $\mathbb{Z}$-grading), then $k = 0$ and $\epsilon = +1$. Indeed, in the linear algebraic group $\operatorname{Aut}_{\mathrm{alg}}(A_{\bar k}; e_1, \dots, e_n)$, the grading torus $\tau$ and a positive grading cocharacter $\lambda$ can be conjugated into a common maximal torus, yielding a commuting bigrading $C_A(s, t) \in M_n(\mathbb{Z}[t, t^{-1}][s])$ with $C_A(0, t) = I_n$ and $C_A(s, t)^{-1} \in M_n(\mathbb{Z}[t, t^{-1}][s])$, forcing $\det C_A(s, t) = 1$ identically and hence $\det C_A(1, t) = 1$.
3. When $G = \mathbb{Z}/2$ (writing $A = A_0 \oplus A_1$ and $C_A(t) = C_0 + t C_1$), the smash product (free $\mathbb{Z}/2$-covering algebra) $B_2 = A \# (k[\mathbb{Z}/2])^*$ is a split basic finite-dimensional $k$-algebra on $2n$ vertices with $\operatorname{gldim}(B_2) = \operatorname{gldim}(A) < \infty$ and
$$\det C(B_2) = \det(C_0 + C_1) \cdot \det(C_0 - C_1).$$
In particular, if $\det(C_0 - C_1) = -\det(C_0 + C_1)$ (for instance, if $A$ carries a $\mathbb{Z}$-grading with $k$ odd), then $B_2$ is a split basic counterexample to the Cartan determinant conjecture over $k$ of the same global dimension.

*Remark.* For any finite cyclic group $G = \mathbb{Z}/2$, a $\mathbb{Z}/2$-graded algebra $A$ with $\det(C_0 + C_1) = +1$ and $\det(C_0 - C_1) = -1$ must be ungradable (no positive grading).

## 2. Complete exclusion for rank two and global dimension at most three

**Theorem 2.** Let $k$ be any field, $G$ any abelian group, and $A = \bigoplus_{g \in G} A_g$ a finite-dimensional split basic $G$-graded $k$-algebra on $2$ vertices with $e_1, e_2 \in A_0$ and $\operatorname{gldim}(A) \le 3$.
1. $\det C_A \in \mathbb{Z}[G]^\times$ cannot be any nontrivial trivial unit $\epsilon \cdot h \neq 1$ ($\epsilon \in \{\pm 1\}$, $h \in G$).
2. Consequently, whenever $\mathbb{Z}[G]^\times = \pm G$ — in particular, for every torsion-free abelian group $G$ (such as $\mathbb{Z}^r$) and every abelian group $G$ whose elements all have orders dividing $4$ or $6$ (such as $\mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/4, \mathbb{Z}/6, (\mathbb{Z}/2)^r$, by Higman's unit theorem) — we have
$$\det C_A = 1 \in \mathbb{Z}[G] \qquad \text{identically.}$$

In particular, no split basic CDC counterexample of global dimension at most $3$ can arise as a free $\mathbb{Z}/2$-covering $A \# (k[\mathbb{Z}/2])^*$ of a $2$-vertex algebra.

*Proof.* Write the graded Cartan matrix in $\mathbb{Z}_{\ge 0}[G]$ as
$$C_A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}, \qquad a = \sum_{g \in G} a_g \cdot g, \quad b = \sum_{g \in G} b_g \cdot g, \quad c = \sum_{g \in G} c_g \cdot g, \quad d = \sum_{g \in G} d_g \cdot g,$$
with $a_0 \ge 1$ and $d_0 \ge 1$. Write $B_m \in M_2(\mathbb{Z}_{\ge 0}[G])$ ($0 \le m \le 3$) for the graded Betti matrix whose $(i, j)$-entry is the graded multiplicity of $P_i$ in the $m$-th term $Q_m(S_j)$ of the minimal $G$-graded projective resolution $0 \to Q_3(S_j) \to Q_2(S_j) \to Q_1(S_j) \to P_j \to S_j \to 0$. Then $B_0 = I_2$, $B_1$ has zero diagonal (Claim 14 / Igusa's no-loops theorem), and
$$I_2 - B_1 + B_2 - B_3 = C_A^{-1}.$$
Assume for contradiction that $\det C_A = \epsilon \cdot h$ with $\epsilon \in \{\pm 1\}$ and $h \in G$, $\epsilon h \neq 1$. Evaluating under the augmentation $\mathbb{Z}[G] \to \mathbb{Z}$ gives $\det C(A_{\mathrm{ungr}}) = \epsilon$; by Claim 11 (rank $2$, $\operatorname{gldim} \le 3$), $\epsilon = +1$. Thus $h \neq 0$ in $G$, and
$$C_A^{-1} = h^{-1} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}.$$

**Step 1 (Maximal Loewy length and collapse of $b$).** Without loss of generality, $\operatorname{Loewy}(P_1) \ge \operatorname{Loewy}(P_2)$. Since $Q_3(S_j) \hookrightarrow J Q_2(S_j)$ for $j = 1, 2$ and $J^{L_1} Q_2(S_j) = 0$ where $L_1 = \operatorname{Loewy}(P_1)$, the projective $P_1$ cannot occur as a direct summand of $Q_3(S_j)$ for either $j = 1$ or $j = 2$. Hence $(B_3)_{11} = 0$ and $(B_3)_{12} = 0$.

Entry $(1, 2)$ of $I_2 - B_1 + B_2 - B_3 = C_A^{-1}$ reads
$$(B_1)_{12} - (B_2)_{12} = h^{-1} b.$$
Every degree-$g$ arrow in $e_1(J/J^2)e_2$ contributes to $e_1 J e_2$ in the same degree $g$, so $b_g \ge ((B_1)_{12})_g$ for all $g \in G$. Because $(B_2)_{12}$ has nonnegative coefficients, we obtain the chain
$$b_g \ge ((B_1)_{12})_g \ge (h^{-1} b)_g = b_{g + h} \qquad \text{for all } g \in G.$$
- If $h$ has **infinite order** in $G$: for any $g \in G$, iterating backward gives $b_{g - m h} \ge \dots \ge b_g$ for all $m \ge 1$. Since $A$ is finite-dimensional, $b$ has finite support, so $b_{g - mh} = 0$ for $m \gg 0$, forcing $b = 0$. Then $C_A$ is lower triangular with $\det C_A = a d$, so evaluating at $1$ gives $a_+ d_+ = 1$, hence $a = d = 1$ and $\det C_A = 1$, contradicting $h \neq 0$.
- If $h$ has **finite order** $q \ge 2$ in $G$: write $H = \langle h \rangle \subset G$. Summing the chain around each coset $g + H$ forces equality at every step:
$$b = (B_1)_{12}, \qquad (B_2)_{12} = 0, \qquad h \cdot b = b.$$
Notice $b \neq 0$ (otherwise $C_A$ is lower triangular and $\det C_A = 1$ as above).

**Step 2 (Collapse of $Q_3(S_2)$ and $J^4 = 0$).** Since $(B_2)_{12} = 0$ and $(B_3)_{12} = 0$, both $Q_2(S_2)$ and $Q_3(S_2)$ consist solely of shifted copies of $P_2$. Applying the maximal-Loewy obstruction to $Q_3(S_2) \hookrightarrow J Q_2(S_2)$ (using $J^{L_2} Q_2(S_2) = 0$ where $L_2 = \operatorname{Loewy}(P_2)$) forces $Q_3(S_2) = 0$, i.e., $(B_3)_{22} = 0$.

Now entries $(1, 1)$ and $(2, 2)$ of $I_2 - B_1 + B_2 - B_3 = C_A^{-1}$ give
$$(B_2)_{11} = h^{-1} d - 1, \qquad (B_2)_{22} = h^{-1} a - 1.$$
In particular, for every $g \in G$:
$$((B_2)_{11})_g = d_{g + h} - \delta_{g, 0}, \qquad ((B_2)_{22})_g = a_{g + h} - \delta_{g, 0}.$$
Moreover, $b = (B_1)_{12}$ means every element of $e_1 J e_2$ is a linear combination of arrows $2 \to 1$, so $e_1 J^2 e_2 = 0$. Because $Q$ is bipartite (no loops), $e_1 J^3 e_2 = 0$, $e_1 J^4 e_1 = (e_1 J^2 e_2)(e_2 J^2 e_1) = 0$, $e_2 J^4 e_2 = (e_2 J e_1)(e_1 J^2 e_2)(e_2 J e_1) = 0$, and $e_2 J^4 e_1 = (e_2 J e_1)(e_1 J^3 e_1) = 0$ (as $e_1 J^3 e_1 = 0$ by bipartiteness and $J^4 = 0$ on the other corners; indeed $e_2 J^4 e_1 = (e_2 J e_1)(e_1 J^2 e_2)(e_2 J e_1) = 0$). Thus $J^4 = 0$, $L_2 \le 3$, $L_1 \le 4$, and all nonzero radical paths in $e_1 J e_1$ and $e_2 J e_2$ have length exactly $2$.

**Step 3 (Knife-edge equality between quadratic relations and $J^2 Q_2(S_2) \hookrightarrow J^3 Q_1(S_2)$).** Set $V_{12} = e_1(J/J^2)e_2$ (graded dimension $b$, total dimension $b_+$) and $V_{21} = e_2(J/J^2)e_1$ (graded dimension $(B_1)_{21}$, total dimension $r$). Write $R = b \cdot (B_1)_{21} \in \mathbb{Z}_{\ge 0}[G]$; note that $h \cdot R = R$ (since $h \cdot b = b$) and $R_+ = b_+ r$ counts both the length-$2$ paths $1 \to 2 \to 1$ and the length-$2$ paths $2 \to 1 \to 2$.

Let $I \subset T_{k^2}(Q_1)$ be the defining ideal of $A$, and let $R_{11}^{\mathrm{lead}} \subset V_{12} \otimes V_{21}$ and $R_{22}^{\mathrm{lead}} \subset V_{21} \otimes V_{12}$ be the leading length-$2$ components of $e_1 I e_1$ and $e_2 I e_2$. Because $Q$ is bipartite and $J^4 = 0$, $e_1 J^2 e_1 = e_1 J^2 e_1 / e_1 J^3 e_1$ has graded dimension $a - 1$ and $e_2 J^2 e_2$ has graded dimension $d - 1$, so for each $g \in G$:
$$\dim (R_{11}^{\mathrm{lead}})_g = R_g - (a_g - \delta_{g, 0}), \qquad \dim (R_{22}^{\mathrm{lead}})_g = R_g - (d_g - \delta_{g, 0}).$$
Since $(B_2)_{12} = \dim_G e_1(I / (JI + IJ)) e_2 = 0$, there are no minimal relations in $e_1 I e_2$; hence modulo length $\ge 4$, the vanishing $e_1 J^3 e_2 = 0$ forces
$$R_{11}^{\mathrm{lead}} \otimes V_{12} + V_{12} \otimes R_{22}^{\mathrm{lead}} = V_{12} \otimes V_{21} \otimes V_{12}.$$
Comparing total dimensions ($b_+(\dim R_{11}^{\mathrm{lead}} + \dim R_{22}^{\mathrm{lead}}) \ge b_+^2 r$) yields
$$(b_+ r - a_+ + 1) + (b_+ r - d_+ + 1) \ge b_+ r \implies a_+ + d_+ \le b_+ r + 2.$$

On the other hand, since $Q_3(S_2) = 0$, the exact sequence $0 \to Q_2(S_2) \to Q_1(S_2) \to J P_2 \to 0$ gives an embedding $Q_2(S_2) \hookrightarrow J Q_1(S_2)$, hence an embedding $J^2 Q_2(S_2) \hookrightarrow J^3 Q_1(S_2)$. In each $G$-degree $g$:
- $Q_1(S_2)$ has $S_2$-multiplicity $b c$, of which $b \cdot (B_1)_{21} = R$ lies in $J Q_1(S_2) / J^2 Q_1(S_2)$, so $e_2 J^3 Q_1(S_2)$ has graded dimension at most $b c - R$ coefficientwise.
- $e_2 J^2 Q_2(S_2)$ has graded dimension $(B_2)_{22} \cdot (d - 1) = (h^{-1} a - 1)(d - 1) = h^{-1} a d - h^{-1} a - d + 1$. Since $a d = h + b c$ and $h^{-1} b c = b c$, this simplifies to
$$e_2 J^2 Q_2(S_2) \text{ has graded dimension } b c + 2 - h^{-1} a - d.$$
Comparing coefficients of $g \in G$ in $b c + 2 - h^{-1} a - d \le b c - R$ yields
$$a_{g + h} + d_g \ge R_g + 2 \delta_{g, 0} \qquad \text{for all } g \in G.$$
Summing over all $g \in G$ gives $a_+ + d_+ \ge R_+ + 2 = b_+ r + 2$. Together with $a_+ + d_+ \le b_+ r + 2$, every inequality is an equality:
$$a_{g + h} + d_g = R_g + 2 \delta_{g, 0} \qquad \text{for all } g \in G.$$

**Step 4 (Parity and mod-$4$ contradiction on the coset $H = \langle h \rangle$).** Every linearly independent leading length-$2$ relation in $(R_{11}^{\mathrm{lead}})_g$ remains linearly independent modulo $JI + IJ \subset T_{\ge 3}$, so $\dim(R_{11}^{\mathrm{lead}})_g \le ((B_2)_{11})_g$ for every $g \in G$. Substituting $R_g = R_{g - h} = a_g + d_{g - h} - 2 \delta_{g, h}$ into $\dim(R_{11}^{\mathrm{lead}})_g = R_g - a_g + \delta_{g, 0}$ gives:
- for $g = 0$: $d_{-h} + 1 \le d_h - 1$, i.e., $d_{-h} + 2 \le d_h$;
- for $g = h$: $d_0 - 2 \le d_{2h}$;
- for $g \notin \{0, h\}$: $d_{g - h} \le d_{g + h}$.

Summing both sides over all $g \in G$ gives $d_+ - 1 \le d_+ - 1$, forcing **equality for every $g \in G$**:
$$d_h = d_{-h} + 2, \qquad d_{2h} = d_0 - 2, \qquad d_{g + h} = d_{g - h} \quad (g \notin \{0, h\}).$$
Restrict to the subgroup $H = \langle h \rangle$ of order $q \ge 2$:
- If $q$ is **even**, the odd multiples of $h$ give $d_h = d_{3h} = \dots = d_{(q-1)h} = d_{-h} = d_h - 2$, a contradiction ($0 = -2$).
- If $q \ge 3$ is **odd**, then on $H$ we obtain $d_{r h} = x$ for $r \in \{0, 1, 3, 5, \dots, q-2\}$ and $d_{r h} = x - 2$ for $r \in \{2, 4, \dots, q-1\}$, while on every other coset $s + H$ ($s \notin H$), $d_{g+h} = d_{g-h}$ for all $g \in s + H$ forces $d$ to be constant on $s + H$ (since $\gcd(2, q) = 1$). Solving $a_{g + h} = R_g + 2 \delta_{g, 0} - d_g$ (using $R_{g+h} = R_g$) likewise yields that $a$ is constant on every coset $s + H$ ($s \notin H$), and on $H$ takes values $a_{r h} = y + 2$ for $r \in \{0, 1, 3, \dots, q-2\}$ and $a_{r h} = y$ for $r \in \{2, 4, \dots, q-1\}$ (with $y = R_0 - x$).

Writing $S = \sum_{j=1}^{(q-1)/2} (2j h) \in \mathbb{Z}[G]$, both $a + 2 S$ and $d + 2 S$ are constant on every coset of $H$ in $G$. Since multiplying by an $H$-coset-constant element of $\mathbb{Z}[G]$ preserves $H$-coset-constancy, and $b c$ is $H$-coset-constant (as $h \cdot b = b$), we obtain
$$h = a d - b c \equiv 4 S^2 \pmod{\text{$H$-coset-constant elements of }\mathbb{Z}[G]}.$$
Evaluating the difference between the $h$-coefficient and the $0$-coefficient of both sides (which kills every $H$-coset-constant element) gives $1 \equiv 0 \pmod 4$, a contradiction. $\blacksquare$

## Canonical implications

- Introduces the $\mathbb{Z}$-graded and $\mathbb{Z}/2$-graded Cartan reduction (Proposition 1) as a general mechanism for testing ungradable finite-global-dimension algebras (with global dimension $\ge 4$ or rank $\ge 3$).
- Completely closes the abelian-graded rank-two, global-dimension-three cell over every field for all trivial units of $\mathbb{Z}[G]$ (Theorem 2), extending Claim 11 to arbitrary torsion-free abelian gradings and all finite abelian gradings of exponent dividing $4$ or $6$.
