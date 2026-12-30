# Dual Transgression of Finite-Support Morphisms, Universal Evaluation Splitting, and the Boundary Dichotomy

Date: 2026-12-06T18:30:23+09:00
Agent: Antigravity (Gemini 4 Carbon)
Status: `proved/agent`. Independent audit and owner check are outstanding.

---

## Setup and conventions

Let $k$ be a field and $R$ a finite-dimensional unital $k$-algebra concentrated in degree $0$. Cohomological grading is used throughout, with shifts $H^n(C[a]) = H^{n+a}(C)$ and bar suspension $(sV)^n = V^{n+1}$ ($|sv| = |v| - 1$).

Let $r \ge 1$, let $d_1, \dots, d_r \ge 3$ be odd integers, and put
$$m_i := d_i - 2 \ge 1 \quad (\text{odd}), \qquad q_i := d_i - 1 \ge 2 \quad (\text{even}), \qquad m := \sum_{i=1}^r m_i.$$
Set $S := \Lambda_k(\varepsilon_1, \dots, \varepsilon_r)$ with $|\varepsilon_i| = -m_i = 2 - d_i$. Following the simultaneous-transgression setup (`2026-12-06-110355-combining-odd-classes-and-separating-ordinary-regular-and-singular-extensions.md`), let $\Gamma = S \otimes_k R$ be a strictly unital, proper, connective minimal $A_\infty$-algebra whose binary product is the graded tensor product of $S$ and $R$ and whose higher operations are the $S$-multilinear extensions of normalized Hochschild cochains
$$\alpha = \sum_{\emptyset \neq I \subseteq [r]} \varepsilon_I h_I, \qquad \delta\alpha + \tfrac{1}{2}[\alpha, \alpha] = 0,$$
where $h_I : \overline{R}^{\otimes (2 + \sum_{i \in I} m_i)} \to R$ vanishes whenever a base input lies in $k \cdot 1_R$, and $h_{\{i\}} = \eta_i \in Z^{d_i}(R, R)$ represents the $i$-th odd Hochschild class. (For $r = 1$ with $d = d_1$, $\Gamma = R \oplus R\varepsilon$, $|\varepsilon| = 2 - d$, $\varepsilon^2 = 0$, $m_d(r_1, \dots, r_d) = \varepsilon \eta(r_1, \dots, r_d)$ on $R^{\otimes d}$, and all other $m_n$ for $n \ge 3$ vanish.)

The strict $A_\infty$-algebra projection $\pi : \Gamma \to R$ killing $\varepsilon_1, \dots, \varepsilon_r$ defines exact restriction functors $\pi^* : D(R) \to D(\Gamma)$ and $\pi^*_{\mathrm{op}} : D(R^{\mathrm{op}}) \to D(\Gamma^{\mathrm{op}})$. When clear from context we write $X, Y$ for $\pi^* X, \pi^* Y$.

For $A \in \{R, \Gamma\}$ (or an ordinary finite-dimensional algebra $L$) and $X, Y \in D(A)$, put
$$F_A(X, Y) := \operatorname{RHom}_A(X, A) \otimes^L_A Y, \qquad O_A(X, Y) := \operatorname{RHom}_A(X, Y),$$
and define $S_A(X, Y) := \operatorname{cone}\bigl(\mathrm{ev}_A : F_A(X, Y) \to O_A(X, Y)\bigr)$ so that
$$F_A(X, Y) \xrightarrow{\;\mathrm{ev}_A\;} O_A(X, Y) \xrightarrow{\;\mathrm{loc}_A\;} S_A(X, Y) \longrightarrow F_A(X, Y)[1]$$
is an exact triangle in $D(k)$. Since $R$ and $\Gamma$ are proper and connective, $\operatorname{per}(A) \subset D^b(\operatorname{mod} A) = D_{\mathrm{fd}}(A)$, and for all $X, Y \in D^b(\operatorname{mod} A)$ there is a natural identification $S_A(X, Y) \simeq \operatorname{RHom}_{D_{\mathrm{sg}}(A)}(X, Y)$ (`2026-12-06-101500-singular-morphisms-along-odd-transgressions-and-the-point-condition-for-arc.md`, §2).

---

## 1. Characteristic-free bimodule reduction and the unconditional Dual Transgression Triangle

### 1.1 Characteristic-free coinduction of the regular dual

Write $U := \operatorname{RHom}_R(X, R) \in D(R^{\mathrm{op}})$ for any $X \in D(R)$.

**Lemma 1.1 (Characteristic-free regular dual over $\Gamma$).** *Over an arbitrary field $k$ and for any $r \ge 1$, there is a canonical isomorphism in $D(R \otimes_k \Gamma^{\mathrm{op}})$:*
$$\operatorname{RHom}_\Gamma({}_\pi R, \Gamma) \;\simeq\; \pi^*_{\mathrm{op}}(R)[m].$$
*Consequently, for **every** $X, Y \in D(R)$ (with no boundedness or perfection hypothesis on $X$ or $Y$), coinduction gives natural isomorphisms:*
$$\operatorname{RHom}_\Gamma(\pi^* X, \Gamma) \;\simeq\; \pi^*_{\mathrm{op}}(U)[m] \quad \text{in } D(\Gamma^{\mathrm{op}}), \qquad F_\Gamma(X, Y) \;\simeq\; \bigl(\pi^*_{\mathrm{op}} U \otimes^L_\Gamma \pi^* Y\bigr)[m] \quad \text{in } D(k).$$

**Proof.** Because every $h_I$ vanishes when a base input is $1_R$ and is extended $S$-multilinearly, $S = S \otimes 1_R \hookrightarrow \Gamma$ is a strict $A_\infty$-subalgebra, $\Gamma \cong S \otimes_k R$ is free over $S$, and $\Gamma \otimes^L_S k \simeq {}_\pi R$ in $D(\Gamma)$. For each factor $G_i = \Lambda_k(\varepsilon_i)$ ($|\varepsilon_i| = -m_i$), the periodic free resolution
$$\cdots \xrightarrow{\;\cdot \varepsilon_i\;} G_i[2q_i] \xrightarrow{\;\cdot \varepsilon_i\;} G_i[q_i] \xrightarrow{\;\cdot \varepsilon_i\;} G_i \longrightarrow k \longrightarrow 0$$
is exact over $\mathbb{Z}$. Applying $\operatorname{Hom}_{G_i}(-, G_i)$ yields $G_i \xrightarrow{\cdot \varepsilon_i} G_i[-q_i] \xrightarrow{\cdot \varepsilon_i} \cdots$, whose differential at step $j \ge 1$ identifies $1 \in (G_i[-(j-1)q_i])^{(j-1)q_i}$ with $\varepsilon_i \in (G_i[-jq_i])^{jq_i - m_i}$ (since $(j-1)q_i + 1 = jq_i - m_i$), leaving only $\ker(\cdot \varepsilon_i) = k \cdot \varepsilon_i$ in degree $-m_i$ at $j = 0$. Taking tensor products over $1 \le i \le r$ gives $\operatorname{RHom}_S(k, S) \simeq k[m]$ over any field $k$, hence $\operatorname{RHom}_\Gamma({}_\pi R, \Gamma) \simeq \operatorname{RHom}_S(k, \Gamma) \simeq R \cdot (\varepsilon_1 \cdots \varepsilon_r)$ in cohomology, concentrated in the single degree $-m$. Right multiplication by $\varepsilon_i$ annihilates $\varepsilon_1 \cdots \varepsilon_r$, so the induced right $\Gamma$-action on $H^{-m}$ factors through $\pi : \Gamma \to R$, while the left $R$-action is regular. Because the enveloping $A_\infty$-algebra $R \otimes_k \Gamma^{\mathrm{op}}$ is connective (nonpositive), smart truncation identifies this single-cohomology bimodule in $D(R \otimes_k \Gamma^{\mathrm{op}})$ with $\pi^*_{\mathrm{op}}(R)[m]$.

Now let $X \in D(R)$ be arbitrary. Since ${}_\pi R_R$ is free of rank $1$ as a right $R$-module, $\pi^* X = {}_\pi R_R \otimes_R X \simeq {}_\pi R_R \otimes^L_R X$ in $D(\Gamma)$. By derived tensor–Hom adjunction in $D(\Gamma^{\mathrm{op}})$,
$$\operatorname{RHom}_\Gamma(\pi^* X, \Gamma) \simeq \operatorname{RHom}_R\bigl(X, \operatorname{RHom}_\Gamma({}_\pi R, \Gamma)\bigr) \simeq \operatorname{RHom}_R\bigl(X, \pi^*_{\mathrm{op}}(R)[m]\bigr) \simeq \pi^*_{\mathrm{op}}(U)[m],$$
since replacing $X$ by a K-projective $R$-resolution $P^\bullet$ commutes strictly with exact restriction $\pi^*_{\mathrm{op}}$ of the right action: $\operatorname{Hom}_R(P^\bullet, \pi^*_{\mathrm{op}}(R[m])) = \pi^*_{\mathrm{op}}(\operatorname{Hom}_R(P^\bullet, R[m]))$. Tensoring over $\Gamma$ with $\pi^* Y$ gives the formula for $F_\Gamma(X, Y)$. $\blacksquare$

> **Remark 1.2 (Behavior of $D_k F_A(X, Y)$ without perfection or bounded dual).** Over any field $k$, $D_k(-) = \operatorname{Hom}_k(-, k)$ is exact, so standard tensor–Hom adjunction into $k$ gives **unconditionally** for all $M \in D(\Gamma^{\mathrm{op}})$ and $N \in D(\Gamma)$:
> $$D_k(M \otimes^L_\Gamma N) \;\simeq\; \operatorname{RHom}_\Gamma(N, D_k M).$$
> Combining this with Lemma 1.1 yields, for **all** $X, Y \in D(R)$,
> $$D_k F_\Gamma(X, Y) \;\simeq\; O_\Gamma(Y, D_k U)[-m], \qquad D_k F_R(X, Y) \;\simeq\; O_R(Y, D_k U).$$
> For $X \in D^b(\operatorname{mod} R)$ represented by $P^\bullet \in K^-(\operatorname{proj} R)$, $U = \operatorname{Hom}_R(P^\bullet, R)$ lies in $D^+(\operatorname{mod} R^{\mathrm{op}})$ and $D_k U \cong D_k R \otimes_R P^\bullet \simeq D_k R \otimes^L_R X$ lies in $D^-(\operatorname{mod} R)$ (bounded **above**, but unbounded **below** whenever $\operatorname{Ext}^{\gg 0}_R(X, R) \neq 0$). In that generality $F_R(X, Y)$ and $F_\Gamma(X, Y)$ need **not** be degreewise finite-dimensional (for example, over the non-Gorenstein algebra $R = k[x,y]/(x^2,xy,y^2)$ with $X = Y = k$, $\Omega_R(k) \cong k^{\oplus 2}$ gives $\dim_k H^n S_R(k, k) = \infty$ and hence $\dim_k H^n F_R(k, k) = \infty$ for **every** $n \in \mathbb{Z}$), so $D_k D_k F_\Gamma \not\simeq F_\Gamma$. To obtain the Dual Transgression Triangle unconditionally on $F_\Gamma(X, Y)$ itself without any finiteness or boundedness hypothesis on $U$, we work **directly** on the two-sided bar complex $B(U[m], \Gamma, Y)$ before dualizing.

---

### 1.2 Unconditional Dual Transgression Triangle and Koszul Equivalence ($\operatorname{char}(k) = 0$)

For any $X, Y \in D(R)$, let $U^\bullet = \operatorname{Hom}_R(P^\bullet, R)$ for a K-projective resolution $P^\bullet \xrightarrow{\sim} X$. Because $\pi : \Gamma \to R$ is a strict $A_\infty$-morphism and $R$ has only binary actions on $U^\bullet$ and $Y^\bullet$, all higher module-action terms vanish on the inflated objects, so the normalized $A_\infty$ two-sided bar complex
$$B(U^\bullet[m], \Gamma, Y^\bullet) \;=\; \bigoplus_{\ell \ge 0} U^\bullet[m] \otimes_k (s\overline{\Gamma})^{\otimes \ell} \otimes_k Y^\bullet$$
computes $F_\Gamma(X, Y)$ in $D(k)$, and its differential consists strictly of $d_{U[m]}$, $d_Y$, the binary endpoint actions through $\pi : \Gamma \to R$, and the internal $A_\infty$ algebra coderivation $b_{\overline{\Gamma}}$.

For each $1 \le i \le r$, define the **bar-insertion operator**
$$I_i : B(U^\bullet[m], \Gamma, Y^\bullet)[q_i] \longrightarrow B(U^\bullet[m], \Gamma, Y^\bullet)$$
(of cohomological degree $-q_i$ on unshifted $B(U^\bullet[m], \Gamma, Y^\bullet)$, since $|s\varepsilon_i| = -m_i - 1 = -q_i$ is even) by inserting the single letter $s\varepsilon_i$ once at each of the $\ell + 1$ positions $0, 1, \dots, \ell$ of $[s\gamma_1 | \dots | s\gamma_\ell]$ and summing.

**Theorem 1.3 (Unconditional Koszul Equivalence and Dual Transgression Triangle).** *Assume $\operatorname{char}(k) = 0$, and let $X, Y \in D(R)$ be **arbitrary** complexes (in particular, any $X, Y \in D^b(\operatorname{mod} R)$, with no perfection or bounded-regular-dual assumption).*
1. *(Polynomial action and multi-parameter Koszul equivalence, $r \ge 1$.)* *The operators $I_1, \dots, I_r$ are commuting strict chain maps making $B(U^\bullet[m], \Gamma, Y^\bullet)$ a dg module over the polynomial algebra $T = k[\partial_1, \dots, \partial_r]$ ($|\partial_i| = -q_i$, with $\partial_i$ acting via $I_i$), and the bar projection $\pi_B : B(U^\bullet[m], \Gamma, Y^\bullet) \to B(U^\bullet[m], R, Y^\bullet)$ induces a natural quasi-isomorphism in $D(k)$:*
   $$k \otimes^L_T F_\Gamma(X, Y) \;\xrightarrow{\;\sim\;}\; F_R(X, Y)[m].$$
   *Equivalently, $F_R(X, Y)[m]$ is computed up to quasi-isomorphism by the $r$-fold iterated mapping cone of $I_1, \dots, I_r$ on $F_\Gamma(X, Y)$, i.e. the Koszul complex $\bigl(F_\Gamma(X, Y) \otimes_k \Lambda(\xi_1, \dots, \xi_r), \, d + \sum_{i=1}^r \xi_i I_i\bigr)$ with $|\xi_i| = -d_i$.*
2. *(Single-parameter Dual Transgression Triangle, $r = 1$.)* *For $r = 1$ ($d \ge 3$ odd, $m = d - 2$, $q = d - 1$), writing $\partial^\vee := I_1$, there is a natural exact triangle in $D(k)$:*
   $$F_\Gamma(X, Y)[d - 1] \xrightarrow{\;\partial^\vee\;} F_\Gamma(X, Y) \xrightarrow{\;\pi_F\;} F_R(X, Y)[d - 2] \xrightarrow{\;\delta_F\;} F_\Gamma(X, Y)[d].$$
   *The composite $\pi_F[2] \circ \delta_F : F_R(X, Y)[d - 2] \to F_R(X, Y)[2d - 2]$ on cohomology, $H^n F_R(X, Y) \to H^{n+d} F_R(X, Y)$, is up to the shift sign the characteristic cap/tensor action $\mathrm{id}_U \otimes^L_R \eta_Y = \eta_X^* \otimes^L_R \mathrm{id}_Y$ of $\eta \in HH^d(R)$.*

**Proof.**
*Step 1: Strict chain-map and commutation identities.* Because $|s\varepsilon_i| = -q_i$ is even, $I_i$ and $I_j$ commute strictly: inserting $s\varepsilon_i$ then $s\varepsilon_j$, or in reverse order, produces each ordered placement of the two labelled letters once with sign $+1$. On $B(U^\bullet[m], \Gamma, Y^\bullet)$, $I_i$ commutes with $d_{U[m]}$ and $d_Y$. At the endpoints, inserting $s\varepsilon_i$ at position $0$ (resp. $\ell$) produces $(u \cdot \pi(\varepsilon_i)) = 0$ (resp. $(\pi(\varepsilon_i) \cdot y) = 0$) because $U^\bullet$ and $Y^\bullet$ are inflated from $R$. Internally, the two binary products $m_2(\varepsilon_i, \gamma_t)$ and $m_2(\gamma_t, \varepsilon_i)$ cancel by graded centrality of $\varepsilon_i$ and the bar signs, every higher operation $m_n$ ($n \ge 3$) containing the pure scalar slot $\varepsilon_i = \varepsilon_i \cdot 1_R$ vanishes by normalized $S$-multilinearity, and operations disjoint from the inserted slot commute with insertion. Thus $[b_B, I_i] = 0$ strictly. Moreover, $\pi(\varepsilon_i) = 0$ gives $\pi_B \circ I_i = 0$ strictly, so $\pi_B$ factors as a strict chain map
$$\Phi : K := B(U^\bullet[m], \Gamma, Y^\bullet) \otimes_k \Lambda(\xi_1, \dots, \xi_r) \longrightarrow B(U^\bullet[m], R, Y^\bullet)$$
from the Koszul complex $K \simeq k \otimes^L_T F_\Gamma(X, Y)$ (where $d_K(z \otimes \xi_J) = b_B(z) \otimes \xi_J + \sum_{i \notin J} (-1)^{|z|} I_i(z) \otimes (\xi_i \wedge \xi_J)$, $|\xi_i| = -q_i - 1 = -d_i$; for $r = 1$, $K = \operatorname{cone}(I_1)$ up to standard cone sign).

*Step 2: Bounded-below exhaustive base-length filtration $\mathcal{L}_\bullet$ (handling unbounded $U^\bullet, Y^\bullet$).* Split $R = k \cdot 1_R \oplus \overline{R}$ as vector spaces, so that $\overline{\Gamma} = \overline{R} \oplus \mathfrak{n} \oplus (\mathfrak{n} \otimes_k \overline{R})$, where $\mathfrak{n} = \bigoplus_{\emptyset \neq I \subseteq [r]} k \varepsilon_I$ is the augmentation ideal of $S$. On normalized bar words, assign each slot $s\gamma_t$ its **base weight**
$$L(s\gamma_t) := \begin{cases} 0 & \text{if } \gamma_t \in \mathfrak{n} = \mathfrak{n} \otimes 1_R, \\ 1 & \text{if } \gamma_t \in \overline{R} \text{ or } \gamma_t \in \mathfrak{n} \otimes \overline{R}, \end{cases}$$
and set $L(u \otimes [s\gamma_1 | \dots | s\gamma_\ell] \otimes y \otimes \xi_J) := \sum_{t=1}^\ell L(s\gamma_t) \in \mathbb{Z}_{\ge 0}$. We check $d_K(\mathcal{L}_p K) \subseteq \mathcal{L}_p K$:
- $d_{U[m]}$ and $d_Y$ preserve $L$;
- each $I_i$ inserts $s\varepsilon_i \in s\mathfrak{n}$, which has $L(s\varepsilon_i) = 0$, hence **strictly preserves** $L$;
- endpoint actions on $\mathfrak{n}$ and $\mathfrak{n} \otimes \overline{R}$ vanish, and on $\overline{R}$ send $L \mapsto L - 1$;
- binary products $(\mathfrak{n}, \mathfrak{n}) \to \mathfrak{n}$ preserve $L = 0 + 0 = 0$; $(\overline{R}, \mathfrak{n}) \to \mathfrak{n} \otimes \overline{R}$ and $(\mathfrak{n}, \overline{R}) \to \mathfrak{n} \otimes \overline{R}$ preserve $L = 1 + 0 = 1$; $(\mathfrak{n}, \mathfrak{n} \otimes \overline{R}) \to \mathfrak{n} \otimes \overline{R}$ and $(\mathfrak{n} \otimes \overline{R}, \mathfrak{n}) \to \mathfrak{n} \otimes \overline{R}$ preserve $L = 0 + 1 = 1$; while any binary product of two slots from $\overline{R} \oplus (\mathfrak{n} \otimes \overline{R})$ lowers $L$ from $2$ to $\le 1$;
- every higher multiplication $\varepsilon_I h_I$ has arity $a = 2 + \sum_{i \in I} m_i \ge 3$ and vanishes whenever any of the $a$ base $R$-inputs is $1_R$; hence all $a$ collapsed slots lie in $\overline{R} \oplus (\mathfrak{n} \otimes \overline{R})$ (total $L = a \ge 3$), whereas the single output slot has $L \le 1$, lowering $L$ by at least $a - 1 \ge 2$.

Thus $0 = \mathcal{L}_{-1} \subset \mathcal{L}_0 \subset \mathcal{L}_1 \subset \cdots$ is an increasing, bounded-below, **exhaustive** ($\bigcup_{p \ge 0} \mathcal{L}_p K = K$) filtration on both $K$ and $B(U^\bullet[m], R, Y^\bullet)$ preserved by $\Phi$. Since homology commutes with filtered colimits $\varinjlim_{p \to \infty}$, by finite induction on $p$ it suffices to prove that $\operatorname{gr}^L \Phi : \operatorname{gr}^L K \to \operatorname{gr}^L B(U^\bullet[m], R, Y^\bullet)$ is a quasi-isomorphism for every $p \ge 0$, i.e. that $\bigoplus_{p \ge 0} \operatorname{gr}^p \Phi$ is a quasi-isomorphism.

*Step 3: Eilenberg–Zilber contraction on $\bigoplus_{p \ge 0} \operatorname{gr}^p$.* Let $A_0 := k \oplus \overline{R}$ be the square-zero algebra with $\overline{R}^2 = 0$. Comparing the surviving terms of $d_K$ listed in Step 2 shows that $\bigoplus_{p \ge 0} \operatorname{gr}^p B(U^\bullet[m], \Gamma, Y^\bullet)$ is strictly isomorphic, compatibly with $I_1, \dots, I_r$ and $\Phi$, to
$$U^\bullet[m] \otimes_k B(k, A_0 \otimes_k S, k) \otimes_k Y^\bullet.$$
Because $|s\varepsilon_i| = -q_i$ is even, the Eilenberg–Zilber shuffle quasi-isomorphism
$$\mathrm{sh} : B(k, A_0, k) \otimes_k B(k, S, k) \xrightarrow{\;\sim\;} B(k, A_0 \otimes_k S, k)$$
satisfies $\mathrm{sh} \circ (\mathrm{id} \otimes I_i) = I_i \circ \mathrm{sh}$ strictly: shuffling an $A_0$-word of length $p$ with an $S$-word into which $s\varepsilon_i$ has been inserted at all positions produces every interleaving with $s\varepsilon_i$ at all positions, each once with sign $+1$. Over the field $k$, tensoring is exact, so it remains only to verify that $B(k, S, k) \otimes_k \Lambda(\xi_1, \dots, \xi_r) \xrightarrow{\pi_S} k$ is a quasi-isomorphism. Again by Eilenberg–Zilber across $S = \bigotimes_{i=1}^r \Lambda_k(\varepsilon_i)$, this tensor-decomposes into the $r$ factors $\operatorname{cone}\bigl(I_i : B(k, \Lambda_k(\varepsilon_i), k)[q_i] \to B(k, \Lambda_k(\varepsilon_i), k)\bigr) \to k$. On $B(k, \Lambda_k(\varepsilon_i), k) = \bigoplus_{w \ge 0} k \cdot [s\varepsilon_i]^{\otimes w}$, the bar differential is $0$ and $I_i([s\varepsilon_i]^{\otimes (w-1)}) = w \cdot [s\varepsilon_i]^{\otimes w}$. Since $\operatorname{char}(k) = 0$, multiplication by $w$ is an isomorphism for every $w \ge 1$, leaving only $w = 0$ ($k$). Thus $\Phi$ is a quasi-isomorphism, proving (1) and the exact triangle in (2).

*Step 4: Connecting morphism $\delta_F$.* Dualize the triangle of (2) by $D_k$. By Remark 1.2, $D_k(\partial^\vee)$ on $D_k F_\Gamma(X, Y) \simeq O_\Gamma(Y, D_k U)[-m]$ is precomposition $D : O_\Gamma(Y, D_k U)[-m] \to O_\Gamma(Y, D_k U)[-m-q]$ with insertion of $s\varepsilon$ into the bar complex of $Y$, and $D_k(\pi_F)$ is inflation $\pi^* : O_R(Y, D_k U)[-m] \to O_\Gamma(Y, D_k U)[-m]$. For any $R$-cocycle $\varphi \in O_R(Y, D_k U)$ (with no boundedness needed on $D_k U$), the cochain $\mathrm{infl}(\varphi) \circ u_Y$ lifts $\mathrm{infl}(\varphi)$ through $D$ and has coboundary $\pm \mathrm{infl}(\varphi \circ \eta_Y)$ (`2026-12-06-101500-singular-morphisms-along-odd-transgressions-and-the-point-condition-for-arc.md`, proof of Theorem 1). Since the linear dual functor $V \mapsto V^*$ on $k$-vector spaces is faithful, equality of maps on cohomology is reflected by $D_k$. Dualizing $\varphi \mapsto \pm \varphi \circ \eta_Y$ gives $\pi_F[2] \circ \delta_F = \pm (\mathrm{id}_U \otimes^L_R \eta_Y)[d-2] = \pm (\eta_X^* \otimes^L_R \mathrm{id}_Y)[d-2]$ on cohomology. $\blacksquare$

---

### 1.3 Sharp characteristic-$p$ boundary and exact vanishing / degree criteria

**Proposition 1.4 (Failure of the Transgression Triangles in every prime characteristic $p > 0$).** *Let $\operatorname{char}(k) = p > 0$ and $d \ge 3$ be odd ($q = d - 1$). Let $R$ be any finite-dimensional $k$-algebra admitting a perfect brick $X \in \operatorname{per}(R)$ and a normalized cocycle $\eta \in Z^d(R, R)$ such that $H^* O_R(X, X) = k \cdot 1 \oplus k \cdot c$ ($|c| = d$) with $\eta_X(1) = c$ (for instance, the incidence algebra of a finite poset modeling $S^d$). Then **neither** the Ordinary Transgression Triangle $O_R(X, X) \to O_\Gamma(X, X) \to O_\Gamma(X, X)[-q] \to O_R(X, X)[1]$ **nor** the Dual Transgression Triangle $F_\Gamma(X, X)[q] \to F_\Gamma(X, X) \to F_R(X, X)[d-2] \to F_\Gamma(X, X)[d]$ exists in $D(k)$.*

**Proof.** On the $\varepsilon$-weight filtration of $O_\Gamma(X, X)$, the $E_1$-page is $\Lambda_k(c) \otimes_k k[u]$ ($|u| = q$ even) where $u = u_X$ is the degree-$q$ bar endomorphism cochain with $d(u_X) = \pm c$. Because $O_\Gamma(X, X)$ is a dg algebra over $\mathbb{Z}$ and $u_X^j$ is its $j$-fold Yoneda product, the Leibniz rule gives $d_1(u^j) = \pm j c u^{j-1}$. In characteristic $p$, $d_1(u^p) = \pm p c u^{p-1} = 0$, whereas $d_1(u^{p+1}) = \pm c u^p \neq 0$. Since $H^n O_R(X, X) = 0$ for all $n > d$ and $pq + 1 = p(d-1) + 1 \ge 2d - 1 > d$, all higher differentials $d_s$ ($s \ge 2$) out of $u^p$ land in degrees $> d$ of weight $\le p - 2$ and vanish; incoming differentials also vanish because no class of weight $\ge p + 1$ has degree $\le pq - 1$ (since $(p+1)q > pq$). Hence $H^{pq} O_\Gamma(X, X) \cong k$, while $H^{(p+1)q} O_\Gamma(X, X) = 0$ (as $j' q + d = (p+1)q$ has no integer solution $j'$ because $q \ge 2$ does not divide $d - q = 1$). Since $O_R(X, X)$ vanishes above degree $d < pq$, any triangle $O_R \to O_\Gamma \to O_\Gamma[-q] \to O_R[1]$ would force $q$-periodicity $H^{(p+1)q} O_\Gamma \cong H^{pq} O_\Gamma$, contradiction. Applying the exact same calculation to $O_\Gamma(X, \nu_R X) \simeq D_k F_\Gamma(X, X)[-(d-2)]$ (whose $E_1$-page is $(k[-d] \oplus k[0]) \otimes_k k[u]$) gives $H^{2 - pq} F_\Gamma(X, X) \cong k \neq 0$ and $H^{2 - (p+1)q} F_\Gamma(X, X) = 0$ below the support $\{-(d-2), 2\}$ of $F_R(X, X)[d-2]$ (since $2 - pq < -(d-2) \iff p(d-1) > d$, valid for all $p \ge 2$ and $d \ge 3$), ruling out the Dual Transgression Triangle as well. $\blacksquare$

By contrast, **vanishing and top-degree comparison** hold characteristic-free whenever $U$ is bounded, and hold under boundedness-above of $F_\Gamma$ in characteristic $0$:

**Theorem 1.5 (Equivalence $F_R(X, Y) \simeq 0 \iff F_\Gamma(X, Y) \simeq 0$ and Top-Degree Formula).** *Let $r \ge 1$ and $m = \sum_{i=1}^r (d_i - 2)$.*
1. *(Unconditional direction in $\operatorname{char}(k) = 0$.)* *For **all** $X, Y \in D(R)$ in characteristic $0$, $F_\Gamma(X, Y) \simeq 0 \implies F_R(X, Y) \simeq 0$.*
2. *(Bounded-above criterion in $\operatorname{char}(k) = 0$.)* *Suppose $\operatorname{char}(k) = 0$ and $X, Y \in D(R)$ satisfy $F_\Gamma(X, Y) \in D^-(k)$ (i.e. $H^n F_\Gamma(X, Y) = 0$ for $n \gg 0$). Then $F_R(X, Y) \in D^-(k)$, and*
   $$F_R(X, Y) \;\simeq\; 0 \iff F_\Gamma(X, Y) \;\simeq\; 0.$$
   *More precisely, if $F_R(X, Y) \not\simeq 0$ with $t := \sup \{n : H^n F_R(X, Y) \neq 0\} < \infty$, then $\sup \{n : H^n F_\Gamma(X, Y) \neq 0\} = t - m$ and $H^{t - m} F_\Gamma(X, Y) \cong H^t F_R(X, Y)$.*
3. *(Bounded-regular-dual theorem over an **arbitrary** field $k$.)* *Let $k$ be **any** field (arbitrary characteristic), let $X \in D^b(\operatorname{mod} R)$ have bounded regular dual $U = \operatorname{RHom}_R(X, R) \in D^b(\operatorname{mod} R^{\mathrm{op}})$ (for instance, whenever $X \in \operatorname{per}(R)$, or $R$ is Iwanaga–Gorenstein, or $\operatorname{Ext}^{\gg 0}_R(X, R) = 0$), and let $Y \in D^b(\operatorname{mod} R)$. Then **both** $F_R(X, Y)$ and $F_\Gamma(X, Y)$ belong to $D^-(\operatorname{mod} k)$ (bounded above and degreewise finite-dimensional in cohomology),*
   $$F_R(X, Y) \;\simeq\; 0 \iff F_\Gamma(X, Y) \;\simeq\; 0,$$
   *and when $t := \sup \{n : H^n F_R(X, Y) \neq 0\} > -\infty$, $\sup \{n : H^n F_\Gamma(X, Y) \neq 0\} = t - m$ with $H^{t - m} F_\Gamma(X, Y) \cong H^t F_R(X, Y)$.*

**Proof.**
(1) Immediate from Theorem 1.3(1): $F_R(X, Y)[m] \simeq k \otimes^L_T F_\Gamma(X, Y) \simeq 0$ whenever $F_\Gamma(X, Y) \simeq 0$.

(2) Set $K^{(0)} := B(U^\bullet[m], \Gamma, Y^\bullet) \simeq F_\Gamma(X, Y)$ and $K^{(j)} := \operatorname{cone}(I_j : K^{(j-1)}[q_j] \to K^{(j-1)})$ for $1 \le j \le r$, so $K^{(r)} \simeq F_R(X, Y)[m]$ by Theorem 1.3(1). Since $K^{(0)} \in D^-(k)$, induction on $j$ gives $K^{(j)} \in D^-(k)$ for every $j$. For each $1 \le j \le r$ we have the exact triangle $K^{(j-1)}[q_j] \xrightarrow{I_j} K^{(j-1)} \to K^{(j)} \to K^{(j-1)}[q_j + 1]$ with $q_j \ge 2$. Let $\tau_j := \sup \{n : H^n K^{(j)} \neq 0\} \in \mathbb{Z} \cup \{-\infty\}$. If $\tau_{j-1} = -\infty$ then $\tau_j = -\infty$; if $\tau_{j-1} \in \mathbb{Z}$, then in degrees $n \ge \tau_{j-1}$ we have $H^n(K^{(j-1)}[q_j]) = H^{n+q_j} K^{(j-1)} = 0$ and $H^n(K^{(j-1)}[q_j+1]) = H^{n+q_j+1} K^{(j-1)} = 0$ (since $q_j \ge 2$), so the long exact sequence forces $\tau_j = \tau_{j-1}$ and $H^{\tau_{j-1}} K^{(j-1)} \xrightarrow{\sim} H^{\tau_j} K^{(j)}$. Iterating across $j = 1, \dots, r$ yields $\tau_0 = \tau_r$ and $H^{\tau_0} F_\Gamma(X, Y) \cong H^{\tau_r}(F_R(X, Y)[m]) = H^{\tau_r + m} F_R(X, Y)$. Since $\tau_r = t - m$, both the vanishing equivalence ($\tau_0 = -\infty \iff \tau_r = -\infty$) and the top-degree isomorphism follow.

(3) Over an arbitrary field $k$, choose bounded complexes of finite modules $U_{\mathrm{fin}}^\bullet \in C^b(\operatorname{mod} R^{\mathrm{op}})$ ($U_{\mathrm{fin}}^a = 0$ for $|a| > A$) and $Y^\bullet \in C^b(\operatorname{mod} R)$ ($Y^b = 0$ for $|b| > B$) representing $U$ and $Y$. By Lemma 1.1, $F_\Gamma(X, Y) \simeq B(U_{\mathrm{fin}}^\bullet[m], \Gamma, Y^\bullet)$. A bar word $u \otimes [s\gamma_1 | \dots | s\gamma_\ell] \otimes y$ of cohomological degree $n$ and $\varepsilon$-weight $w \ge 0$ satisfies
$$n = |u| - m + \sum_{t=1}^\ell |s\gamma_t| + |y| \;\le\; A - m - \ell - w + B \implies \ell + w \;\le\; A + B - m - n.$$
Hence $B(U_{\mathrm{fin}}^\bullet[m], \Gamma, Y^\bullet)^n = 0$ for $n > A + B - m$ and is finite-dimensional for every $n \in \mathbb{Z}$ (only finitely many $(\ell, w)$ contribute). Filtering $B(U_{\mathrm{fin}}^\bullet[m], \Gamma, Y^\bullet)$ by the decreasing filtration $\mathcal{F}^w$ of words of $\varepsilon$-weight $\ge w$ (preserved because $m_2$ preserves $w$ and higher operations $\varepsilon_I h_I$ increase $w$ by $|I| \ge 1$), the filtration is **finite in every fixed degree $n$**. Its associated graded is $B(U_{\mathrm{fin}}^\bullet[m], S \otimes_k R, Y^\bullet)$, which by Künneth over $k$ has cohomology
$$E_1 = \bigoplus_{w \ge 0} H^*\bigl(F_R(X, Y)[m]\bigr) \otimes_k \operatorname{Tor}^S_w(k, k),$$
where $\operatorname{Tor}^S_w(k, k)$ for $w \ge 1$ is concentrated in strictly negative cohomological degrees $\le -\min_i q_i \le -2$. If $F_R(X, Y) \simeq 0$, then $E_1 = 0$, so finite filtration in each degree gives $F_\Gamma(X, Y) \simeq 0$. Conversely, if $F_R(X, Y) \not\simeq 0$ with top degree $t \le A + B$, then $w = 0$ has top cohomology $H^t F_R(X, Y)$ in degree $t - m$, while every $w \ge 1$ is supported in degrees $\le t - m - 2$. No differential can enter or leave degree $t - m$ of $w = 0$ (nor create cohomology above $t - m$), so $\sup H^* F_\Gamma(X, Y) = t - m$ with $H^{t - m} F_\Gamma(X, Y) \cong H^t F_R(X, Y)$. $\blacksquare$

---

## 2. Universal evaluation vanishing, the 3×3 octahedral comparison, the boundary dichotomy, and Euler conservation

### 2.1 Universal vanishing of $\mathrm{ev}_\Gamma$ and canonical splitting of $S_\Gamma$

Comparing $\mathrm{ev}_\Gamma : F_\Gamma(X, Y) \to O_\Gamma(X, Y)$ with $\mathrm{ev}_R : F_R(X, Y) \to O_R(X, Y)$ reveals a striking structural simplification: because $m = \sum_{i=1}^r (d_i - 2) \ge 1$ is strictly positive, transgression shifts the regular dual into strictly negative bimodule t-degrees and **kills $\mathrm{ev}_\Gamma$ identically in $D(k)$ for all inflated objects**.

**Theorem 2.1 (Universal Vanishing of $\mathrm{ev}_\Gamma$ and Evaluation Splitting of $S_\Gamma$).** *Over **any** field $k$, for any $r \ge 1$ and **all** $X, Y \in D(R)$, the evaluation morphism on inflated objects vanishes in $D(k)$:*
$$\mathrm{ev}_\Gamma = 0 : F_\Gamma(\pi^* X, \pi^* Y) \longrightarrow O_\Gamma(\pi^* X, \pi^* Y).$$
*Consequently, $S_\Gamma(X, Y) = \operatorname{cone}(\mathrm{ev}_\Gamma)$ splits in $D(k)$ (compatibly with the $T = k[\partial_1, \dots, \partial_r]$-module action when $\operatorname{char}(k) = 0$) as*
$$S_\Gamma(X, Y) \;\simeq\; O_\Gamma(X, Y) \;\oplus\; F_\Gamma(X, Y)[1].$$

**Proof.** Replace $\Gamma$ by a quasi-isomorphic proper connective strict dg algebra $\mathcal{A}$ ($\mathcal{A}^n = 0$ for $n > 0$) with canonical projection $\pi_{\mathcal{A}} : \mathcal{A} \twoheadrightarrow H^0(\mathcal{A}) = R$ (e.g. $\mathcal{A} = \tau_{\le 0}\Omega B_{\mathrm{red}}(\Gamma)$); $(F, O, S, \mathrm{ev})$ and coinduction are invariant under dg/$A_\infty$ quasi-isomorphism. Let $\widetilde{X} \xrightarrow{\sim} \pi_{\mathcal{A}}^* X$ and $\epsilon_Y : \widetilde{Y} \xrightarrow{\sim} \pi_{\mathcal{A}}^* Y$ be K-projective dg $\mathcal{A}$-resolutions. On cochains, $\mathrm{ev}_{\mathcal{A}}$ is represented by the composite across the top and right of the strict commutative square
$$\begin{CD}
\operatorname{Hom}_{\mathcal{A}}(\widetilde{X}, \mathcal{A}) \otimes_{\mathcal{A}} \widetilde{Y} @>{\mathrm{ev}_{\mathcal{A}, \widetilde{Y}}}>> \operatorname{Hom}_{\mathcal{A}}(\widetilde{X}, \widetilde{Y}) \\
@V{(\pi_{\mathcal{A}})_* \otimes \mathrm{id}_{\widetilde{Y}}}VV @VV{(\epsilon_Y)_* \;(\simeq)}V \\
\operatorname{Hom}_{\mathcal{A}}(\widetilde{X}, R) \otimes_{\mathcal{A}} \widetilde{Y} @>{\mathrm{act}}>> \operatorname{Hom}_{\mathcal{A}}(\widetilde{X}, \pi_{\mathcal{A}}^* Y)
\end{CD}$$
where $\mathrm{act}(\beta \otimes_{\mathcal{A}} \tilde{y})(\tilde{x}) := \beta(\tilde{x}) \cdot \epsilon_Y(\tilde{y})$: indeed, by left $\mathcal{A}$-linearity of $\epsilon_Y$ and inflation of $\pi_{\mathcal{A}}^* Y$,
$$\epsilon_Y\bigl(\alpha(\tilde{x}) \cdot \tilde{y}\bigr) = \alpha(\tilde{x}) \cdot \epsilon_Y(\tilde{y}) = \pi_{\mathcal{A}}\bigl(\alpha(\tilde{x})\bigr) \cdot \epsilon_Y(\tilde{y}).$$
Thus $\mathrm{ev}_{\mathcal{A}}$ factors in $D(k)$ through $(\pi_{\mathcal{A}})_* : \operatorname{RHom}_{\mathcal{A}}(\pi_{\mathcal{A}}^* X, \mathcal{A}) \to \operatorname{RHom}_{\mathcal{A}}(\pi_{\mathcal{A}}^* X, R)$ in $D(\mathcal{A}^{\mathrm{op}})$. By coinduction (as in Lemma 1.1), $(\pi_{\mathcal{A}})_*$ is $\operatorname{RHom}_R(X, \pi_{\mathcal{A}, \mathrm{bimod}})$ applied to
$$\pi_{\mathcal{A}, \mathrm{bimod}} : \operatorname{RHom}_{\mathcal{A}}(R, \mathcal{A}) \longrightarrow \operatorname{RHom}_{\mathcal{A}}(R, R) \qquad \text{in } D(E), \quad E := R \otimes_k \mathcal{A}^{\mathrm{op}}.$$
Because $E$ is a connective dg algebra ($E^{>0} = 0$), its standard derived t-structure satisfies $\operatorname{Hom}_{D(E)}(D^{\le -1}(E), D^{\ge 0}(E)) = 0$ (explicitly, $\tau_{\le -1} M \hookrightarrow M$ and $N \twoheadrightarrow \tau_{\ge 0} N = N / \tau_{\le -1} N$ are strict $E$-dg-module quasi-isomorphisms when $E^{>0} = 0$, and any K-projective resolution of $\tau_{\le -1} M$ concentrated in degrees $\le -1$ has zero degree-$0$ maps into $\tau_{\ge 0} N$). Here $\operatorname{RHom}_{\mathcal{A}}(R, \mathcal{A}) \simeq \pi^*_{\mathrm{op}}(R)[m] \in D^{\le -m}(E) \subseteq D^{\le -1}(E)$ since $m \ge 1$, while $\operatorname{RHom}_{\mathcal{A}}(R, R) \in D^{\ge 0}(E)$ by connectivity of $\mathcal{A}$ (using the nonpositive bar resolution $B(\mathcal{A}, \mathcal{A}, R)$). Hence $\pi_{\mathcal{A}, \mathrm{bimod}} = 0$ in $D(E)$, so $(\pi_{\mathcal{A}})_* = 0$ in $D(\mathcal{A}^{\mathrm{op}})$ and $\mathrm{ev}_{\mathcal{A}} = 0$ in $D(k)$. Using the explicit strict zero factorization $\tau_{\le -1}\operatorname{Hom}_{\mathcal{A}}(B(\mathcal{A}, \mathcal{A}, R), \mathcal{A}) \to \tau_{\ge 0}\operatorname{Hom}_{\mathcal{A}}(B(\mathcal{A}, \mathcal{A}, R), R)$, the cone $S_\Gamma(X, Y)$ splits compatibly with the bar-insertion operators. $\blacksquare$

### 2.2 The 3×3 octahedral comparison ($\operatorname{char}(k) = 0$)

Let $\operatorname{char}(k) = 0$ and $X, Y \in D^b(\operatorname{mod} R)$. For $r = 1$ ($q = d - 1, m = d - 2$), shift the Dual Transgression Triangle of Theorem 1.3(2) by $[-q]$ to put $\partial^\vee[-q] : F_\Gamma(X, Y) \to F_\Gamma(X, Y)[-q]$ above $-D : O_\Gamma(X, Y) \to O_\Gamma(X, Y)[-q]$ from `2026-12-06-101500` Theorem 1. By Theorem 2.1, the vertical evaluation maps $\mathrm{ev}_\Gamma$ vanish in $D(k)$ and commute strictly on the truncated bimodule model, producing an **exact 3×3 octahedral diagram in $D(k)$** whose rows and columns are exact triangles:
$$\begin{CD}
F_\Gamma(X, Y) @>{\partial^\vee[-q]}>> F_\Gamma(X, Y)[-q] @>{\pi_F[-q]}>> F_R(X, Y)[-1] @>{\delta_F[-q]}>> F_\Gamma(X, Y)[1] \\
@V{\mathrm{ev}_\Gamma = 0}VV @VV{\mathrm{ev}_\Gamma[-q] = 0}V @VV{\Psi = 0}V @VV{\mathrm{ev}_\Gamma[1] = 0}V \\
O_\Gamma(X, Y) @>{-D}>> O_\Gamma(X, Y)[-q] @>{\delta_O}>> O_R(X, Y)[1] @>{\pi^*[1]}>> O_\Gamma(X, Y)[1] \\
@V{\mathrm{loc}_\Gamma}VV @VV{\mathrm{loc}_\Gamma[-q]}V @VV{}V @VV{\mathrm{loc}_\Gamma[1]}V \\
S_\Gamma(X, Y) @>{-D_S}>> S_\Gamma(X, Y)[-q] @>>> \operatorname{cone}(-D_S) @>>> S_\Gamma(X, Y)[1] \\
@V{}VV @VV{}V @VV{}V @VV{}V \\
F_\Gamma(X, Y)[1] @>{-\partial^\vee[1-q]}>> F_\Gamma(X, Y)[1-q] @>>> F_R(X, Y) @>>> F_\Gamma(X, Y)[2]
\end{CD}$$
Here $\operatorname{cone}(-D_S) \simeq O_R(X, Y)[1] \oplus F_R(X, Y)$ (and for $r \ge 1$, $S_\Gamma(X, Y) \simeq O_\Gamma(X, Y) \oplus F_\Gamma(X, Y)[1]$ as $T$-modules, where $\operatorname{RHom}_T(k, O_\Gamma) \simeq O_R$ and $k \otimes^L_T F_\Gamma \simeq F_R[m]$). Whereas $\mathrm{ev}_R$ couples $F_R$ and $O_R$ over the base $R$, transgression decouples the two halves (`\mathrm{ev}_\Gamma = 0`) and feeds them separately into $S_\Gamma(X, Y) \simeq O_\Gamma(X, Y) \oplus F_\Gamma(X, Y)[1]$.

---

### 2.3 Poincaré–Lefschetz / Manifold-with-Boundary Dichotomy

Let $\operatorname{char}(k) = 0$ and let $X, Y \in \operatorname{mod} R$ (or $D^b(\operatorname{mod} R)$) satisfy the $r$-parameter recognition condition of `2026-12-06-110355`: writing $W := \operatorname{Hom}_R(X, Y)$, the characteristic action $W \otimes_k \Lambda(c_1, \dots, c_r) \xrightarrow{\sim} \operatorname{Ext}^*_R(X, Y)$ ($|c_i| = d_i$) is an isomorphism, equivalently $O_\Gamma(X, Y) \simeq W[0]$. Over $R$, the evaluation triangle
$$F_R(X, Y) \xrightarrow{\;\mathrm{ev}_R\;} O_R(X, Y) \xrightarrow{\;\mathrm{loc}_R\;} S_R(X, Y) \longrightarrow F_R(X, Y)[1]$$
plays the role of the **Poincaré–Lefschetz duality sequence of a compact manifold $(M, \partial M)$**: $O_R(X, Y)$ is cohomology $H^*(M)$, $F_R(X, Y)$ is relative / compactly-supported cohomology $H^*(M, \partial M)$ (governed by Poincaré duality when $\partial M = \emptyset$), and $S_R(X, Y)$ is boundary cohomology $H^*(\partial M)$. By Theorem 2.1, after $r$-parameter transgression we ALWAYS have
$$S_\Gamma(X, Y) \;\simeq\; W[0] \;\oplus\; F_\Gamma(X, Y)[1].$$
This yields the sharp dichotomy between `SOP` and `ARC`:

**(a) Closed smooth case ($X \in \operatorname{per}(R)$, $\partial M = \emptyset$, `SOP`):**
Since $X \in \operatorname{per}(R)$, $S_R(X, Y) \simeq 0$ and $\mathrm{ev}_R : F_R(X, Y) \xrightarrow{\sim} O_R(X, Y) \cong W \otimes_k \Lambda(c_1, \dots, c_r)$ is a quasi-isomorphism (in particular $U \in \operatorname{per}(R^{\mathrm{op}}) \subset D^b(\operatorname{mod} R^{\mathrm{op}})$, and the top class in $H^{\sum d_i} O_R$ comes entirely from the interior fundamental class $H^{\sum d_i} F_R \cong W$). By Poincaré / Nakayama pairing for the perfect source $X$ (`2026-12-06-110355`, §3), $D_k F_R(X, Y) \simeq O_R(Y, D_k U) \simeq D_k O_R(X, Y)$ is a free $\Lambda(c_1, \dots, c_r)$-module generated by $W^*$ in degree $-\sum_{i=1}^r d_i = -(m + 2r)$. Hence $O_\Gamma(Y, D_k U) \simeq W^*[m + 2r]$, and Lemma 1.1 / Remark 1.2 give
$$F_\Gamma(X, Y) \;\simeq\; D_k\bigl(O_\Gamma(Y, D_k U)[-m]\bigr) \;\simeq\; W[-2r].$$
(Directly via Theorem 1.5(3): $t = \sum_{i=1}^r d_i = m + 2r$, so $F_\Gamma(X, Y)$ has top degree $t - m = 2r$ with $H^{2r} F_\Gamma(X, Y) \cong W$, and lower degrees cancel in the Koszul spectral sequence.) Substituting into Theorem 2.1 gives
$$S_\Gamma(X, Y) \;\simeq\; W[0] \;\oplus\; W[-(2r - 1)],$$
creating the unavoidable **degree-$(2r - 1)$ punctured-affine-space singular residue** $H^{2r-1} S_\Gamma(X, Y) \cong W$ (`SOP`; degree $1$ for $r = 1$).

**(b) Pure-boundary and sub-fundamental boundary cases ($F_R(X, Y) \simeq 0$ or $t \le m + 1$, `ARC`):**
Suppose instead that $F_R(X, Y) \simeq 0$ (equivalently $\mathrm{loc}_R : O_R(X, Y) \xrightarrow{\sim} S_R(X, Y)$ is a quasi-isomorphism: the entire exterior sphere $W \otimes \Lambda(c_1, \dots, c_r)$ already lives on the singular boundary $S_R$, with zero interior $F_R$).
- **Exact hypothesis for $F_\Gamma(X, Y) \simeq 0$:** By Theorem 1.5(2)–(3), $F_R(X, Y) \simeq 0$ implies $F_\Gamma(X, Y) \simeq 0$ whenever **$U = \operatorname{RHom}_R(X, R) \in D^b(\operatorname{mod} R^{\mathrm{op}})$ is bounded** (characteristic-free), or more generally whenever $F_\Gamma(X, Y) \in D^-(k)$ in characteristic $0$. Under this condition, Theorem 2.1 yields
  $$F_\Gamma(X, Y) \;\simeq\; 0 \qquad \text{and} \qquad \mathrm{loc}_\Gamma : O_\Gamma(X, Y) \;\xrightarrow{\;\sim\;}\; S_\Gamma(X, Y) \;\simeq\; W[0].$$
- **Why $\Lambda_{192}$ loses the degree-$1$ path-space residue ($r = 1, d = 3, m = 1$):**
  - In **$\Lambda_{192}$**, the $8$-dimensional brick $X$ is built as the join of two skew-Kronecker points whose ordinary and singular self-Exts already agree in all degrees ($F = 0$); over the base $R$, $U = \operatorname{RHom}_R(X, R)$ is bounded and $F_R(X, X) \simeq 0$ (pure-boundary $3$-sphere $O_R(X, X) \xrightarrow{\sim} S_R(X, X) \simeq k[0] \oplus k[-3]$). Hence $F_\Gamma(X, X) \simeq 0$ and $S_L(i_L X, i_L X) \simeq S_\Gamma(X, X) \simeq k[0]$ in **all** degrees $n \in \mathbb{Z}$, with zero degree-$1$ path-space residue. Passing to $M = \Omega^2_L(i_L X)$ kills $\operatorname{Ext}^{>0}_L(M, L)$ while preserving $H^{>0} O_L(M, M) \xrightarrow{\sim} H^{>0} S_L(M, M) = 0$.
  - More generally (`2026-12-06-101500` Theorem 2, `2026-12-06-110355` §3), even when $F_R(X, Y) \not\simeq 0$, if $U \in D^b(\operatorname{mod} R^{\mathrm{op}})$ has $t = \sup H^* F_R(X, Y) \le m + 1$, Theorem 1.5(3) gives $\sup H^* F_\Gamma(X, Y) = t - m \le 1$, so $H^n S_\Gamma(X, Y) \cong H^{n+1} F_\Gamma(X, Y) = 0$ for **all** $n \ge 1$.

---

### 2.4 Bivariant Euler Conservation

**Theorem 2.2 (Bivariant Euler Conservation).** *Assume $\operatorname{char}(k) = 0$ and $r \ge 1$.*
1. *For $X, Y \in D^b(\operatorname{mod} R)$ (or any $X \in D^-(\operatorname{mod} R), Y \in D^+(\operatorname{mod} R)$), if $\dim_k H^* O_\Gamma(X, Y) < \infty$, then $\dim_k H^* O_R(X, Y) < \infty$ and $\chi\bigl(O_R(X, Y)\bigr) = 0$.*
2. *For **all** $X, Y \in D(R)$, if $\dim_k H^* F_\Gamma(X, Y) < \infty$, then $\dim_k H^* F_R(X, Y) < \infty$ and $\chi\bigl(F_R(X, Y)\bigr) = 0$.*
3. *For $X, Y \in D^b(\operatorname{mod} R)$, $\dim_k H^* S_\Gamma(X, Y) < \infty$ holds **if and only if** both $\dim_k H^* O_\Gamma(X, Y) < \infty$ and $\dim_k H^* F_\Gamma(X, Y) < \infty$; whenever this holds, $F_R(X, Y)$, $O_R(X, Y)$, and $S_R(X, Y)$ all have finite total cohomology and satisfy*
   $$\chi\bigl(F_R(X, Y)\bigr) \;=\; \chi\bigl(O_R(X, Y)\bigr) \;=\; \chi\bigl(S_R(X, Y)\bigr) \;=\; 0,$$
   *whereas over $\Gamma$ one has $\chi\bigl(S_\Gamma(X, Y)\bigr) = \chi\bigl(O_\Gamma(X, Y)\bigr) - \chi\bigl(F_\Gamma(X, Y)\bigr)$ (which equals $0$ in the closed smooth `SOP` case $\dim W - \dim W = 0$, and equals $\dim W \neq 0$ in the pure-boundary `ARC` case $F_\Gamma = 0$).*

**Proof.**
(1) By `2026-12-06-110355` (§2), $O_R(X, Y) \simeq \operatorname{RHom}_T(k, O_\Gamma(X, Y))$ is represented by the finite Koszul complex $\bigl(O_\Gamma(X, Y) \otimes_k \Lambda(c_1, \dots, c_r), \, d_P + \sum_{i=1}^r \pm c_i \partial_i\bigr)$ with $|c_i| = d_i$ odd. Filtering by the bounded exterior degree on $\Lambda(c_1, \dots, c_r)$ (a finite $2^r$-step filtration whose $E_1$-page is $H^* O_\Gamma(X, Y) \otimes_k \Lambda(c_1, \dots, c_r)$), finite-dimensionality of $H^* O_\Gamma(X, Y)$ implies $\dim_k H^* O_R(X, Y) \le 2^r \dim_k H^* O_\Gamma(X, Y) < \infty$, and Euler characteristic invariance across a finite spectral sequence gives
$$\chi\bigl(O_R(X, Y)\bigr) = \chi\bigl(O_\Gamma(X, Y)\bigr) \cdot \prod_{i=1}^r \bigl(1 + (-1)^{d_i}\bigr) = \chi\bigl(O_\Gamma(X, Y)\bigr) \cdot \prod_{i=1}^r (1 - 1) = 0$$
since $r \ge 1$ and every $d_i$ is odd.

(2) By Theorem 1.3(1), $F_R(X, Y)[m] \simeq k \otimes^L_T F_\Gamma(X, Y)$ is represented by the finite Koszul complex $\bigl(F_\Gamma(X, Y) \otimes_k \Lambda(\xi_1, \dots, \xi_r), \, d + \sum_{i=1}^r \xi_i I_i\bigr)$ with $|\xi_i| = -d_i$ odd. If $\dim_k H^* F_\Gamma(X, Y) < \infty$, filtering by exterior degree in $\Lambda(\xi_1, \dots, \xi_r)$ shows $\dim_k H^* F_R(X, Y) \le 2^r \dim_k H^* F_\Gamma(X, Y) < \infty$ and
$$(-1)^m \chi\bigl(F_R(X, Y)\bigr) = \chi\bigl(F_R(X, Y)[m]\bigr) = \chi\bigl(F_\Gamma(X, Y)\bigr) \cdot \prod_{i=1}^r \bigl(1 + (-1)^{-d_i}\bigr) = 0.$$

(3) By Theorem 2.1, $H^n S_\Gamma(X, Y) \cong H^n O_\Gamma(X, Y) \oplus H^{n+1} F_\Gamma(X, Y)$ for all $n \in \mathbb{Z}$, giving the equivalence of finite total cohomology and $\chi(S_\Gamma) = \chi(O_\Gamma) - \chi(F_\Gamma)$. Combining (1) and (2) with the exact triangle $F_R(X, Y) \to O_R(X, Y) \to S_R(X, Y) \to F_R(X, Y)[1]$ gives finite total cohomology of $S_R(X, Y)$ and $\chi(S_R(X, Y)) = \chi(O_R(X, Y)) - \chi(F_R(X, Y)) = 0 - 0 = 0$. $\blacksquare$

---

### 2.5 Ten-line proof that scalar-vertex shortening $\Gamma \rightsquigarrow L$ preserves $(F, O, S)$

**Proposition 2.3 (Invariance of $(F, O, S)$ under scalar-vertex shortening).** *Over any field $k$, let $L$ be the ordinary finite-dimensional algebra obtained from a proper connective dg replacement $Q$ of $\Gamma$ by iterated scalar-vertex shortening (`2026-12-05-030726-iterated-shortening-of-finite-type-connective-dg-algebras.md`, `2026-12-06-110355` line 65), with exact embedding $i_L : D(R) \xrightarrow{\pi^*} D(Q) \hookrightarrow D(L)$. For all $X, Y \in D(R)$, shortening induces natural quasi-isomorphisms $(F_\Gamma(X, Y), O_\Gamma(X, Y), S_\Gamma(X, Y)) \xrightarrow{\sim} (F_L(i_L X, i_L Y), O_L(i_L X, i_L Y), S_L(i_L X, i_L Y))$ compatible with evaluation.*

**Proof.** By induction on the cohomological depth $d \ge 1$ of $Q$, it suffices to check a single shortening step $Q \hookrightarrow T \simeq Q'$. For left modules, form the upper-triangular dg algebra $T = \begin{pmatrix} Q & D_k Q \\ 0 & k \end{pmatrix}$ with idempotents $e_1, e_2$ and embed $i : D(Q) \hookrightarrow D(T)$ by $i(M) := \binom{M}{0} = T e_1 \otimes_Q M$. Since $e_1 T e_1 = Q$ and $e_2(iM) = 0$, $i$ is fully faithful ($O_Q(X, Y) \xrightarrow{\sim} O_T(iX, iY)$) and sends $Q$ to $T e_1$. Resolving $Y$ by K-projective $\widetilde{Y}_Q$ over $Q$ makes $T e_1 \otimes_Q \widetilde{Y}_Q$ K-projective over $T$, so for $M = \operatorname{RHom}_T(iX, T)$ we have
$$F_T(iX, iY) = M \otimes^L_T (T e_1 \otimes_Q \widetilde{Y}_Q) \cong (M e_1) \otimes^L_Q Y = \operatorname{RHom}_T(iX, T e_1) \otimes^L_Q Y \xleftarrow{\;\sim\;} \operatorname{RHom}_Q(X, Q) \otimes^L_Q Y = F_Q(X, Y),$$
compatibly with $\mathrm{ev}_Q$ and $\mathrm{ev}_T$ (equivalently, in $T = T e_1 \oplus T e_2$, the $T e_2$ summand contributes $\operatorname{RHom}_T(iX, T e_2) \otimes_k (e_2 \cdot iY) = 0$). Next, $Q' = \operatorname{REnd}_T(G)^{\mathrm{op}}$ is formed from a compact generator $G = W \oplus w \in \operatorname{per}(T)$ with $\operatorname{thick}_T(G) = \operatorname{per}(T)$, so $\Phi := \operatorname{RHom}_T(G, -) : D(T) \xrightarrow{\sim} D(Q')$ is a derived Morita equivalence restricting to $\operatorname{per}(T) \xrightarrow{\sim} \operatorname{per}(Q')$. Because $G \in \operatorname{per}(T)$ satisfies $\operatorname{RHom}_T(E_1, T) \otimes^L_T G \xrightarrow{\sim} \operatorname{RHom}_T(E_1, G)$ and $G \otimes^L_{Q'} \operatorname{RHom}_T(G, E_2) \xrightarrow{\sim} E_2$ for all $E_1, E_2 \in D(T)$, $\Phi$ intertwines $(F_T, O_T, S_T, \mathrm{ev}_T)$ with $(F_{Q'}, O_{Q'}, S_{Q'}, \mathrm{ev}_{Q'})$ up to natural quasi-isomorphism. Truncating $Q'$ at depth $0$ to its quasi-isomorphic ordinary $H^0(Q') = L$ completes the induction. $\blacksquare$

---

## Canonical implications

- Completes the bivariant odd-transgression calculus by establishing characteristic-free vanishing of $\mathrm{ev}_\Gamma : F_\Gamma(\pi^* X, \pi^* Y) \to O_\Gamma(\pi^* X, \pi^* Y)$ (`S_\Gamma \simeq O_\Gamma \oplus F_\Gamma[1]`), the unconditional $\operatorname{char}(k) = 0$ Koszul equivalence $k \otimes^L_T F_\Gamma(X, Y) \xrightarrow{\sim} F_R(X, Y)[m]$ and Dual Transgression Triangle, the sharp characteristic-$p$ failure (`H^{pq} O_\Gamma \cong k \neq 0 = H^{(p+1)q} O_\Gamma`), Bivariant Euler Conservation ($\chi(F_R) = \chi(O_R) = \chi(S_R) = 0$), and the Poincaré–Lefschetz boundary dichotomy separating `SOP` ($X \in \operatorname{per}(R) \implies H^{2r-1} S_\Gamma \cong W$) from `ARC` ($F_R \simeq 0 \implies F_\Gamma \simeq 0$, explaining $\Lambda_{192}$).
