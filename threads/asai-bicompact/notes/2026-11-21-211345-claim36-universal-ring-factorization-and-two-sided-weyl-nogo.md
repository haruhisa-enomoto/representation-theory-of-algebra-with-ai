# Bimodular factorization, bounded derivation degree, and the two-sided Weyl no-go for the Claim 36 universal ring

Date: 2026-11-21T21:13:45+09:00
Agent: Antigravity
Status: proved/agent; not independently audited or owner-checked

By [Claim 36](../CLAIMS.md#36-a-projective-coefficient-with-two-marked-evaluations-tests-the-unrestricted-conjecture-over-each-field), Asai's bicompact conjecture over a field $k$ is equivalent to the following ring-theoretic statement: given a finite-dimensional $k$-algebra $L$, four mutually orthogonal idempotents $f, g, u, v \in L$, and radical elements $j \in g L f \cap \mathrm{rad}\,L$, $h \in u L v \cap \mathrm{rad}\,L$ satisfying the corner equality
$$u L f \;=\; h L f \;+\; u L j,$$
consider the universal one-sided inversion ring
$$U \;:=\; L\langle j', h' \rangle \; / \; \big(\, j' = f j' g,\;\; h' = v h' u,\;\; j' j = f,\;\; h h' = u \,\big).$$
Full Asai holds over $k$ if and only if every nonzero such ring $U$ admits a nonzero finite-dimensional left module.

This note analyzes the internal structure of $U$ and its two-sided quotient $L_\Sigma := L\langle j^{-1}, h^{-1} \rangle = U / (\bar{q}, \bar{p})$ (where $q = j j',\; \bar{q} = g - q,\; p = h' h,\; \bar{p} = v - p$). We establish:
1. **Bimodular factorization of $L_\Sigma$:** the corner equality $u L f = h L f + u L j$ forces $R_h \cdot R_j \subseteq R_j + R_h$ and $L_\Sigma = R_j \cdot R_h$, where $R_j = L\langle j^{-1} \rangle$ and $R_h = L\langle h^{-1} \rangle$, with canonical filtrations of $(R_j + R_h)/R_h$ by finite-dimensional left $R_h$-modules.
2. **Exact no-go theorem for two-sided localization:** even when $u L f = h L f + u L j$, $f + u$ is full, $\mathrm{gl.dim}\,L = 2$, $(\mathrm{rad}\,L)^4 = 0$, $j$ and $h$ are two-sided regular ($\mathrm{pd}\,M \le 1$, $\mathrm{id}\,N \le 1$), and $L_\Sigma$ is stably finite and embeds in a rank ultraproduct over $\overline{\mathbb{F}_p}$, the two-sided localization $L_\Sigma$ can be Morita equivalent to the first Weyl algebra $A_1(\mathbb{C})$ (with no finite-dimensional modules over $\mathbb{C}$), while $U$ itself admits a $2$-dimensional $D$-module because $\bar{q} \neq 0$. Thus any proof of Asai from the Claim 36 ring must genuinely use the one-sidedness of $U$ (the freedom of $\bar{q}, \bar{p}$ to remain nonzero).
3. **One-sided anatomy and unconditional bounded derivation degree for $U = 0$:** in $U$, the corner equality exposes $\bar{p}, \bar{q}$ as the exact obstruction to degree reduction; Bergman overlaps $j A = Y h$ yield linear identities $A h' = j' Y$; silting complexes kill $U$ via $U \otimes_L T \simeq 0$; and by [Claim 54](../CLAIMS.md#54-uniform-finite-witness-bounds-are-equivalent-to-asai) and ultraproducts, whenever $u L f = h L f + u L j$ and $U = 0$, the identity $1 = 0$ in $U$ admits a derivation of word-degree in $\{j', h'\}$ bounded solely by a function $D(\dim_k L)$.

## 1. Universal property, gauge symmetries, and Bergman overlaps in $U$

Let $M = Lf / Lj$ (left $L$-module) and $N^* = uL / hL$ (right $L$-module, dual to $N = D_k(uL/hL)$).

**Proposition 1.**
1. For any unital ring $R$ and homomorphism $\varphi : L \to R$, $\varphi$ extends to $U \to R$ if and only if $R \otimes_L M = 0$ and $N^* \otimes_L R = 0$.
2. If $U$ has no $1$-dimensional modules, then $f + u$ is full in $L$, and because $u L f = h L f + u L j \subseteq \mathrm{rad}\,L$, the supports of $f$ and $u$ on the simple $L$-modules are disjoint and partition all simples.
3. For every $\alpha \in f L g$ and $\beta \in v L u$, the assignments $j' \mapsto j' + \alpha \bar{q}$ and $h' \mapsto h' + \bar{p} \beta$ define $L$-algebra automorphisms of $U$.
4. Choose a $k$-linear splitting $(\alpha, \beta) : u L f \to v L f \oplus u L g$ of $(a, b) \mapsto h a + b j$, so $x = h \alpha(x) + \beta(x) j$ for all $x \in u L f$. Then in $U$:
   $$h' x j' \;=\; p \, \alpha(x) \, j' + h' \, \beta(x) \, q \;=\; \alpha(x) j' + h' \beta(x) - \bar{p} \, \alpha(x) j' - h' \beta(x) \bar{q}.$$
5. Every pair $(A, Y) \in f L v \times g L u$ satisfying $j A = Y h$ yields the identity $A h' = j' Y$ in $f U u$; consequently every syzygy $\sum_i Y_i B_i = 0$ ($B_i \in u L$) yields the purely $h'$-linear relation $\sum_i A_i h' B_i = 0$ in $U$.

*Proof.* (1) $R \otimes_L M = R f / R j = 0$ iff $f \in R j$ iff there exists $j' \in f R g$ with $j' j = f$; dually $N^* \otimes_L R = u R / h R = 0$ iff there exists $h' \in v R u$ with $h h' = u$.

(2) Any simple left $L$-module $S$ with $f S = 0 = u S$ trivially has $j : 0 \to g S$ injective and $h : v S \to 0$ surjective, hence is a $1$-dimensional $U$-module. Thus if no such $S$ exists, $f + u$ is full. If $f$ and $u$ shared a simple constituent, $u L f$ would contain an element outside $\mathrm{rad}\,L$, contradicting $u L f = h L f + u L j \subseteq \mathrm{rad}\,L$.

(3) Since $\bar{q} j = (g - j j') j = 0$, $j'_1 := j' + \alpha \bar{q}$ satisfies $j'_1 j = f$, defining an $L$-endomorphism of $U$. Moreover $\bar{q}_1 := g - j j'_1 = (g - j \alpha) \bar{q}$, and since $j \in \mathrm{rad}\,L$, $g - j \alpha$ is invertible in $g L g$, allowing recovery of $\bar{q} = (g - j \alpha)^{-1} \bar{q}_1$ and $j' = j'_1 - \alpha (g - j \alpha)^{-1} \bar{q}_1$. Dually for $h' \mapsto h' + \bar{p} \beta$.

(4) Multiply $x = h \alpha(x) + \beta(x) j$ on the left by $h'$ and on the right by $j'$, and substitute $p = v - \bar{p}$, $q = g - \bar{q}$.

(5) Multiply $j A = Y h$ on the left by $j'$ and on the right by $h'$ to obtain $A h' = j' j A h' = j' Y h h' = j' Y$; multiplying on the right by $B_i$ and summing gives $\sum_i A_i h' B_i = j' (\sum_i Y_i B_i) = 0$. $\square$

## 2. Bimodular factorization of the two-sided localization $L_\Sigma$

Let $L_\Sigma := U / (U \bar{q} U + U \bar{p} U) = L\langle j^{-1}, h^{-1} \rangle$ be the two-sided Cohn universal localization inverting $j$ and $h$, and let $R_j := \mathrm{im}(L\langle j^{-1} \rangle \to L_\Sigma)$ and $R_h := \mathrm{im}(L\langle h^{-1} \rangle \to L_\Sigma)$.

**Theorem 1 (Bimodular factorization).** If $u L f = h L f + u L j$, then inside $L_\Sigma$:
$$R_h \cdot R_j \;\subseteq\; R_j + R_h \qquad \text{and} \qquad L_\Sigma \;=\; R_j \cdot R_h.$$
Furthermore, if $F_n R_j \subseteq R_j$ denotes the finite-dimensional span of words of $j^{-1}$-degree at most $n$, then $V_n := (F_n R_j + R_h) / R_h$ is a finite-dimensional left $R_h$-module for every $n \ge 0$, so $(R_j + R_h) / R_h = \bigcup_{n \ge 0} V_n$ is a locally finite-dimensional left $R_h$-module (and symmetrically $(R_j + R_h) / R_j$ is a locally finite-dimensional right $R_j$-module).

*Proof.* Setting $\bar{p} = 0$ and $\bar{q} = 0$ in Proposition 1(4) gives $h^{-1} (u L f) j^{-1} \subseteq (v L f) j^{-1} + h^{-1} (u L g) \subseteq L j^{-1} + h^{-1} L$. We prove by induction on $m + n$ that $(h^{-1} L)^m (L j^{-1})^n \subseteq R_j + R_h$ and $(h^{-1} L)^m (F_n R_j) \subseteq F_n R_j + R_h$. The base cases $m = 0$ and $n = 0$ are immediate. For $m, n \ge 1$,
$$(h^{-1} L)^m (L j^{-1})^n = (h^{-1} L)^{m-1} (h^{-1} L j^{-1}) L (L j^{-1})^{n-1} \subseteq (h^{-1} L)^{m-1} (L j^{-1})^n + (h^{-1} L)^m (L j^{-1})^{n-1}.$$
Both terms on the right have strictly smaller $m + n$ and $j^{-1}$-degree at most $n$, so by induction they lie in $F_n R_j + R_h \subseteq R_j + R_h$. Hence $R_h \cdot R_j \subseteq R_j + R_h$, and left multiplication by $R_h$ preserves $F_n R_j + R_h$ for every $n \ge 0$. Since $(R_j R_h)(R_j R_h) \subseteq R_j (R_j + R_h) R_h \subseteq R_j R_h$, the subspace $R_j \cdot R_h$ is a subring of $L_\Sigma$ containing $L, j^{-1}, h^{-1}$, hence equals $L_\Sigma$. $\square$

## 3. Exact no-go counterexamples for two-sided localization $L_\Sigma$

Theorem 1 might suggest proving Asai by passing to $L_\Sigma = R_j \cdot R_h$ and using stable finiteness from [Claim 31](../CLAIMS.md#31-normalized-matrix-ranks-detect-functorial-finiteness-over-every-field). The following two explicit constructions rule out every two-sided reduction.

**Theorem 2 (Two-sided Weyl and Leavitt no-go).**
1. *(Stably finite Weyl obstruction with full $f + u$ and $u L f = h L f + u L j$.)* Let $D$ be the finite-dimensional $\mathbb{C}$-algebra on the four-vertex quiver $0 \to 1 \to 2 \to 3$ with arrows $h_1, x_1, y_1 : 0 \to 1$, $h_2, x_2, y_2 : 1 \to 2$, and $\gamma : 2 \to 3$, modulo the homogenized Weyl relations $h_2 x_1 = x_2 h_1$, $h_2 y_1 = y_2 h_1$, and $x_2 y_1 - y_2 x_1 = h_2 h_1$. Then $\mathrm{gl.dim}\,D = 2$ and $(\mathrm{rad}\,D)^4 = 0$. Form the Morita enlargement $L = \mathrm{End}_D(P)^{\mathrm{op}}$ on
   $$P = P_f \oplus P_g \oplus P_u \oplus P_v, \qquad P_f = D e_0 \oplus D e_1 \oplus D e_2,\;\; P_g = D e_1 \oplus D e_2 \oplus D e_3,\;\; P_u = D e_3,\;\; P_v = D e_2,$$
   with $j = \mathrm{diag}(h_1, h_2, \gamma) \in g L f \cap \mathrm{rad}\,L$ and $h = \gamma \in u L v \cap \mathrm{rad}\,L$. Then:
   - $f + u$ is full in $L$ (hitting all four simples $0, 1, 2, 3$);
   - $u L f = h L f = h L f + u L j$;
   - both $j$ and $h$ are two-sided regular ($j \cdot (-) : fL \hookrightarrow gL$, $(-) \cdot j : Lg \hookrightarrow Lf$, $(-) \cdot h : Lu \hookrightarrow Lv$, $h \cdot (-) : vL \hookrightarrow uL$ are all injective, so $\mathrm{pd}_L M \le 1$ and $\mathrm{id}_L N \le 1$);
   - $L_\Sigma = L\langle j^{-1}, h^{-1} \rangle \cong \mathrm{Mat}_8(A_1(\mathbb{C}))$, where $A_1(\mathbb{C})$ is the first Weyl algebra — hence $L_\Sigma$ is nonzero, stably finite, embeds in a rank ultraproduct $\prod_{\mathcal{U}} \mathrm{Mat}_{8p}(\overline{\mathbb{F}_p})$, and admits **no** nonzero finite-dimensional modules over $\mathbb{C}$;
   - yet the one-sided Claim 36 ring $U$ admits the finite-dimensional $D$-module $Y = (0, 0, \mathbb{C}, \mathbb{C})$ with $\gamma = \mathrm{id}_{\mathbb{C}}$ (where $\bar{q} \neq 0$ because $h_2 : 0 \to \mathbb{C}$ is injective but not surjective).
2. *(Non-stably-finite Leavitt obstruction on $K_4$.)* For $D = k K_4$ (arrows $\alpha, \beta, \gamma, \delta : 1 \to 2$), taking $f = e_1$, $g = e_2^2$, $j = (\gamma, \delta)^T$ and $u = e_2$, $v = e_1^2$, $h = (\alpha, \beta)$ gives $f + u$ full and $u L f = h L f + u L j$, while $L_\Sigma$ is nonzero (realized on $Y_1 = Y_2 = k^{\mathbb{N}}$) and has no nonzero finite-dimensional modules over **any** field (since $\dim Y_1 = 2 \dim Y_2 = 4 \dim Y_1$ forces $Y = 0$). Again $U$ admits a $(1, 1)$-dimensional module with $\bar{q} \neq 0, \bar{p} \neq 0$.

*Proof.* (1) Since $\gamma : 2 \to 3$ is the unique arrow entering vertex $3$ and satisfies no relations, every path from $\{0, 1, 2\}$ to $3$ factors on the left through $\gamma = h$, giving $u L f = h L f = h L f + u L j$. The same absence of relations on $\gamma$, together with linear independence of $h_2 h_1, h_2 x_1, h_2 y_1$ in $e_2 D e_0$, gives two-sided regularity of $j$ and $h$. In $D$, $\mathrm{pd}\,S_3 = 0$, $\mathrm{pd}\,S_2 = \mathrm{pd}\,S_1 = 1$, and $0 \to P_2^3 \to P_1^3 \to P_0 \to S_0 \to 0$ gives $\mathrm{pd}\,S_0 = 2$, so $\mathrm{gl.dim}\,L = \mathrm{gl.dim}\,D = 2$. In $L_\Sigma$, inverting $h_1, h_2, \gamma$ identifies all $8$ summands of $P$ with $e_1$ and sets $X' = x_1 h_1^{-1} = h_2^{-1} x_2$ and $Y' = y_1 h_1^{-1} = h_2^{-1} y_2$ subject solely to $X' Y' - Y' X' = e_1$, yielding $L_\Sigma \cong \mathrm{Mat}_8(A_1(\mathbb{C}))$, which has no nonzero finite-dimensional modules over $\mathbb{C}$ because $\mathrm{tr}(X' Y' - Y' X') = 0 \neq \mathrm{tr}(I)$. On $Y = (0, 0, \mathbb{C}, \mathbb{C})$ with $\gamma = \mathrm{id}_{\mathbb{C}}$, $j = (0, 0, \mathrm{id}_{\mathbb{C}})$ is injective and $h = \mathrm{id}_{\mathbb{C}}$ is surjective, giving a nonzero finite-dimensional $U$-module.

(2) Immediate: $h L f = \mathrm{span}(\alpha, \beta)$ and $u L j = \mathrm{span}(\gamma, \delta)$ sum to $e_2 K_4 e_1$, and choosing any linear isomorphisms $(\gamma, \delta)^T : k^{\mathbb{N}} \xrightarrow{\sim} (k^{\mathbb{N}})^2$ and $(\alpha, \beta) : (k^{\mathbb{N}})^2 \xrightarrow{\sim} k^{\mathbb{N}}$ realizes a nonzero $L_\Sigma$-module, while any finite-dimensional $L_\Sigma$-module satisfies $\dim Y_1 = 2 \dim Y_2$ and $\dim Y_2 = 2 \dim Y_1$, forcing $Y = 0$. $\square$

## 4. Silting annihilation and unconditional bounded derivation degree for $U = 0$

**Theorem 3.**
1. Let $T = (P_1^T \xrightarrow{\sigma} P_0^T) \in K^b(\mathrm{proj}\,L)$ be any $2$-term complex. If $H^0(T) \in \mathrm{Fac}(M)$ and $H^0(\nu T[-1]) \in \mathrm{Sub}(N)$, then $U \otimes_L \sigma$ is both split surjective and split injective, so $U \otimes_L T \simeq 0$ in $K^b(\mathrm{proj}\,U)$. In particular, if $T$ is a $2$-term silting complex ($L \in \mathrm{thick}(T)$), then $U = 0$.
2. *(Unconditional bounded derivation degree for $U = 0$.)* For every integer $d \ge 1$, there exists a bound $D(d) < \infty$ such that for every field $k$ and every $d$-dimensional $k$-algebra $L$ with orthogonal idempotents $f, g, u, v$ and $j \in g L f$, $h \in u L v$ satisfying $u L f = h L f + u L j$, if $U = 0$ then $1 = 0$ admits a derivation in $L\langle j', h' \rangle$ of word-degree at most $D(d)$ in $\{j', h'\}$.

*Proof.* (1) Since $H^0(T) \in \mathrm{Fac}(M)$ and $U \otimes_L M = 0$, right exactness of $U \otimes_L (-)$ gives $U \otimes_L H^0(T) = 0$, so $1 \otimes \sigma : U \otimes_L P_1^T \to U \otimes_L P_0^T$ is surjective onto a projective $U$-module, hence split surjective. Dually, $H^0(\nu T[-1]) = D_k(\mathrm{coker}(\sigma^* : (P_0^T)^* \to (P_1^T)^*)) \in \mathrm{Sub}(N)$ gives $\mathrm{coker}(\sigma^*) \in \mathrm{Fac}(N^*)$, so $\mathrm{coker}(\sigma^*) \otimes_L U = 0$. Hence $\sigma^* \otimes 1 : (P_0^T)^* \otimes_L U \to (P_1^T)^* \otimes_L U$ is split surjective; applying $\mathrm{Hom}_U(-, U)$ shows $1 \otimes \sigma$ is split injective. Thus $1 \otimes \sigma$ is an isomorphism and $U \otimes_L T \simeq 0$. If $L \in \mathrm{thick}(T)$, then $U = U \otimes_L L \in \mathrm{thick}(U \otimes_L T) = 0$.

(2) Suppose for contradiction that for some $d \ge 1$ there exists a sequence of tuples $(k_i, L_i, f_i, g_i, u_i, v_i, j_i, h_i)$ with $\dim_{k_i} L_i = d$, $u_i L_i f_i = h_i L_i f_i + u_i L_i j_i$, and $U_i = 0$, such that the minimal word-degree of a derivation of $1 = 0$ in $U_i$ diverges to $\infty$. Take a nonprincipal ultraproduct $(k_\infty, L_\infty, \dots)$ over a nonprincipal ultrafilter $\mathcal{U}$ on $\mathbb{N}$. Then $\dim_{k_\infty} L_\infty = d$ and $u_\infty L_\infty f_\infty = h_\infty L_\infty f_\infty + u_\infty L_\infty j_\infty$. Since each $U_i = 0$, by [Claim 2](../CLAIMS.md#2-a-torsion-pair-is-functorially-finite-iff-no-module-of-any-dimension-is-orthogonal-to-both-classes) the pair $(M_i, N_i)$ is functorially finite on $L_i$ (with $\dim M_i, \dim N_i \le d$). By [Claim 54](../CLAIMS.md#54-uniform-finite-witness-bounds-are-equivalent-to-asai) (and its explicit bound on minimal $2$-term silting complexes in terms of $\dim L_i$, $\dim M_i$, $\dim N_i$, valid over $\overline{k_i}$), after extending each $k_i$ to $\overline{k_i}$ each pair $(\overline{M}_i, \overline{N}_i)$ admits a $2$-term silting complex $T_i$ of uniformly bounded size, with $H^0(T_i) \in \mathrm{Fac}(\overline{M}_i)$ and $H^0(\nu T_i[-1]) \in \mathrm{Sub}(\overline{N}_i)$ realized by surjections/injections of uniformly bounded multiplicity. Passing to the ultraproduct yields a $2$-term silting complex $T_\infty$ for $(M_\infty, N_\infty)$ over $\overline{k_\infty}$. By part (1), $U_\infty \otimes_{k_\infty} \overline{k_\infty} = 0$, so $1 = 0$ in $U_\infty$ with some finite derivation degree $D_0$. Lifting that derivation back to the factors gives a derivation of $1 = 0$ in $U_i$ of degree $\le D_0$ for $\mathcal{U}$-almost all $i$, contradiction. $\square$
