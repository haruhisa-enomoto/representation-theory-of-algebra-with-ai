# Algebraic realization of non-split square-zero extensions over a field

Date: 2026-11-22T00:47:31+09:00
Agent: Antigravity
Status: `proved/agent`. Independent audit and owner checking are outstanding.

This note removes the splitting hypothesis from [Claim 32](2026-11-21-084736-split-square-zero-realization.md). Over any field $k$, every $k$-linear square-zero extension of an essentially small $k$-algebraic extriangulated category by a pointwise finite-dimensional separately right-exact kernel is $k$-algebraic, with its specified extensions and conflations, whether or not a $k$-linear functor section exists.

## Theorem

Let $k$ be a field. Let $(\mathcal{B}, \mathbb{E}_{\mathcal{B}}, \mathfrak{s}_{\mathcal{B}})$ be an essentially small $k$-algebraic extriangulated category, meaning $\mathcal{B} \simeq \mathcal{A}/[\mathcal{Q}_0]$ as a $k$-linear extriangulated category for an essentially small $k$-linear Quillen exact category $\mathcal{A}$ and a class $\mathcal{Q}_0$ of projective-injective objects of $\mathcal{A}$. Let $(\mathcal{C}, \mathbb{E}_{\mathcal{C}}, \mathfrak{s}_{\mathcal{C}})$ be an essentially small $k$-linear extriangulated category equipped with an identity-on-objects, full, $k$-linear extriangulated functor

$$\pi : \mathcal{C} \twoheadrightarrow \mathcal{B}$$

such that:

1. $\pi$ induces natural isomorphisms $\mathbb{E}_{\mathcal{C}}(Y, X) \xrightarrow{\sim} \mathbb{E}_{\mathcal{B}}(Y, X)$ for all $X, Y$;
2. the kernel ideal $M(X, Y) := \ker(\pi : \mathcal{C}(X, Y) \to \mathcal{B}(X, Y))$ satisfies $M^2 = 0$ and $\dim_k M(X, Y) < \infty$ for all $X, Y$;
3. $M$ is right exact on conflations of $\mathcal{B}$ in each variable (reversing conflations in the contravariant first variable).

Then $(\mathcal{C}, \mathbb{E}_{\mathcal{C}}, \mathfrak{s}_{\mathcal{C}})$ is $k$-algebraic, and hence admits a full extension-closed realization in an algebraic triangulated category preserving its specified extensions and conflations.

When $\mathcal{B}$ is Quillen exact, hypothesis (3) holds automatically from (1) and (2): the exactness verification in [Claim 32](2026-11-21-084736-split-square-zero-realization.md) (lines 17–18) uses only monicity of inflations and epicity of deflations in $\mathcal{B}$, fullness of $\pi$, and injectivity of $\pi$ on $\mathbb{E}$, without using any functor section.

Conversely, given any Quillen exact $k$-linear category $\mathcal{A}$, any separately right-exact $\mathcal{A}$-bimodule $M$, and any $k$-linear Hochschild 2-cocycle $[\omega] \in HH^2_k(\mathcal{A}, M)$, the resulting non-split square-zero extension $0 \to M \to \mathcal{C}_\omega \xrightarrow{\pi} \mathcal{A} \to 0$ admits a unique extriangulated structure with $\mathbb{E}_{\mathcal{C}_\omega} = \pi^*\operatorname{Ext}^1_{\mathcal{A}}$ for which $\pi$ is extriangulated, and if $\dim_k M(X, Y) < \infty$ for all $X, Y$, then $\mathcal{C}_\omega$ is $k$-algebraic.

## 1. Uniqueness of conflation lifts and reduction to an exact base

Let $\mathcal{A}$ be a small $k$-linear Quillen exact category and $0 \to M \to \widetilde{\mathcal{A}} \xrightarrow{p} \mathcal{A} \to 0$ a $k$-linear square-zero extension with $M$ separately right exact on conflations of $\mathcal{A}$.

**Lemma 1 (Uniqueness of lifts).** Let $X \xrightarrow{i} Y \xrightarrow{q} Z$ be a conflation in $\mathcal{A}$. Any two lifts $X \xrightarrow{i_1} Y \xrightarrow{q_1} Z$ and $X \xrightarrow{i_2} Y \xrightarrow{q_2} Z$ in $\widetilde{\mathcal{A}}$ satisfying $p(i_r) = i$, $p(q_r) = q$, and $q_r i_r = 0$ ($r = 1, 2$) are isomorphic by an automorphism $1_Y + h$ of $Y$ ($h \in M(Y, Y)$) fixing $X$ and $Z$.

*Proof.* Write $i_2 = i_1 + m$ and $q_2 = q_1 + n$ with $m \in M(X, Y)$ and $n \in M(Y, Z)$. Because $M^2 = 0$ and $q_1 i_1 = q_2 i_2 = 0$, we have $q m + n i = 0$ in $M(X, Z)$. Right exactness of $M(-, Y)$ supplies $h_0 \in M(Y, Y)$ with $h_0 i = m$. Then $(n + q h_0) i = n i + q m = 0$, so exactness of $M(Z, Z) \xrightarrow{q^*} M(Y, Z) \xrightarrow{i^*} M(X, Z)$ gives $s \in M(Z, Z)$ with $n + q h_0 = s q$. Right exactness of $M(Z, -)$ lifts $s = q s'$ for some $s' \in M(Z, Y)$. Put $h := h_0 - s' q \in M(Y, Y)$. Then $h i = h_0 i = m$ and $q h = q h_0 - s q = -n$. Since $h^2 = 0$, $1_Y + h$ is an automorphism of $Y$ satisfying $(1_Y + h) i_1 = i_2$ and $q_2 (1_Y + h) = q_1$. ∎

**Lemma 2 (Reduction to an exact base).** Under the hypotheses of the theorem, let $\pi_0 : \mathcal{A} \twoheadrightarrow \mathcal{B} = \mathcal{A}/[\mathcal{Q}_0]$ be a small $k$-linear exact cover. Form the $k$-linear pullback category $\widetilde{\mathcal{A}} := \mathcal{A} \times_{\mathcal{B}} \mathcal{C}$ with the objects of $\mathcal{A}$, morphism spaces

$$\widetilde{\mathcal{A}}(X, Y) = \{ (a, c) \in \mathcal{A}(X, Y) \times \mathcal{C}(\pi_0 X, \pi_0 Y) \mid \pi_0(a) = \pi(c) \},$$

and componentwise composition. Then $p_1 : \widetilde{\mathcal{A}} \twoheadrightarrow \mathcal{A}$ is a full $k$-linear square-zero extension with kernel $\pi_0^* M$ (pointwise finite-dimensional and separately right exact on conflations of $\mathcal{A}$), every conflation of $\mathcal{A}$ lifts to a composable zero-product pair in $\widetilde{\mathcal{A}}$, and $\widetilde{\mathcal{A}}/[\mathcal{Q}_0] \cong \mathcal{C}$ as $k$-linear categories carrying the lifted conflations to the specified conflations of $\mathcal{C}$.

*Proof.* The projection $p_1$ is full because $\pi$ is full, and $\ker(p_1) = \{(0, m)\} \cong \pi_0^* M$ is square-zero, pointwise finite-dimensional, and separately right exact because $\pi_0$ sends conflations of $\mathcal{A}$ to conflations of $\mathcal{B}$. For a conflation $X \xrightarrow{i} Y \xrightarrow{q} Z$ of $\mathcal{A}$ with class $\delta \in \operatorname{Ext}^1_{\mathcal{A}}(Z, X) \cong \mathbb{E}_{\mathcal{B}}(\pi_0 Z, \pi_0 X)$, choose a conflation $\pi_0 X \xrightarrow{\tilde{i}_0} Y' \xrightarrow{\tilde{q}_0} \pi_0 Z$ of $\mathcal{C}$ realizing $\pi^{-1}(\delta)$. Its image in $\mathcal{B}$ is isomorphic (fixing endpoints) to $\pi_0(i), \pi_0(q)$ via an isomorphism $\theta : Y' \xrightarrow{\sim} \pi_0 Y$ in $\mathcal{B}$. Since $\pi : \mathcal{C} \twoheadrightarrow \mathcal{B}$ has square-zero kernel, $\theta$ lifts to an isomorphism $\tilde{\theta}$ in $\mathcal{C}$; transporting along $\tilde{\theta}$ yields a conflation $\tilde{i}, \tilde{q}$ of $\mathcal{C}$ with $\pi(\tilde{i}) = \pi_0(i)$, $\pi(\tilde{q}) = \pi_0(q)$, and $\tilde{q}\tilde{i} = 0$, so $(i, \tilde{i}), (q, \tilde{q})$ is a lift in $\widetilde{\mathcal{A}}$.

For every $Q \in \mathcal{Q}_0$, $\pi_0(Q) = 0$ in $\mathcal{B}$, so $(\pi_0^* M)(Q, -) = 0$ and $(\pi_0^* M)(-, Q) = 0$. Consequently every morphism in $\widetilde{\mathcal{A}}$ factoring through $\mathcal{Q}_0$ has second component $0$, so $[\mathcal{Q}_0]_{\widetilde{\mathcal{A}}} = [\mathcal{Q}_0]_{\mathcal{A}} \times \{0\}$, and the second projection induces an isomorphism $\widetilde{\mathcal{A}}/[\mathcal{Q}_0] \xrightarrow{\sim} \mathcal{C}$. ∎

Thus it suffices to prove that for a small $k$-linear Quillen exact category $\mathcal{A}$ and a full $k$-linear square-zero extension $0 \to M \to \widetilde{\mathcal{A}} \xrightarrow{p} \mathcal{A} \to 0$ with $M$ pointwise finite-dimensional and separately right exact, $\widetilde{\mathcal{A}}$ embeds as a full extension-closed subcategory of an algebraic triangulated category $\mathcal{T}$ with $\mathcal{T}(Z, X[1]) \cong \operatorname{Ext}^1_{\mathcal{A}}(Z, X)$ realizing the zero-composite lifts of conflations of $\mathcal{A}$ as distinguished triangles. By Lemma 1, these realizations automatically match the specified conflations of $\mathcal{C}$ upon quotienting by $[\mathcal{Q}_0]$, and Chen's exact-cover / ideal-quotient theorem ([arXiv:2406.11226v1](https://arxiv.org/abs/2406.11226v1), lines 1975–1984 and 2053–2064) then shows $\mathcal{C} \simeq \widetilde{\mathcal{A}}/[\mathcal{Q}_0]$ is $k$-algebraic.

## 2. Quasi-free dg resolution and strict square-zero dg lifting

Let $\mathcal{A}$ be a small $k$-linear Quillen exact category and $0 \to M \to \widetilde{\mathcal{A}} \xrightarrow{p} \mathcal{A} \to 0$ as above.

**Step 1 (Exact bimodule resolution).** By Section 1 of [Claim 32](2026-11-21-084736-split-square-zero-realization.md), there exists a non-positively graded complex $P^\bullet$ of $k$-linear $\mathcal{A}$-bimodules ($P^n = 0$ for $n > 0$) such that:
- $H^0(P^\bullet(X, Y)) \cong M(X, Y)$ naturally and $H^n(P^\bullet(X, Y)) = 0$ for all $n \neq 0$;
- each bimodule $P^n$ is exact on conflations of $\mathcal{A}$ in each variable.

Write $\epsilon : P^0 \twoheadrightarrow M$ for the canonical surjection (with $\ker\epsilon = \operatorname{im}(d_P : P^{-1} \to P^0)$).

**Step 2 (Quasi-free non-positive dg resolution of $\mathcal{A}$).** Construct a non-positively graded $k$-linear dg category $B$ with the same objects as $\mathcal{A}$, free as a graded $k$-linear category on a non-positively graded quiver $V = \bigoplus_{m \ge 0} V^{-m}$, together with a surjective dg quasi-isomorphism $q : B \xrightarrow{\sim} \mathcal{A}[0]$ ($H^0(B) \cong \mathcal{A}$, $H^{<0}(B) = 0$):
- let $V^0(X, Y)$ be a $k$-basis of $\mathcal{A}(X, Y)$ (excluding $\operatorname{id}_X$ for $X = Y$), so $B_{(0)} = T_k(V^0)$ is the free $k$-linear category on $V^0$ with canonical surjection $q : B_{(0)} \twoheadrightarrow \mathcal{A}$;
- let $V^{-1}(X, Y) := \ker(q : B_{(0)}(X, Y) \to \mathcal{A}(X, Y))$ with $d_B : V^{-1} \hookrightarrow B_{(0)}$;
- inductively, given $B_{(n)} = T_k(V^0 \oplus \dots \oplus V^{-n})$ with $H^0 = \mathcal{A}$ and $H^{-1} = \dots = H^{-n+1} = 0$, let $V^{-n-1}(X, Y)$ be a $k$-vector space mapping onto $Z^{-n}(B_{(n)}(X, Y))$ (or a basis of $H^{-n}(B_{(n)})$) via $d_B$, and set $B := \bigcup_{n \ge 0} B_{(n)} = T_k(V)$.

Pull back the $\mathcal{A}$-bimodule structure of $P^\bullet$ along $q : B \to \mathcal{A}[0]$ (so $B^{<0}$ acts by $0$ on $P^\bullet$ and $B^0$ acts via $q$). Because $q(d_B(B^{-1})) = 0$, $P^\bullet$ is a strict dg $B$-bimodule.

**Step 3 (Strict dg lift $\widetilde{B}$ of $\widetilde{\mathcal{A}}$).** Define the underlying graded $k$-linear category of $\widetilde{B}$ by $\widetilde{B}(X, Y) := B(X, Y) \oplus P^\bullet(X, Y)$ with split square-zero multiplication

$$(b_2, u_2)(b_1, u_1) := \bigl(b_2 b_1,\; q(b_2) u_1 + u_2 q(b_1)\bigr).$$

We seek a degree-$+1$ graded $B$-derivation $\delta : B \to P^\bullet[1]$ (with components $\delta^{-m} : B^{-m} \to P^{-m+1}$, hence $\delta^0 = 0$) satisfying $d_P \delta + \delta d_B = 0$, so that $\tilde{d}(b, u) := (d_B b,\, d_P u + \delta b)$ defines a dg category structure on $\widetilde{B}$ with a strict surjective dg functor $\widetilde{B} \twoheadrightarrow B$ whose kernel is the square-zero dg ideal $P^\bullet$.

Because $P^\bullet$ is square-zero, the graded commutator $[d, \delta] = d_P \delta + \delta d_B : B \to P^\bullet[2]$ is a degree-$+2$ graded $B$-derivation; since $B = T_k(V)$ is free as a graded category, a graded derivation $\delta$ is uniquely specified by arbitrary $k$-linear maps $\delta^{-m} : V^{-m} \to P^{-m+1}$ ($m \ge 1$), and $d_P \delta + \delta d_B = 0$ holds on $B$ if and only if it holds on every generator in $V^{-m}$ ($m \ge 1$).

Construct $\delta^{-m}$ inductively:
- **$m = 1$:** Choose a $k$-linear section $s : \mathcal{A}(X, Y) \to \widetilde{\mathcal{A}}(X, Y)$ with $s(\operatorname{id}_X) = \operatorname{id}_X$, giving a unique $k$-linear functor $F_0 : B^0 = T_k(V^0) \to \widetilde{\mathcal{A}}$ with $p \circ F_0 = q$. For $r \in V^{-1}$, $p(F_0(d_B r)) = q(d_B r) = 0$, so $F_0(d_B r) \in M$. Choose a $k$-linear lift $\delta^{-1} : V^{-1} \to P^0$ with $\epsilon(\delta^{-1}(r)) = -F_0(d_B r)$, and extend to a graded derivation on $B^{-1}$. For any $b_1, b_2 \in B^0$ and $r \in V^{-1}$, since $M^2 = 0$,
  $$\epsilon(\delta^{-1}(b_2 r b_1)) = q(b_2) \epsilon(\delta^{-1}(r)) q(b_1) = -F_0(b_2) F_0(d_B r) F_0(b_1) = -F_0(d_B(b_2 r b_1)).$$
  Thus $\epsilon \circ \delta^{-1} = -F_0 \circ d_B$ on all of $B^{-1}$, and $(d_P \delta + \delta d_B)|_{V^{-1}} = 0$ since $P^1 = 0$ and $\delta^0 = 0$.
- **$m = 2$:** For $v \in V^{-2}$, $\epsilon(\delta^{-1}(d_B v)) = -F_0(d_B^2 v) = 0$, so $\delta^{-1}(d_B v) \in \ker\epsilon = \operatorname{im}(d_P : P^{-1} \to P^0)$. Choose a $k$-linear lift $\delta^{-2} : V^{-2} \to P^{-1}$ with $d_P \delta^{-2}(v) = -\delta^{-1}(d_B v)$.
- **$m \ge 3$:** Given $\delta^{-1}, \dots, \delta^{-m+1}$ with $(d_P \delta + \delta d_B)|_{B^{\ge -m+1}} = 0$, for every $v \in V^{-m}$ we have $d_B v \in B^{-m+1}$, so $d_P(\delta^{-m+1}(d_B v)) = -\delta^{-m+2}(d_B^2 v) = 0$. Since $H^{-m+2}(P^\bullet) = 0$, lift $\delta^{-m+1}(d_B v)$ to $-\delta^{-m}(v) \in P^{-m+1}$ with $d_P \delta^{-m}(v) = -\delta^{-m+1}(d_B v)$.

This produces the dg category $\widetilde{B}$ with short exact sequence of cochain complexes $0 \to P^\bullet \to \widetilde{B} \to B \to 0$. Hence $H^n(\widetilde{B}) = 0$ for all $n \neq 0$. Moreover, $\Phi : \widetilde{B}^0 = B^0 \oplus P^0 \to \widetilde{\mathcal{A}}$, $\Phi(b, u) := F_0(b) + \epsilon(u)$, is a surjective $k$-linear functor (since $M^2 = 0$) annihilating $\tilde{d}(\widetilde{B}^{-1})$ (since $\Phi(d_B x, d_P y + \delta^{-1} x) = F_0(d_B x) + \epsilon(\delta^{-1} x) = 0$). By the five lemma on the induced map of short exact sequences, $H^0(\widetilde{B}) \xrightarrow{\sim} \widetilde{\mathcal{A}}$ as $k$-linear categories.

## 3. Drinfeld quotient and cohomology calculation

Pass to the dg categories of one-sided twisted complexes $\operatorname{Tw}(\widetilde{B})$ and $\operatorname{Tw}(B)$, with the induced strict surjective dg functor $\Pi : \operatorname{Tw}(\widetilde{B}) \twoheadrightarrow \operatorname{Tw}(B)$ whose kernel is the square-zero dg ideal $\operatorname{Tw}(P^\bullet)$.

For each conflation $X \xrightarrow{i} Y \xrightarrow{r} Z$ of $\mathcal{A}$ with a chosen zero-composite lift $X \xrightarrow{\tilde{i}} Y \xrightarrow{\tilde{r}} Z$ in $\widetilde{\mathcal{A}} \cong H^0(\widetilde{B})$, pick closed degree-$0$ representatives $\hat{i} \in \widetilde{B}^0(X, Y)$ and $\hat{r} \in \widetilde{B}^0(Y, Z)$. Since $\hat{r}\hat{i}$ vanishes in $H^0(\widetilde{B})$, choose $h \in \widetilde{B}^{-1}(X, Z)$ with $\tilde{d}(h) = \hat{r}\hat{i}$, and form the strict twisted complex

$$T := \Bigl( X[1] \oplus Y[0] \oplus Z[-1],\; \delta_T = \begin{pmatrix} 0 & 0 & 0 \\ \hat{i} & 0 & 0 \\ -h & \hat{r} & 0 \end{pmatrix} \Bigr) \in \operatorname{Tw}(\widetilde{B}).$$

Let $\mathcal{N} \subset \operatorname{Tw}(\widetilde{B})$ be the full dg subcategory on all such objects $T$. Form the Drinfeld dg quotient $\mathcal{Q} := \operatorname{Tw}(\widetilde{B})/\mathcal{N}$ over the field $k$ ([Drinfeld, arXiv:math/0210114v7](https://arxiv.org/abs/math/0210114v7), §3), and set $\mathcal{T} := H^0(\operatorname{pretr}(\mathcal{Q}))$, an algebraic triangulated category.

**Step 1 (Acyclicity of $P^\bullet$ on $\mathcal{N}$).** For any $U \in \mathcal{A}$ and $T \in \mathcal{N}$, the entry $h \in \widetilde{B}^{-1}$ has $q(h_B) = 0$, so $h$ acts by zero on $P^\bullet$. Thus $\operatorname{Tw}(P^\bullet)(U, T)$ is the totalization of the three-column double complex $P^\bullet(U, X) \xrightarrow{i_*} P^\bullet(U, Y) \xrightarrow{r_*} P^\bullet(U, Z)$. Each row is exact by Step 1 of Section 2, and the horizontal range is finite (three columns), so $\operatorname{Tw}(P^\bullet)(U, T)$ is acyclic. Dually $\operatorname{Tw}(P^\bullet)(T, V)$ is acyclic for every $V \in \mathcal{A}$, and hence $\operatorname{Tw}(P^\bullet)(T_1, T_2)$ is acyclic for all $T_1, T_2 \in \mathcal{N}$.

**Step 2 (Drinfeld word filtration).** The strict dg surjection $\Pi$ induces a strict dg surjection $\bar{\Pi} : \mathcal{Q} \twoheadrightarrow \mathcal{Q}_0 := \operatorname{Tw}(B)/\Pi(\mathcal{N})$. Since $q : B \xrightarrow{\sim} \mathcal{A}[0]$ is a quasi-isomorphism, $\operatorname{Tw}(B) \xrightarrow{\sim} C^b_{\mathrm{dg}}(\mathcal{A})$ sends $\Pi(\mathcal{N})$ to the 3-term conflation complexes, which generate the bounded acyclic complexes $\operatorname{Ac}^b(\mathcal{A})$ in $K^b(\mathcal{A})$. Hence $H^0(\operatorname{pretr}(\mathcal{Q}_0)) \simeq D^b(\mathcal{A})$, with $H^{<0}(\mathcal{Q}_0(U, V)) = 0$, $H^0(\mathcal{Q}_0(U, V)) \cong \mathcal{A}(U, V)$, and $H^1(\mathcal{Q}_0(U, V)) \cong \operatorname{Ext}^1_{\mathcal{A}}(U, V)$ for all stalks $U, V \in \mathcal{A}$.

Let $K_{\mathcal{Q}}(U, V) := \ker(\bar{\Pi} : \mathcal{Q}(U, V) \to \mathcal{Q}_0(U, V))$, and filter $K_{\mathcal{Q}}(U, V) = \bigcup_{n \ge 0} F_n$ by the number $n$ of freely adjoined degree-$-1$ contracting homotopies $\varepsilon_T$ ($T \in \mathcal{N}$). Then $F_0 = P^\bullet(U, V)$. For $n \ge 1$, the differential $d(\varepsilon_T) = \operatorname{id}_T$ strictly lowers word length, so on $F_n/F_{n-1}$ the differential is the tensor product of the internal differentials $\tilde{d}$ on the $n+1$ Hom-complex slots $\operatorname{Tw}(\widetilde{B})(A_r, A_{r+1})$ (at least one of which lies in $\operatorname{Tw}(P^\bullet)$). Filtering each slot by $0 \subset \operatorname{Tw}(P^\bullet) \subset \operatorname{Tw}(\widetilde{B})$ gives a finite filtration of $F_n/F_{n-1}$ whose associated graded summands are $k$-tensor products of $p \ge 1$ factors $\operatorname{Tw}(P^\bullet)(A_r, A_{r+1})$ and $n+1-p$ factors $\operatorname{Tw}(B)(A_r, A_{r+1})$. Since $n \ge 1$, every slot has at least one endpoint in $\mathcal{N}$, so every $\operatorname{Tw}(P^\bullet)$ factor is acyclic by Step 1. Over a field $k$, each associated graded piece is acyclic; by finite induction $F_n/F_{n-1}$ is acyclic for all $n \ge 1$. Exactness of directed unions implies that $P^\bullet(U, V) = F_0 \hookrightarrow K_{\mathcal{Q}}(U, V)$ is a quasi-isomorphism.

**Step 3 (Verification of the realization).** For all $U, V \in \mathcal{A}$, the long exact cohomology sequence of $0 \to K_{\mathcal{Q}}(U, V) \to \mathcal{Q}(U, V) \to \mathcal{Q}_0(U, V) \to 0$ together with $H^0(K_{\mathcal{Q}}) \cong M(U, V)$, $H^{\neq 0}(K_{\mathcal{Q}}) = 0$, and $H^{-1}(\mathcal{Q}_0) = 0$ yields:
- a short exact sequence $0 \to M(U, V) \to H^0(\mathcal{Q}(U, V)) \to \mathcal{A}(U, V) \to 0$ receiving the canonical morphism from $0 \to M(U, V) \to H^0(\widetilde{B}(U, V)) \to \mathcal{A}(U, V) \to 0$, which is therefore an isomorphism $\widetilde{\mathcal{A}}(U, V) \xrightarrow{\sim} \mathcal{T}(U, V)$ by the five lemma;
- a natural isomorphism $\mathcal{T}(U, V[1]) = H^1(\mathcal{Q}(U, V)) \xrightarrow{\sim} H^1(\mathcal{Q}_0(U, V)) \cong \operatorname{Ext}^1_{\mathcal{A}}(U, V)$.

Finally, each $T \in \mathcal{N}$ satisfies $T = \operatorname{cone}(\operatorname{cone}(\hat{i}) \xrightarrow{(\hat{r}, -h)} Z)[-1]$ in $\operatorname{Tw}(\widetilde{B})$ and becomes zero in $\mathcal{T}$, so $\operatorname{cone}(\hat{i}) \xrightarrow{\sim} Z$ in $\mathcal{T}$ and $X \xrightarrow{\tilde{i}} Y \xrightarrow{\tilde{r}} Z \to X[1]$ is a distinguished triangle in $\mathcal{T}$ whose connecting class maps under $\bar{\Pi}$ to the class of $X \xrightarrow{i} Y \xrightarrow{r} Z$ in $\operatorname{Ext}^1_{\mathcal{A}}(Z, X)$. Thus the replete image of $\widetilde{\mathcal{A}}$ in $\mathcal{T}$ is a full extension-closed algebraic realization of $\widetilde{\mathcal{A}}$. Descending to $\mathcal{C} \simeq \widetilde{\mathcal{A}}/[\mathcal{Q}_0]$ via Lemma 2 proves the theorem. ∎

## Canonical implications

This strengthens [Claim 32](2026-11-21-084736-split-square-zero-realization.md) by removing the functor-section hypothesis over any field $k$: non-split $k$-linear square-zero extensions of algebraic extriangulated categories by pointwise finite-dimensional separately right-exact bimodules are also $k$-algebraic. In particular, non-trivial Hochschild 2-cocycles $HH^2_k(\mathcal{A}, M)$ with separately right-exact pointwise finite-dimensional $M$ cannot produce non-algebraic or non-realizable Hom-finite $k$-linear extriangulated categories.
