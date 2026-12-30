# Square-zero kernel surjectivity, sub-bifunctors, and the non-faithful Frobenius cover frontier for P(L₂)

Date: 2026-11-22T06:31:39+09:00
Agent: Antigravity

Status summary:
- Sections 1–3: `proved/agent` (not independently audited, not owner-checked).
- Section 4: `proved/agent` for the construction of $\mathcal{C}_0$, the lifting autoequivalence $\tilde\phi$, and well-definedness plus (ET1)–(ET3)$^{\mathrm{op}}$ for $(\mathcal{C}_0, \mathbb{E}_\sigma, \mathfrak{s}_\sigma)$ over every field $k$; `verified-computationally` over $\mathbb{F}_2$ and $\mathbb{F}_3$ for the (ET4) pass/fail boundary and exhaustive $b^3$-obstruction on `T163_r2 o T165_r0` (and `proved/agent` that no change of cokernel $(E, h')$ removes that obstruction for $\mathfrak{s}_\sigma$).

---

## 1. Automatic right-surjectivity of square-zero extriangulated kernels

**Theorem 1.** Let $\pi : (\mathcal{C}, \mathbb{E}_{\mathcal{C}}, \mathfrak{s}_{\mathcal{C}}) \twoheadrightarrow (\mathcal{B}, \mathbb{E}_{\mathcal{B}}, \mathfrak{s}_{\mathcal{B}})$ be a full, identity-on-objects extriangulated functor inducing natural isomorphisms $\mathbb{E}_{\mathcal{C}}(Z, X) \xrightarrow{\sim} \mathbb{E}_{\mathcal{B}}(Z, X)$, and let $M(X, Y) := \ker(\mathcal{C}(X, Y) \twoheadrightarrow \mathcal{B}(X, Y))$. Assume $M$ is a square-zero ideal ($M \circ M = 0$), so $M$ is canonically a $\mathcal{B}$-bimodule. Then for every conflation $X \xrightarrow{f} Y \xrightarrow{g} Z$ of $\mathcal{B}$ and every object $W$:
1. $g_* : M(W, Y) \twoheadrightarrow M(W, Z)$ and $f^* : M(Y, W) \twoheadrightarrow M(X, W)$ are surjective.
2. If $\pi$ admits an extriangulated section $\iota : \mathcal{B} \hookrightarrow \mathcal{C}$ ($\pi \circ \iota = \operatorname{Id}_{\mathcal{B}}$), then $M$ is separately right exact on conflations of $\mathcal{B}$:
   $$M(W, X) \xrightarrow{f_*} M(W, Y) \xrightarrow{g_*} M(W, Z) \to 0, \qquad M(Z, W) \xrightarrow{g^*} M(Y, W) \xrightarrow{f^*} M(X, W) \to 0.$$

**Proof.** Let $X \xrightarrow{\tilde f} Y \xrightarrow{\tilde g} Z$ be a conflation in $\mathcal{C}$ lifting $X \xrightarrow{f} Y \xrightarrow{g} Z$ and realizing $\delta \in \mathbb{E}_{\mathcal{C}}(Z, X) \cong \mathbb{E}_{\mathcal{B}}(Z, X)$.

For (1), take $m \in M(W, Z)$. Since $\pi(m) = 0$ and $\pi$ is an isomorphism on $\mathbb{E}$, we have $m^*(\delta) = 0$ in $\mathbb{E}_{\mathcal{C}}(W, X)$. By the exact sequence $\mathcal{C}(W, Y) \xrightarrow{\tilde g_*} \mathcal{C}(W, Z) \xrightarrow{\delta^\#} \mathbb{E}_{\mathcal{C}}(W, X)$ (Nakaoka–Palu, Corollary 3.12), there exists $h \in \mathcal{C}(W, Y)$ with $\tilde g \circ h = m$. Applying $\pi$ gives $g \circ \pi(h) = \pi(m) = 0$ in $\mathcal{B}(W, Z)$, so by exactness of $\mathcal{B}(W, -)$ there is $a \in \mathcal{B}(W, X)$ with $f \circ a = \pi(h)$. Choose a lift $\tilde a \in \mathcal{C}(W, X)$ with $\pi(\tilde a) = a$ and set $h' := h - \tilde f \circ \tilde a$. Then $\pi(h') = \pi(h) - f \circ a = 0$, so $h' \in M(W, Y)$, and $g \cdot h' = \tilde g \circ h' = \tilde g \circ h - (\tilde g \circ \tilde f) \circ \tilde a = m$. Surjectivity of $f^*$ follows by passing to opposite categories.

For (2), take $n \in M(W, Y)$ with $g \cdot n = 0$. Since $\iota$ is an extriangulated section, we may choose $\tilde f = \iota(f)$ and $\tilde g = \iota(g)$. Then $\tilde g \circ n = g \cdot n = 0$ in $\mathcal{C}(W, Z)$, so by exactness of $\mathcal{C}(W, -)$ there exists $u \in \mathcal{C}(W, X)$ with $\iota(f) \circ u = n$. Decomposing $u = \iota(u_0) + u_1$ with $u_0 \in \mathcal{B}(W, X)$ and $u_1 \in M(W, X)$ inside the direct sum $\mathcal{C}(W, Y) = \iota(\mathcal{B}(W, Y)) \oplus M(W, Y)$ gives $n = \iota(f \circ u_0) + f \cdot u_1$, whence $\iota(f \circ u_0) = 0$ and $n = f \cdot u_1 \in \operatorname{im}(f_*)$. Exactness in the contravariant variable follows by duality. ∎

**Corollaries.**
- **(No unchanged-$\mathbb{E}$ square-zero extensions of triangulated categories.)** If $\mathcal{B}$ is triangulated, applying Theorem 1(1) to the conflation $Z[-1] \to 0 \to Z$ gives $0 = M(W, 0) \twoheadrightarrow M(W, Z)$, so $M = 0$.
- **(Split Claim 32 needs no right-exactness assumption.)** In any split $k$-linear square-zero extriangulated extension with an extriangulated section and unchanged $\mathbb{E}$, separate right-exactness of $M$ is automatic by Theorem 1(2).
- **(1-Auslander obstruction.)** For $\mathcal{B} = K^{[-2, 0]}(\operatorname{proj}\mathbb{F}_p[\varepsilon]/(\varepsilon^2))$, although $\dim_{\mathbb{F}_p} HH^2_{\mathbb{F}_p}(\mathcal{B}, I_0) = 1$ (verified computationally for $p=2, 3$), the bimodule $I_0$ cannot occur as the kernel of a square-zero extriangulated extension with unchanged $\mathbb{E}$ because the conflation $P \to 0 \to M_1$ forces $M(-, M_1) = 0$.

---

## 2. No non-algebraic proper closed sub-bifunctors of $(\operatorname{proj} P(\mathbb{L}_2), \Delta_\sigma)$

Let $k$ be a field, $\Lambda := P(\mathbb{L}_2)$ the 10-dimensional symmetric preprojective algebra with arrows $b : 1 \to 1$, $a_1 : 2 \to 1$, $a_2 : 1 \to 2$ ($a_1 a_2 = b^2$, $a_2 a_1 = 0$, $b^4 = 0$), and $(\operatorname{proj}\Lambda, \mathbb{E}_\sigma, \mathfrak{s}_\sigma) = (\operatorname{proj}\Lambda, \Delta_\sigma)$ Díaz Cabrera–Muro's exotic triangulated category with right twist $\phi(b) = b + b^3$, $\phi(a_1) = a_1$, $\phi(a_2) = a_2$. Write $d(x) := \phi(x) - x$.

**Proposition 2.** Every proper closed sub-bifunctor $\mathbb{F} \subsetneq \mathbb{E}_\sigma$ on $(\operatorname{proj} P(\mathbb{L}_2), \Delta_\sigma)$ defines an algebraic extriangulated structure (coinciding with the corresponding closed sub-bifunctor of the algebraic triangulated category $(\operatorname{proj} P(\mathbb{L}_2), \Delta_\nu)$).

**Proof.** Since $\mathbb{E}_\sigma(Z, X) = \operatorname{Hom}_\Lambda(Z, X_\sigma)$ and $\phi(e_i) = e_i$, sub-bifunctors $\mathbb{F} \subseteq \mathbb{E}_\sigma$ correspond to two-sided ideals $I \subseteq \Lambda$. Note that $\operatorname{im}(d) = k \cdot b^3 \subseteq \operatorname{soc}(\Lambda)$ satisfies $\operatorname{rad}(\Lambda) \cdot \operatorname{im}(d) = \operatorname{im}(d) \cdot \operatorname{rad}(\Lambda) = 0$, and $a_2 \cdot b^3 = 0$, $e_2 \cdot b^3 = 0$.
- If $e_1 \notin I$, then every element of $e_1 I e_1$ lies in $\operatorname{rad}(e_1 \Lambda e_1)$, so $x \cdot d(c) = 0$ for every $x \in I$ and $c \in \Lambda$. Hence $c^*_\sigma(\delta) = c^*_\nu(\delta)$ for every $\delta \in \mathbb{F}$. Moreover, every triangle in $\Delta_\sigma$ whose connecting morphism has no $e_1$-unit component already lies in $\Delta_\nu$. Therefore $(\operatorname{proj}\Lambda, \mathbb{F}, \mathfrak{s}_\sigma|_{\mathbb{F}}) = (\operatorname{proj}\Lambda, \mathbb{F}, \mathfrak{s}_\nu|_{\mathbb{F}})$, which is a closed sub-bifunctor of the algebraic triangulated category $\Delta_\nu$ and hence algebraic (Claim 2).
- If $e_1 \in I$ and $I \neq \Lambda$, then since $\Lambda e_1 \Lambda = \operatorname{span}\{e_1, b, b^2, b^3, a_1, a_2, b a_1, a_2 b, a_2 b a_1\}$ has codimension $1$ in $\Lambda$ (missing only $e_2$), we must have $I = \Lambda e_1 \Lambda$. Consider the two composable $\mathbb{F}$-inflations from the triangle `T169` and its rotation:
  $$P^2 \xrightarrow{-a_2 b a_1} P^2 \xrightarrow{a_1} P^1 \quad (\delta = a_2 \in I), \qquad P^2 \xrightarrow{a_1} P^1 \xrightarrow{a_2} P^2 \quad (\delta' = a_2 b a_1 \in I).$$
  Their composite is $a_1 \circ (-a_2 b a_1) = 0 : P^2 \to P^1$, whose distinguished triangle in $\Delta_\sigma$ is $P^2 \xrightarrow{0} P^1 \xrightarrow{\binom{1}{0}} P^1 \oplus P^2 \xrightarrow{(0, e_2)} \Sigma_\sigma P^2$. Since $(0, e_2) \notin \mathbb{F}$, $0 : P^2 \to P^1$ is not an $\mathbb{F}$-inflation, so $\mathbb{F} = \Lambda e_1 \Lambda$ fails (ET4) and is not closed. ∎

---

## 3. Dropping semisimplicity in Claim 40 Theorem 2 via $[\operatorname{rad}\operatorname{End}(Q)]$

**Proposition 3.** Let $k$ be a perfect field and $\Lambda$ a basic, connected, non-separable, self-injective finite-dimensional $k$-algebra. Suppose $(\operatorname{proj}\Lambda, (-)_\tau, \Delta)$ admits a Hom-finite $k$-linear Frobenius extriangulated cover $\mathcal{C}$ with basic projective-injective generator $Q$ such that:
1. $\operatorname{End}_{\mathcal{C}}(Q) / \operatorname{rad}\operatorname{End}_{\mathcal{C}}(Q) \cong k^r$ (automatic over an algebraically closed field $k$), and
2. the induced functor $\overline{H}(-) := (\mathcal{C} / [J])(Q, -)$ is faithful on $\operatorname{proj}\Lambda$, where $J := \operatorname{rad}\operatorname{End}_{\mathcal{C}}(Q)$.

Then $\Omega^3_{\Lambda^e}(\Lambda) \cong \Lambda_\tau$ in $\operatorname{mod}(\Lambda^e)$, so $(\operatorname{proj}\Lambda, (-)_\tau, \Delta)$ is algebraic.

**Proof.** Because $[J] \subseteq [\mathcal{Q}]$ is an ideal of morphisms factoring through the projective-injective subcategory $\mathcal{Q} = \operatorname{add}(Q)$, Nakaoka–Palu Proposition 3.30 equips $\overline{\mathcal{C}} := \mathcal{C}/[J]$ with an induced Hom-finite $k$-linear Frobenius extriangulated structure having the same $\mathbb{E}$-bifunctor, the same stable category $\overline{\mathcal{C}}/[\mathcal{Q}] \simeq (\operatorname{proj}\Lambda, (-)_\tau, \Delta)$, and semisimple $\operatorname{End}_{\overline{\mathcal{C}}}(Q) = \operatorname{End}_{\mathcal{C}}(Q)/J \cong k^r$. Applying [Claim 40 Theorem 2](2026-11-22-004732-exotic-frobenius-obstructions-and-finite-type-structure.md) to $\overline{\mathcal{C}}$ gives the conclusion. ∎

**Consequence for $P(\mathbb{L}_2)$.** For any Hom-finite $k$-linear Frobenius cover $\mathcal{C}$ of $(\operatorname{proj} P(\mathbb{L}_2), \Delta_\sigma)$ over an algebraically closed field $k$, the reduced functor $\overline{H}(-) = \overline{\mathcal{C}}(Q, -)$ restricted to $\operatorname{proj} P(\mathbb{L}_2)$ factors through the stable category (since no object of $\operatorname{proj} P(\mathbb{L}_2)$ has a $Q$-summand, so any composite $Q_i \to X \to Q_j$ lies in $J$ and vanishes in $\overline{\mathcal{C}}$), is cohomological, and therefore has the form $\overline{H}(-) \cong \operatorname{Hom}_{P(\mathbb{L}_2)}(P_H, -)$ with $P_H \cong (P^1)^{m_1} \oplus (P^2)^{m_2}$. Proposition 3 rules out every cover with $m_1 \ge 1$ and $m_2 \ge 1$. Only **non-faithful** covers with $P_H = (P^1)^{m_1}$ ($m_2 = 0$, killing $a_2 b a_1$) or $P_H = (P^2)^{m_2}$ ($m_1 = 0$, killing $b^2, b^3$) can possibly exist.

---

## 4. The minimal non-faithful loophole $\mathcal{C}_0 = \operatorname{MCM}(k[[t^2, t^5]])/[\mathfrak{m}]$ and an explicit (ET4) $b^3$-obstruction

### 4.1. Construction of $\mathcal{C}_0$ and the exact autoequivalence $\tilde\phi$
Let $R := k[[x, y]]/(y^2 - x^5) \cong k[[t^2, t^5]] \subset k[[t]]$ be the $A_4$ simple curve singularity, with maximal ideal $\mathfrak{m} = (t^2, t^5)$. Its maximal Cohen–Macaulay category $\operatorname{MCM}(R)$ has exactly three indecomposables:
- $Q := R$ (semigroup $\{0, 2, 4, 5, \dots\}$),
- $P^1 := M_2 = (t^4, t^5) = t^4 k[[t]]$ (semigroup $\{4, 5, 6, \dots\}$),
- $P^2 := M_1 = (t^2, t^5) = \mathfrak{m}$ (semigroup $\{2, 4, 5, 6, \dots\}$).

Since these are nonzero ideals of the domain $R$, $\operatorname{Hom}_R(I, J) = \{q \in k((t)) : q I \subseteq J\}$. Quotienting by the ideal $[\mathfrak{m}]$ generated by $\mathfrak{m} \subset \operatorname{End}_R(Q)$ produces a 3-indecomposable Hom-finite $k$-linear Frobenius category $\mathcal{C}_0 := \operatorname{MCM}(R)/[\mathfrak{m}]$ (Nakaoka–Palu Prop. 3.30) with exact $t$-exponent bases:
- $(Q, Q): \{0\}$ (dim $1$); $(Q, P^1): \{4, 5\}$ (dim $2$); $(Q, P^2): \{2, 5\}$ (dim $2$);
- $(P^1, Q): \{0, 1\}$ (dim $2$); $(P^2, Q): \{0, 3\}$ (dim $2$);
- $(P^1, P^1): \{0, 1, 2, 3\} \sqcup \{4, 5\}$; $(P^1, P^2): \{0, 1\} \sqcup \{2, 3\}$;
- $(P^2, P^1): \{2, 3\} \sqcup \{4, 5\}$; $(P^2, P^2): \{0, 3\} \sqcup \{2, 5\}$,

where the second blocks are $[Q](-, -)$. Its stable category is $\underline{\mathcal{C}_0} = \mathcal{C}_0/[Q] \simeq \operatorname{proj} P(\mathbb{L}_2)$ via $b = t : P^1 \to P^1$, $a_2 = 1 : P^1 \to P^2$, $a_1 = t^2 : P^2 \to P^1$. Its projective-injective covers are
$$P^1 \xrightarrow{i_1 = \binom{t}{-1}} Q^2 \xrightarrow{p_1 = (t^4, t^5)} P^1, \qquad P^2 \xrightarrow{i_2 = \binom{t^3}{-1}} Q^2 \xrightarrow{p_2 = (-t^2, -t^5)} P^2,$$
inducing the Nakayama shift $\nu(b) = -b, \nu(a_1) = -a_1, \nu(a_2) = -a_2$ and the algebraic Frobenius structure $\mathcal{C}_\nu = (\mathcal{C}_0, \mathbb{E}_\nu, \mathfrak{s}_\nu)$ with stable category $(\operatorname{proj} P(\mathbb{L}_2), \Delta_\nu)$. Moreover, $H(-) = \mathcal{C}_0(Q, -) \cong \operatorname{Hom}_{P(\mathbb{L}_2)}(P^2, -)$, precisely realizing the $P_H = P^2$ non-faithful loophole of Section 3.

**Observation (exact lift of $\phi$).** The ring automorphism $\psi(t) = t + t^3$ of $k[[t]]$ preserves $R = k[[t^2, t^5]]$, $M_1 = \mathfrak{m}$, and $M_2 = t^4 k[[t]]$, hence induces an exact $k$-linear autoequivalence $\tilde\phi : \mathcal{C}_\nu \xrightarrow{\sim} \mathcal{C}_\nu$ lifting $\phi$ on $\operatorname{proj} P(\mathbb{L}_2)$ and acting as the **identity** on all Hom-spaces involving $Q$. Furthermore, $\mathcal{C}_0$ is self-dual via $D = \operatorname{Hom}_R(-, R)$.

### 4.2. The twisted pre-extriangulated structure $(\mathcal{C}_0, \mathbb{E}_\sigma, \mathfrak{s}_\sigma)$ (`proved/agent`)
Define $\mathbb{E}_\sigma(Z, X) := \operatorname{Hom}_{P(\mathbb{L}_2)}(Z, X)$ with untwisted left action and $\phi$-twisted right action $c^*_\sigma(\delta) := (\phi(\bar c))^*_\nu(\delta) = \delta \circ \nu(\phi(\bar c))$. Using Krull–Schmidt normal form over $P(\mathbb{L}_2)$, write any $\delta \in \mathbb{E}_\sigma(Z, X)$ as $\delta = u \circ \operatorname{diag}(I_r, \delta_{\mathrm{rad}}) \circ \phi(v)$ with $u \in \operatorname{Aut}(X)$, $v \in \operatorname{Aut}(Z)$, and $\delta_{\mathrm{rad}} \in \operatorname{rad}$, and set
$$\mathfrak{s}_\sigma(\delta) := \mathfrak{s}_\nu\bigl(u \circ \operatorname{diag}(I_r, \delta_{\mathrm{rad}}) \circ v\bigr).$$

**Proposition 4 (`proved/agent`).** Over every field $k$, $\mathfrak{s}_\sigma$ is well-defined and $(\mathcal{C}_0, \mathbb{E}_\sigma, \mathfrak{s}_\sigma)$ satisfies axioms (ET1), (ET2), (ET3), and (ET3)$^{\mathrm{op}}$, with projective-injectives $\operatorname{add}(Q)$ and stable pre-triangulated category $(\operatorname{proj} P(\mathbb{L}_2), \Delta_{\sigma^{-1}}) \simeq (\operatorname{proj} P(\mathbb{L}_2), \Delta_\sigma)$.

**Proof sketch (complete algebraic proof).**
1. *Key identity on $\mathcal{C}_0$:* For every $\alpha \in \operatorname{rad}\mathcal{C}_0(Z, P^1)$, writing $d(\alpha) = (\text{coeff of } t \text{ on } P^1\text{-summands}) \cdot t^3$, direct inspection of exponents on $Z \in \{Q, P^1, P^2\}$ gives $s_0 \in \mathcal{C}_0(Z, Q^2)$ such that $d(\alpha) = t^2 \circ \alpha - p_1 \circ s_0$ in $\mathcal{C}_0(Z, P^1)$. If $X \xrightarrow{f} Y \xrightarrow{g} Z$ realizes $\delta_{\mathrm{rad}}$ and $\alpha = \pi \circ \delta_{\mathrm{rad}}$, then $\alpha \circ g \in [Q](Y, P^1) = \operatorname{span}\{t^4, t^5\}$ is annihilated by $t^2$, so $s := -s_0 \circ g : Y \to Q^2$ satisfies $p_1 \circ s = d(\alpha) \circ g$ and $s \circ f = 0$.
2. *Well-definedness:* If $u \operatorname{diag}(I_r, \delta_1) \phi(v) = \operatorname{diag}(I_r, \delta_2)$, then using $\operatorname{rad}\cdot \operatorname{im}(d) = \operatorname{im}(d)\cdot \operatorname{rad} = 0$ and $d(\operatorname{rad}^2) = 0$, the difference $\operatorname{diag}(I_r, \delta_2) - u \operatorname{diag}(I_r, \delta_1) v$ equals $\begin{pmatrix} D_1 & D_2 \\ 0 & 0 \end{pmatrix}$ with $D_1 = u_{11}^{(0)} d(v_{11})$ (annihilating $p_1$) and $D_2 = d(a \circ \delta_2)$ for a scalar matrix $a = -u_{12}^{(0)} (u_{22}^{(0)})^{-1}$. Pulling back by the automorphism $c = \begin{pmatrix} I_r + D_1 & D_2 \\ 0 & I \end{pmatrix}$ and applying $M = \begin{pmatrix} I & s \\ 0 & I \end{pmatrix} \in \operatorname{Aut}(Q_{X_1} \oplus Y_2)$ from (1) gives $\mathfrak{s}_\nu(u \operatorname{diag}(I_r, \delta_1) v) = \mathfrak{s}_\nu(\operatorname{diag}(I_r, \delta_2))$.
3. *(ET3) and (ET3)$^{\mathrm{op}}$:* Normalizing $\delta_1 = \operatorname{diag}(I_{r_1}, \delta_{1,\mathrm{rad}})$ and $\delta_2 = \operatorname{diag}(I_{r_2}, \delta_{2,\mathrm{rad}})$, the equation $a_* \delta_1 = c^*_\sigma \delta_2$ rewrites as $a_* \delta_1 = (c')^*_\nu \delta_2$ for $c' = c + \begin{pmatrix} d(c_{11}) & d(c_{12}) \\ 0 & 0 \end{pmatrix}$, with $-d(c_{12}) = d(a_{12} \delta_{1,\mathrm{rad}})$. Applying (ET3) in $\mathcal{C}_\nu$ to $(a, c')$ gives $b : Y_1 \to Y_2$ whose error on the right square is $\begin{pmatrix} 0 & d(c_{12}) g_{1,2} \\ 0 & 0 \end{pmatrix}$ (since $d(c_{11}) p_{X_{1,1}} = 0$), which is removed by subtracting $\Delta b = \begin{pmatrix} 0 & s_0 g_{1,2} \\ 0 & 0 \end{pmatrix}$ from (1) without changing $b \circ f_1$. Self-duality of $\mathcal{C}_0$ coupled with $\tilde\phi^{-1}$ yields $(\mathcal{C}_\sigma)^{\mathrm{op}} \simeq \mathcal{C}_{\sigma^{-1}}$, giving (ET3)$^{\mathrm{op}}$. ∎

### 4.3. Computational (ET4) pass/fail boundary and the unavoidable $b^3$-obstruction
Over both $\mathbb{F}_2$ and $\mathbb{F}_3$ (scratch verification scripts in `.research-scratch/extriangulated-triangulated-embedding/neon-hom-finite/test_c0_et4_exact.py`, `exhaustive_2fails.py`, `inspect_t163r2_t165r0.py`, `test_all_dpp_b3.py`):
- **Passes (ET4):**
  - 22/22 injective-hull compositions (Family A+: all 18 indecomposable rotations, the split killer `SPLIT_1_b` $P^1 \xrightarrow{\binom{-b}{1}} P^1 \oplus P^1 \xrightarrow{(1, b)} P^1$ where untwisted $\mathfrak{s}_\nu$ fails (ET4), and 3 mixed unit+radical sums $I_{P^1} \oplus \text{rad}$, composed with non-diagonally twisted injective hulls).
  - 50/52 certified non-injective-hull composable pairs (Family B).
- **Fails (ET4) — explicit $b^3$-obstruction:**
  - On 2/52 certified non-injective-hull pairs (`T163_r2 o T165_r0` and `T163_r2 o T163_r0`), (ET4) **fails** over both $\mathbb{F}_2$ and $\mathbb{F}_3$.
  - Specifically, for `T163_r2 o T165_r0` over $\mathbb{F}_2$ ($A = P^1 \oplus P^2$, $B = P^1 \oplus Q^2$, $D = P^1$, $C = P^2 \oplus Q^3$, $F = P^1$, $E = P^1 \oplus P^1$):
    - In $\mathcal{C}_\nu$: exhaustive search over the entire affine solution space ($\ker_d = 5$, $\ker_e = 5$, $1024$ pairs) yields **256** valid conflation completions $(d, e)$ with $e \circ d = 0$.
    - In $\mathcal{C}_\sigma$: exhaustive search over all **1024** pairs $(d, e)$ satisfying $d f' = h' g$, $e h' = g'$, $d^*_\sigma(\delta''_\sigma) = \delta$, $e^*_\sigma(\delta') = f_*(\delta''_\sigma)$ yields **0** pairs with $e \circ d = 0$; every pair has $e \circ d \equiv t^3 = b^3 \pmod{[Q]}$.
    - By (ET3) in $\mathcal{C}_\sigma$ (Proposition 4), any other choice of cokernel conflation $(E', h'')$ for $h = g \circ f$ differs by an isomorphism $\theta : E \xrightarrow{\sim} E'$, which preserves $e \circ d$ identically; hence **no** choice of $(E', h'')$ fixes `T163_r2 o T165_r0` for $\mathfrak{s}_\sigma$.
  - **Opposing twist tension:** Perturbing $\delta''_\sigma = \begin{pmatrix} b + b^2 + b^3 & 1 \\ a_2 & a_2 b \end{pmatrix}$ back to untwisted $\delta''_\nu = \begin{pmatrix} b + b^2 & 1 \\ a_2 & a_2 b \end{pmatrix}$ restores **256** solutions with $e \circ d = 0$ on `T163_r2 o T165_r0` — directly opposing `SPLIT_1_b`, where untwisted $\mathfrak{s}_\nu$ fails (ET4) and twisted $\mathfrak{s}_\sigma$ is required.

**Open frontier question:** Does this opposing (ET4) tension (`SPLIT_1_b` vs `T163_r2 o T165_r0`) rule out *every* Frobenius extriangulated realization $\mathfrak{s}'$ on $(\mathcal{C}_0, \mathbb{E}_\sigma)$ — and more generally every non-faithful Frobenius cover of $(\operatorname{proj} P(\mathbb{L}_2), \Delta_\sigma)$ — or does a modified realization survive?

---

## Canonical implications

1. Adds Claim 41 for automatic right-surjectivity of square-zero extriangulated kernels (Theorem 1 and its corollaries on triangulated bases and split sections).
2. Strengthens Claim 40 Theorem 2 by dropping semisimplicity of $\operatorname{End}_{\mathcal{C}}(Q)$ (Proposition 3, requiring only $\operatorname{End}_{\mathcal{C}}(Q)/\operatorname{rad} \cong k^r$ and faithfulness of the reduced functor $\overline{H}$) and records Proposition 2 (no non-algebraic proper closed sub-bifunctors of $(\operatorname{proj} P(\mathbb{L}_2), \Delta_\sigma)$).
3. Updates `LEDGER.md` with the exact remaining non-faithful Frobenius cover frontier for $P(\mathbb{L}_2)$ and the `C_0 = MCM(k[[t^2, t^5]])/[m]` construction and (ET4) $b^3$-obstruction.
