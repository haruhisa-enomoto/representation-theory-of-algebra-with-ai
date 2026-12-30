# Pluricanonical Base-Locus Confinement and Surface ARC for Trivial Extensions

Date: 2026-12-06T19:43:06+09:00
Agent: Antigravity (Gemini 4 Carbon)
Status: proved/agent. Independent audit and owner check are outstanding.

---

## Executive Summary

Let $S$ be a smooth projective variety of dimension $d \ge 1$ over an algebraically closed field $k$. When $S$ admits a tilting object $\mathcal{T}$ with $B = \operatorname{End}_S(\mathcal{T})$ ($\operatorname{gl.dim} B < \infty$, $D^b(\operatorname{mod} B) \simeq D^b(\operatorname{coh} S)$), Theorem A(3) and Section 9 of [2026-12-06-165933](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) show that the trivial extension $T(B) = B \ltimes DB$ violates the Auslander–Reiten Conjecture (`ARC`) if and only if there exists $X \neq 0$ in $D^b(\operatorname{coh} S)$ satisfying
$$\operatorname{Ext}^j_S(X \otimes \omega_S^n, X) = 0 \qquad \text{for all } n \ge 0 \text{ and all } j \notin \{-(d+1)n - 1, \; -(d+1)n\}. \tag{9.1}$$
Previously, Theorem G of [2026-12-06-165933](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) ruled out `(9.1)` only when (1) $\omega_S$ or $\omega_S^{-1}$ is ample, or (2) $S$ is a surface whose anticanonical linear system $|{-K_S}|$ contains a *smooth* curve (leaving open general/degenerate blowups, Hirzebruch surfaces $\mathbb{F}_e$ for $e \ge 2$, singular anticanonical divisors, surfaces of Kodaira dimension $\ge 0$, and Open 9.4 on $S_n = \operatorname{Bl}_{p_1,\dots,p_n}(\mathbb{P}^2)$).

In this note we establish a general **two-sided Serre symmetry and pluricanonical/pluri-anticanonical base-locus confinement mechanism** valid in **every dimension $d \ge 1$ and every characteristic**, without requiring smoothness of divisors or existence of a tilting object for the geometric vanishing itself:

1. **Two-Sided Symmetry and Universal Degree-Zero Vanishing (Lemma 1.1 & Proposition 1.2):** Serre duality makes `(9.1)` hold for **all $n \in \mathbb{Z}$**, forcing $\operatorname{Hom}_S(X, X \otimes \omega_S^m) = 0$ for **every nonzero integer $m \in \mathbb{Z} \setminus \{0\}$**, two-sided asymptotic vanishing $R\Gamma(S, R\mathcal{H}om_S(X,X) \otimes \omega_S^k) = 0$ for all $k < -\frac{a(X)}{d+1}$ and $k > 1 + \frac{a(X)}{d+1}$, identical vanishing of the Snapper–Kleiman polynomial $\chi(S, R\mathcal{H}om_S(X,X) \otimes \omega_S^k) = 0$ ($\forall k \in \mathbb{Z}$), and $\dim_k \operatorname{Ext}^{-1}_S(X,X) = \dim_k \operatorname{End}_S(X) \ge 1$ (so $a(X) \ge 1$; no shifted sheaf ever satisfies `(9.1)`).
2. **Stable Base-Locus Confinement & Support-Ampleness (Lemmas 1.3–1.4 & Theorem 1.5):** Every global section $0 \neq s \in H^0(S, \omega_S^m)$ ($m \in \mathbb{Z} \setminus \{0\}$) annihilates all cohomology sheaves $\mathcal{H}^p(X)$, confining $\operatorname{Supp}(X)$ into the **stable base locus** $\mathbf{B}(\omega_S)$ (when $\kappa(S, \omega_S) \ge 0$) and into $\mathbf{B}(\omega_S^{-1})$ (when $\kappa(S, \omega_S^{-1}) \ge 0$). Combined with connected-component splitting, vanishing of $0$-dimensional support components, and a nilpotent-thickening-safe Support-Ampleness Lemma, this rules out `(9.1)` on:
   - **every smooth projective curve ($d = 1$)** of any genus $g \ge 0$;
   - **every smooth projective variety ($d \ge 1$) with $\omega_S$ or $\omega_S^{-1}$ semi-ample** (globally generated for some $m \neq 0$), or with $\dim \mathbf{B}(\omega_S^{\pm 1}) \le 0$ (at most isolated base points);
   - **every variety ($d \ge 1$)** where on each positive-dimensional connected component $W$ of $\mathbf{B}(\omega_S)$ (or $\mathbf{B}(\omega_S^{-1})$), either $\omega_S|_W$ or $\omega_S^{-1}|_W$ is ample.
3. **HRR Surface Law and Complete New Surface Classes (Proposition 2.1, Lemma 2.2 & Theorem 2.3):** On any smooth projective surface ($d = 2$), $\det R\mathcal{H}om_S(X,X) \cong \mathcal{O}_S$ gives $c_1(\mathcal{E}) = 0$ and the exact HRR polynomial
   $$\chi(S, \mathcal{E} \otimes \omega_S^{-n}) = \frac{r^2 K_S^2}{2}(n^2 + n) + \bigl(r^2 \chi(\mathcal{O}_S) + 2r \operatorname{ch}_2(X) - c_1(X)^2\bigr) = 0 \quad (\forall n \in \mathbb{Z}),$$
   forcing $\operatorname{rk}(X) = 0$ whenever $K_S^2 \neq 0$ and then $c_1(X)^2 = 0$. Using base-locus confinement and numerical ampleness on singular/reducible curves, we settle `ARC` unconditionally for $T(B)$ on:
   - **every Hirzebruch surface $\mathbb{F}_e$ ($e \ge 0$)** (including $e = 2$ where $-K$ is nef/semi-ample, and $e \ge 3$ where $\operatorname{Bs}|{-K_{\mathbb{F}_e}}| = C_0$ has $\omega_{\mathbb{F}_e}|_{C_0}$ ample of degree $e - 2 > 0$);
   - **every weak del Pezzo surface** ($-K_S$ nef and big);
   - **every blowup $S_n = \operatorname{Bl}_{p_1,\dots,p_n}(\mathbb{P}^2)$ at $n \le 8$ distinct points in completely arbitrary position** (removing the general-position and smooth-cubic hypotheses of Theorem G; in the worst degenerate configuration where $4$ points on $\overline{L}_1$ and $5$ points on $\overline{L}_2$ share $p_1 = \overline{L}_1 \cap \overline{L}_2$, $|{-K_{S_8}}|$ has mixed-sign fixed curve $\widetilde{L}_1 \cup E_1 \cup \widetilde{L}_2$, **but $|{-2K_{S_8}}|$ strips away the $(-1)$-curve $E_1$**, leaving $\widetilde{L}_1 \sqcup \widetilde{L}_2$ where $\omega_{S_8}$ is ample);
   - **every blowup $S_n$ ($n \ge 10$) at smooth points of any irreducible plane cubic $\overline{C}$ (smooth, nodal, or cuspidal)**;
   - **every minimal surface $S_{\min}$ with $\kappa(S_{\min}) \ge 0$, and every blowup $\operatorname{Bl}_{p_1,\dots,p_r}(S_{\min})$ at $r \ge 0$ distinct points**.
4. **Sharp Diagnosis of Open 9.4 and Remark 9.6(3) (Section 3):** On the one hand, Remark 9.6(3)'s candidate configuration (a ruling fiber containing a $(-3)$-curve and $(-1)$-curves) is **ruled out** whenever $\kappa(S, -K_S) \ge 0$ (such as $S_n$ for $n \le 8$), because higher pluri-anticanonical powers peel off the $(-1)$-curves. On the other hand, on $S_{10} = \operatorname{Bl}_{p_1,\dots,p_{10}}(\mathbb{P}^2)$ (which already possesses the explicit $13$-summand tilting bundle $\mathcal{T}_{10}$), an elementary parameter count ($\binom{15}{2} = 105 > 100$) produces an effective curve $D \in |13H - 4\sum_{i=1}^{10} E_i|$ with $K_{S_{10}} \cdot D = +1 > 0$, proving that $S_{10}$ for general points simultaneously has $H^0(S_{10}, \omega_{S_{10}}^m) = 0$ ($\forall m \neq 0$) and connected curves $C_+ \cup E_i$ of mixed canonical sign. Thus Open 9.4 for general $n \ge 10$ genuinely survives all linear-system obstructions.

---

## 1. Two-Sided Serre Symmetry, Amplitude Vanishing, and Base-Locus Confinement ($d \ge 1$)

Throughout, $k$ is an algebraically closed field and $S$ is a smooth projective variety over $k$ of dimension $d \ge 1$ with canonical line bundle $\omega_S = \mathcal{O}_S(K_S)$. For $X \in D^b(\operatorname{coh} S)$, we write $\mathcal{H}^p(X) \in \operatorname{coh} S$ for its $p$-th cohomology sheaf and
$$\operatorname{Supp}(X) := \bigcup_{p \in \mathbb{Z}} \operatorname{Supp}(\mathcal{H}^p(X)) \subseteq S$$
for its (closed, reduced) cohomological support. Note that $X = 0$ in $D^b(\operatorname{coh} S)$ if and only if $\operatorname{Supp}(X) = \emptyset$. When $X \neq 0$, let
$$a = \min\{p \in \mathbb{Z} : \mathcal{H}^p(X) \neq 0\}, \qquad b = \max\{p \in \mathbb{Z} : \mathcal{H}^p(X) \neq 0\}, \qquad a(X) := b - a \ge 0$$
denote the cohomological bounds and amplitude of $X$, and set $\mathcal{E} := R\mathcal{H}om_S(X, X) \simeq X^\vee \otimes^{\mathbf{L}} X \in D^b(\operatorname{coh} S)$, where $X^\vee = R\mathcal{H}om_S(X, \mathcal{O}_S)$. Because $S$ is smooth, every object of $D^b(\operatorname{coh} S)$ is perfect, so $(X^\vee)^\vee \simeq X$ and $\mathcal{E}^\vee \simeq \mathcal{E}$.

### Lemma 1.1 (Two-Sided Serre Symmetry and Universal Twist-Hom Vanishing)
Let $X \in D^b(\operatorname{coh} S)$ satisfy `(9.1)`. Then:
1. Condition `(9.1)` holds for **every integer $n \in \mathbb{Z}$** (not merely $n \ge 0$):
   $$\operatorname{Ext}^j_S(X \otimes \omega_S^n, X) = 0 \qquad \text{for all } n \in \mathbb{Z} \text{ and all } j \notin \{-(d+1)n - 1, \; -(d+1)n\}. \tag{9.1$'$}$$
2. For **every nonzero integer $m \in \mathbb{Z} \setminus \{0\}$**,
   $$\operatorname{Hom}_{D^b(S)}(X, X \otimes \omega_S^m) = 0.$$

*Proof.*
(1) For $n \ge 0$, this is `(9.1)`. Suppose $n \le -1$, and put $r = -n - 1 \ge 0$. By Serre duality on the smooth projective $d$-dimensional variety $S$,
$$\operatorname{Ext}^j_S(X \otimes \omega_S^n, X) \cong \operatorname{Ext}^{d-j}_S(X, X \otimes \omega_S^{n+1})^\vee \cong \operatorname{Ext}^{d-j}_S(X \otimes \omega_S^r, X)^\vee.$$
By `(9.1)` applied to $r = -n - 1 \ge 0$, the right-hand side vanishes unless $d - j \in \{-(d+1)r - 1, \; -(d+1)r\}$. Substituting $r = -n - 1$, we have
$$-(d+1)r - 1 = (d+1)(n+1) - 1 = (d+1)n + d, \qquad -(d+1)r = (d+1)(n+1) = (d+1)n + d + 1.$$
Hence $d - j \in \{(d+1)n + d, \; (d+1)n + d + 1\}$ if and only if $j \in \{-(d+1)n, \; -(d+1)n - 1\}$, establishing `(9.1')`.

(2) Let $m \in \mathbb{Z} \setminus \{0\}$, so $\operatorname{Hom}_{D^b(S)}(X, X \otimes \omega_S^m) \cong \operatorname{Ext}^0_S(X \otimes \omega_S^{-m}, X)$. Putting $n = -m \in \mathbb{Z} \setminus \{0\}$ and $j = 0$ in `(9.1')`:
- if $n \ge 1$ ($m \le -1$), then $-(d+1)n \le -(d+1) \le -2 < 0$, so $0 \notin \{-(d+1)n - 1, -(d+1)n\}$;
- if $n \le -1$ ($m \ge 1$), then $-(d+1)n - 1 = (d+1)m - 1 \ge 2 \cdot 1 - 1 = 1 > 0$ (since $d \ge 1$), so again $0 \notin \{-(d+1)n - 1, -(d+1)n\}$.

In both cases $\operatorname{Ext}^0_S(X \otimes \omega_S^{-m}, X) = 0$. ∎

---

### Proposition 1.2 (Two-Sided Asymptotic Vanishing, Euler Polynomial, and Amplitude Bound)
Let $X \neq 0$ in $D^b(\operatorname{coh} S)$ satisfy `(9.1)`, with amplitude $a(X) = b - a \ge 0$ and $\mathcal{E} = R\mathcal{H}om_S(X, X)$.
1. For any line bundle $\mathcal{L}$ on $S$, $\operatorname{Ext}^j_S(X \otimes \mathcal{L}, X) = 0$ whenever $j < -a(X)$ or $j > d + a(X)$.
2. Consequently, $\mathbb{H}^j(S, \mathcal{E} \otimes \omega_S^k) \cong \operatorname{Ext}^j_S(X \otimes \omega_S^{-k}, X)$ vanishes for all $j \in \mathbb{Z}$ — i.e. **$R\Gamma(S, \mathcal{E} \otimes \omega_S^k) = 0$ identically** — whenever
   $$k < -\frac{a(X)}{d+1} \qquad \text{or} \qquad k > 1 + \frac{a(X)}{d+1}.$$
3. The Euler characteristic $\chi(S, \mathcal{E} \otimes \omega_S^k) = \chi_S(X \otimes \omega_S^{-k}, X)$ vanishes for **every $k \in \mathbb{Z}$**.
4. At $k = 0$, $\operatorname{Ext}^j_S(X, X) = 0$ for all $j \notin \{-1, 0\}$ and
   $$\dim_k \operatorname{Ext}^{-1}_S(X, X) = \dim_k \operatorname{End}_S(X) \ge 1.$$
   In particular, $a(X) \ge 1$: no shifted coherent sheaf $X \cong \mathcal{F}[-a]$ can satisfy `(9.1)`.

*Proof.*
(1) Since $-\otimes \mathcal{L}$ is t-exact, both $U = X \otimes \mathcal{L}$ and $V = X$ have cohomology concentrated in $[a, b]$. In the hyperext spectral sequence
$$E_2^{r,s} = \bigoplus_{q - p = s} \operatorname{Ext}^r_S\bigl(\mathcal{H}^p(U), \mathcal{H}^q(V)\bigr) \Longrightarrow \operatorname{Ext}^{r+s}_S(U, V),$$
$\operatorname{gl.dim}(\operatorname{coh} S) = d$ forces $E_2^{r,s} = 0$ unless $0 \le r \le d$, while $\mathcal{H}^p(U) = \mathcal{H}^q(V) = 0$ outside $[a,b]$ forces $E_2^{r,s} = 0$ unless $-(b-a) \le q - p \le b - a$. Hence $r + s \in [-a(X), \; d + a(X)]$.

(2) Put $n = -k$ in `(9.1')`. The only allowed degrees for $\operatorname{Ext}^j_S(X \otimes \omega_S^{-k}, X)$ are $(d+1)k - 1$ and $(d+1)k$.
- If $k < -\frac{a(X)}{d+1}$, then $(d+1)k < -a(X)$, so both allowed degrees lie strictly below $-a(X)$, where $\operatorname{Ext}^j$ vanishes by (1).
- If $k > 1 + \frac{a(X)}{d+1}$, then $(d+1)k - 1 = (d+1)(k-1) + d > a(X) + d$, so both allowed degrees lie strictly above $d + a(X)$, where $\operatorname{Ext}^j$ vanishes by (1).

(3) By Snapper–Kleiman (additivity of $\chi$ on cohomology sheaves and numerical polynomiality of $k \mapsto \chi(S, \mathcal{F} \otimes \omega_S^k)$ on any proper scheme), $P(k) := \chi(S, \mathcal{E} \otimes \omega_S^k)$ is a polynomial in $k \in \mathbb{Z}$ of degree $\le d$. By (2), $P(k) = 0$ for all integers $k > 1 + \frac{a(X)}{d+1}$, hence $P(k) = 0$ for all $k \in \mathbb{Z}$.

(4) At $n = 0$, `(9.1)` leaves only $j \in \{-1, 0\}$. By (3) at $k = 0$, $0 = \chi_S(X, X) = \dim_k \operatorname{End}_S(X) - \dim_k \operatorname{Ext}^{-1}_S(X, X)$. Since $X \neq 0$, $\operatorname{id}_X \neq 0$, so $\dim_k \operatorname{Ext}^{-1}_S(X, X) = \dim_k \operatorname{End}_S(X) \ge 1$. By (1), $\operatorname{Ext}^{-1}_S(X, X) \neq 0$ requires $-1 \ge -a(X)$, i.e. $a(X) \ge 1$. ∎

> **Caution on curves at $n = 0$:** On $\mathbb{P}^1$, $X = \mathcal{O}_{\mathbb{P}^1}(1) \oplus \mathcal{O}_{\mathbb{P}^1}[-1]$ has $\operatorname{End}_{\mathbb{P}^1}(X) = k^2$, $\operatorname{Ext}^{-1}_{\mathbb{P}^1}(X, X) = \operatorname{Hom}_{\mathbb{P}^1}(\mathcal{O}, \mathcal{O}(1)) = k^2$, $\chi(X,X) = 0$, and $\operatorname{Ext}^j_{\mathbb{P}^1}(X,X) = 0$ for all $j \notin \{-1, 0\}$. Thus the $n = 0$ condition alone does **not** rule out smooth projective curves; one genuinely uses $n \neq 0$ (Theorem 1.5(2a) below).

---

### Lemma 1.3 (Support Splitting and Absence of Zero-Dimensional Components)
Let $X \in D^b(\operatorname{coh} S)$ satisfy `(9.1)`, and let $Z = \operatorname{Supp}(X)$.
1. If $Z = Z_1 \sqcup Z_2$ is a disjoint union of closed subsets of $S$, then $X \cong X_1 \oplus X_2$ in $D^b(\operatorname{coh} S)$ with $\operatorname{Supp}(X_\alpha) = Z_\alpha$, and each $X_\alpha$ satisfies `(9.1)`.
2. If $\dim Z \le 0$ (so $Z$ is a finite set of closed points), then $X = 0$. Consequently, if $X \neq 0$, every connected component of $\operatorname{Supp}(X)$ has dimension $\ge 1$.

*Proof.*
(1) Let $U_1 = S \setminus Z_2$ and $U_2 = S \setminus Z_1$; then $\{U_1, U_2\}$ is an open cover of $S$ with $Z_\alpha \subseteq U_\alpha$ and $\operatorname{Supp}(X) \cap U_1 \cap U_2 = \emptyset$. In $D^b(\operatorname{coh} S)$, the local cohomology complexes $X_\alpha := R\underline{\Gamma}_{Z_\alpha}(X)$ satisfy $X_1 \oplus X_2 \xrightarrow{\sim} R\underline{\Gamma}_Z(X) \xleftarrow{\sim} X$ (checked stalkwise: at $x \notin Z$ all stalks vanish; at $x \in Z_1$, $x \notin Z_2$, so $R\underline{\Gamma}_{Z_1}(X)_x \xrightarrow{\sim} X_x$ and $R\underline{\Gamma}_{Z_2}(X)_x = 0$), and $X_\alpha \in D^b(\operatorname{coh} S)$ since $X_\alpha|_{U_\alpha} \simeq X|_{U_\alpha}$ and $X_\alpha|_{S \setminus Z_\alpha} \simeq 0$. Since $\operatorname{Ext}^j_S(X_\alpha \otimes \omega_S^n, X_\alpha)$ is a direct summand of $\operatorname{Ext}^j_S(X \otimes \omega_S^n, X)$, each $X_\alpha$ satisfies `(9.1)`.

(2) Suppose $Z = \operatorname{Supp}(X)$ is a finite set of closed points (recall $d = \dim S \ge 1$). Since $S$ is projective, prime avoidance produces a Zariski open neighborhood $U \supseteq Z$ on which $\omega_S|_U \cong \mathcal{O}_U$, i.e., a rational section of $\omega_S$ giving $\omega_S \cong \mathcal{O}_S(D_+ - D_-)$ for effective Cartier divisors $D_+, D_-$ on $S$ satisfying $Z \cap (\operatorname{Supp}(D_+) \cup \operatorname{Supp}(D_-)) = \emptyset$. The inclusions $\mathcal{O}_S(-D_-) \hookrightarrow \mathcal{O}_S$ and $\mathcal{O}_S(-D_-) \hookrightarrow \mathcal{O}_S(D_+ - D_-)$ have cones supported on $D_-$ and $D_+$, which are disjoint from $\operatorname{Supp}(X)$. Tensoring with $X$ yields isomorphisms in $D^b(\operatorname{coh} S)$:
$$X \xleftarrow{\;\sim\;} X \otimes \mathcal{O}_S(-D_-) \xrightarrow{\;\sim\;} X \otimes \omega_S.$$
By Lemma 1.1(2) with $m = 1$, $\operatorname{End}_{D^b(S)}(X) \cong \operatorname{Hom}_{D^b(S)}(X, X \otimes \omega_S) = 0$, forcing $X = 0$. ∎

---

### Lemma 1.4 (Support-Ampleness Vanishing on Arbitrary Reduced Subschemes)
Let $X \neq 0$ in $D^b(\operatorname{coh} S)$, and let $Z = \operatorname{Supp}(X)$ be endowed with its reduced closed subscheme structure. If $\mathcal{L}$ is a line bundle on $S$ such that $\mathcal{L}|_Z$ is **ample** on $Z$, then $\mathbb{H}^{q_0}(S, R\mathcal{H}om_S(X, X) \otimes \mathcal{L}^k) \neq 0$ for all $k \gg 0$, where $q_0 = \min\{q \in \mathbb{Z} : \mathcal{H}^q(R\mathcal{H}om_S(X,X)) \neq 0\}$.

In particular, if $X \neq 0$ satisfies `(9.1)`, **neither $\omega_S|_Z$ nor $\omega_S^{-1}|_Z$ is ample on $Z = \operatorname{Supp}(X)$**.

*Proof.* Put $\mathcal{E} = R\mathcal{H}om_S(X, X)$. Since $X \neq 0$, $\mathbb{H}^0(S, \mathcal{E}) = \operatorname{End}_S(X) \neq 0$, so $\mathcal{E} \neq 0$ and $q_0$ is well-defined. Stalkwise, $\mathcal{E}_x \simeq R\operatorname{Hom}_{\mathcal{O}_{S,x}}(X_x, X_x) = 0$ for $x \notin Z$, so every cohomology sheaf $\mathcal{H}^q(\mathcal{E})$ has support contained in $Z$ and is therefore annihilated by $\mathcal{I}_Z^N$ for some $N \ge 1$.

For any coherent sheaf $\mathcal{G}$ on $S$ annihilated by $\mathcal{I}_Z^N$, each graded piece $\mathcal{I}_Z^r \mathcal{G} / \mathcal{I}_Z^{r+1} \mathcal{G}$ ($0 \le r < N$) is a coherent $\mathcal{O}_Z$-module. Since $\mathcal{L}|_Z$ is ample on $Z$, Serre vanishing on $Z$ and the long exact cohomology sequences of the $\mathcal{I}_Z$-adic filtration yield $H^p(S, \mathcal{G} \otimes \mathcal{L}^k) = 0$ for all $p > 0$ and $k \gg 0$. Applying this to the finitely many nonzero sheaves $\mathcal{H}^q(\mathcal{E})$, the hypercohomology spectral sequence $E_2^{p,q} = H^p(S, \mathcal{H}^q(\mathcal{E}) \otimes \mathcal{L}^k) \Rightarrow \mathbb{H}^{p+q}(S, \mathcal{E} \otimes \mathcal{L}^k)$ has $E_2^{p,q} = 0$ for all $p > 0$ when $k \gg 0$, hence collapses onto $p = 0$ and gives
$$\mathbb{H}^{q_0}(S, \mathcal{E} \otimes \mathcal{L}^k) \cong H^0\bigl(S, \mathcal{H}^{q_0}(\mathcal{E}) \otimes \mathcal{L}^k\bigr) \qquad (k \gg 0).$$
Put $\mathcal{F} = \mathcal{H}^{q_0}(\mathcal{E}) \neq 0$, and let $r \ge 0$ be maximal such that $\mathcal{F}_r := \mathcal{I}_Z^r \mathcal{F} \neq 0$. Then $\mathcal{I}_Z \cdot \mathcal{F}_r = 0$, so $\mathcal{F}_r$ is a nonzero coherent $\mathcal{O}_Z$-module. Since $\mathcal{L}|_Z$ is ample on $Z$, $\mathcal{F}_r \otimes \mathcal{L}^k$ is globally generated on $Z$ for $k \gg 0$, whence $H^0(Z, \mathcal{F}_r \otimes \mathcal{L}^k) \neq 0$. By left-exactness of $H^0(S, -)$ applied to $0 \to \mathcal{F}_r \otimes \mathcal{L}^k \to \mathcal{F} \otimes \mathcal{L}^k$, we obtain $H^0(S, \mathcal{F} \otimes \mathcal{L}^k) \neq 0$ for all $k \gg 0$.

The final assertion follows from Proposition 1.2(2) applied to $\mathcal{L} = \omega_S$ ($k \to +\infty$) and $\mathcal{L} = \omega_S^{-1}$ ($k \to -\infty$). ∎

---

### Theorem 1.5 (Pluricanonical / Pluri-anticanonical Base-Locus Confinement and Global Consequences)
Let $S$ be a smooth projective variety of dimension $d \ge 1$ over $k$, and let $X \in D^b(\operatorname{coh} S)$ satisfy `(9.1)`.
1. **(Annihilation by sections & stable base-locus confinement)** For every $m \in \mathbb{Z} \setminus \{0\}$ and every nonzero section $s \in H^0(S, \omega_S^m) \setminus \{0\}$ with effective Cartier divisor $D = \operatorname{div}(s) \overset{i}{\hookrightarrow} S$:
   - $\operatorname{id}_X \otimes s : X \to X \otimes \omega_S^m$ is zero in $D^b(\operatorname{coh} S)$, so $i_* \mathbf{L}i^* X \cong X \oplus (X \otimes \omega_S^{-m}[1])$ in $D^b(\operatorname{coh} S)$ and the ideal sheaf $\mathcal{I}_D$ annihilates $\mathcal{H}^p(X)$ for every $p \in \mathbb{Z}$;
   - $\operatorname{Supp}(X) \subseteq \operatorname{Bs}|\omega_S^m| := \bigcap_{0 \neq s \in H^0(S, \omega_S^m)} \operatorname{Supp}(\operatorname{div}(s))$.

   Consequently, writing $\mathbf{B}(\mathcal{L}) := \bigcap_{m \ge 1} \operatorname{Bs}|\mathcal{L}^m|$ for the stable base locus:
   - if $\kappa(S, \omega_S) \ge 0$ ($H^0(S, \omega_S^m) \neq 0$ for some $m \ge 1$), then $\operatorname{Supp}(X) \subseteq \mathbf{B}(\omega_S)$;
   - if $\kappa(S, \omega_S^{-1}) \ge 0$ ($H^0(S, \omega_S^{-m}) \neq 0$ for some $m \ge 1$), then $\operatorname{Supp}(X) \subseteq \mathbf{B}(\omega_S^{-1})$.
2. **(Global vanishing in arbitrary dimension $d \ge 1$)** No nonzero $X \in D^b(\operatorname{coh} S)$ satisfies `(9.1)` — and hence `ARC` holds for $T(B) = B \ltimes DB$ whenever $S$ admits a tilting object $\mathcal{T}$ with $B = \operatorname{End}_S(\mathcal{T})$ — in each of the following cases:
   - **(a) Smooth projective curves:** $d = 1$ (arbitrary genus $g \ge 0$).
   - **(b) Semi-ample canonical or anticanonical bundle:** $\omega_S^m$ is globally generated (basepoint-free) for some $m \in \mathbb{Z} \setminus \{0\}$ (including all Fano varieties, weak Fano varieties with semi-ample $-K_S$, varieties with torsion canonical bundle $\omega_S^m \cong \mathcal{O}_S$, minimal models satisfying abundance, and products $Y_1 \times \dots \times Y_r$ where all $\omega_{Y_i}$ are semi-ample or all $\omega_{Y_i}^{-1}$ are semi-ample).
   - **(c) Zero-dimensional base locus:** $\dim \operatorname{Bs}|\omega_S^m| \le 0$ (or $\dim \mathbf{B}(\omega_S^{\pm 1}) \le 0$) for some $m \in \mathbb{Z} \setminus \{0\}$ with $H^0(S, \omega_S^m) \neq 0$.
   - **(d) Base-locus sign separation:** there exists a closed subset $B_0 \subseteq S$ containing $\mathbf{B}(\omega_S)$ (with $\kappa(S, \omega_S) \ge 0$) or containing $\mathbf{B}(\omega_S^{-1})$ (with $\kappa(S, \omega_S^{-1}) \ge 0$) such that for every connected component $W$ of $B_0$ of dimension $\ge 1$, either $\omega_S|_W$ is ample or $\omega_S^{-1}|_W$ is ample.

*Proof.*
(1) By Lemma 1.1(2), $\operatorname{id}_X \otimes s \in \operatorname{Hom}_{D^b(S)}(X, X \otimes \omega_S^m) = 0$. Equivalently, $s \otimes \operatorname{id}_X : X \otimes \omega_S^{-m} \to X$ is zero in $D^b(\operatorname{coh} S)$. Tensoring the exact sequence $0 \to \omega_S^{-m} \xrightarrow{s} \mathcal{O}_S \to i_* \mathcal{O}_D \to 0$ with $X$ gives the exact triangle $X \otimes \omega_S^{-m} \xrightarrow{0} X \to i_* \mathbf{L}i^* X \xrightarrow{+1}$, which splits as $i_* \mathbf{L}i^* X \cong X \oplus (X \otimes \omega_S^{-m}[1])$. On cohomology sheaves, $\mathcal{H}^p(X) \otimes \omega_S^{-m} \xrightarrow{s} \mathcal{H}^p(X)$ is zero, so $\mathcal{I}_D = \operatorname{im}(s : \omega_S^{-m} \to \mathcal{O}_S)$ annihilates $\mathcal{H}^p(X)$ for every $p$, forcing $\operatorname{Supp}(X) \subseteq \operatorname{Supp}(D)$. Intersecting over all $0 \neq s \in H^0(S, \omega_S^m)$ and all $m \ge 1$ (or $m \le -1$) yields $\operatorname{Supp}(X) \subseteq \mathbf{B}(\omega_S^{\pm 1})$.

(2a) Let $S$ be a smooth projective curve of genus $g$. If $g = 0$, $\omega_S^{-1} \cong \mathcal{O}_{\mathbb{P}^1}(2)$ is ample (Lemma 1.4). If $g = 1$, $\omega_S \cong \mathcal{O}_S$ is globally generated ($m = 1$), covered by (2b). If $g \ge 2$, $\omega_S$ is ample (Lemma 1.4).

(2b) If $\omega_S^m$ is globally generated ($m \neq 0$), then $\operatorname{Bs}|\omega_S^m| = \emptyset$, so $\operatorname{Supp}(X) = \emptyset$ by (1) and $X = 0$.

(2c) By (1), $\dim \operatorname{Supp}(X) \le 0$, so $X = 0$ by Lemma 1.3(2).

(2d) By (1), $\operatorname{Supp}(X) \subseteq B_0$. Decomposing $B_0 = W_1 \sqcup \dots \sqcup W_r$ into connected components gives a decomposition $\operatorname{Supp}(X) = Z_1 \sqcup \dots \sqcup Z_r$ ($Z_\alpha = \operatorname{Supp}(X) \cap W_\alpha$), hence $X \cong \bigoplus_\alpha X_\alpha$ by Lemma 1.3(1) with each $X_\alpha$ satisfying `(9.1)`. If $\dim W_\alpha = 0$, $X_\alpha = 0$ by Lemma 1.3(2). If $\dim W_\alpha \ge 1$ and $X_\alpha \neq 0$, then $Z_\alpha \subseteq W_\alpha$ is a closed subscheme of $W_\alpha$, so ampleness of $\omega_S|_{W_\alpha}$ or $\omega_S^{-1}|_{W_\alpha}$ restricts to ampleness on $Z_\alpha$, contradicting Lemma 1.4. Thus $X = 0$. ∎

---

## 2. Hirzebruch–Riemann–Roch Law and Complete Surface Theorems ($d = 2$)

Now let $S$ be a smooth projective surface ($d = 2$) over $k$.

### Proposition 2.1 (Exact HRR Polynomial of $\mathcal{E} = R\mathcal{H}om_S(X, X)$ on Surfaces)
Let $S$ be a smooth projective surface, and let $X \in D^b(\operatorname{coh} S)$ have Chern character $\operatorname{ch}(X) = (r, D, s) \in A^0(S)_{\mathbb{Q}} \oplus A^1(S)_{\mathbb{Q}} \oplus A^2(S)_{\mathbb{Q}}$, where $r = \operatorname{rk}(X) \in \mathbb{Z}$, $D = c_1(X)$, and $s = \operatorname{ch}_2(X) = \frac{1}{2}D^2 - c_2(X)$. Put $\mathcal{E} = R\mathcal{H}om_S(X, X) \simeq X^\vee \otimes^{\mathbf{L}} X$. Then:
1. $\operatorname{det}(\mathcal{E}) \cong \mathcal{O}_S$, so $c_1(\mathcal{E}) = 0$, and
   $$\operatorname{ch}(\mathcal{E}) = \bigl(r^2, \; 0, \; 2rs - D^2\bigr).$$
2. For every $n \in \mathbb{Z}$, Hirzebruch–Riemann–Roch gives
   $$\chi(S, \mathcal{E} \otimes \omega_S^{-n}) = \frac{r^2 K_S^2}{2}(n^2 + n) + \bigl(r^2 \chi(\mathcal{O}_S) + 2r \operatorname{ch}_2(X) - c_1(X)^2\bigr).$$
3. If $X$ satisfies `(9.1)`, then $r^2 K_S^2 = 0$ and $r^2 \chi(\mathcal{O}_S) + 2r \operatorname{ch}_2(X) - c_1(X)^2 = 0$. In particular, **whenever $K_S^2 \neq 0$** (e.g. $S_n = \operatorname{Bl}_{p_1,\dots,p_n}(\mathbb{P}^2)$ for any $n \neq 9$),
   $$\operatorname{rk}(X) = 0 \qquad \text{and} \qquad c_1(X)^2 = 0.$$

*Proof.*
(1) Dualizing reverses odd Chern characters: $\operatorname{ch}(X^\vee) = (r, -D, s)$. By multiplicativity of $\operatorname{ch}$ on perfect complexes,
$$\operatorname{ch}(\mathcal{E}) = \operatorname{ch}(X^\vee) \cdot \operatorname{ch}(X) = (r, -D, s)(r, D, s) = (r^2, \; rD - rD, \; 2rs - D^2) = (r^2, \; 0, \; 2rs - D^2).$$
(2) On $S$, $\operatorname{ch}(\omega_S^{-n}) = (1, \; -n K_S, \; \frac{n^2}{2} K_S^2)$ and $\operatorname{td}(S) = (1, \; -\frac{1}{2} K_S, \; \chi(\mathcal{O}_S))$. Multiplying:
$$\operatorname{ch}(\mathcal{E}) \cdot \operatorname{ch}(\omega_S^{-n}) = \Bigl(r^2, \; -n r^2 K_S, \; \frac{n^2}{2} r^2 K_S^2 + 2rs - D^2\Bigr).$$
Taking the degree-$2$ part of $\operatorname{ch}(\mathcal{E}) \cdot \operatorname{ch}(\omega_S^{-n}) \cdot \operatorname{td}(S)$ yields
$$\chi(S, \mathcal{E} \otimes \omega_S^{-n}) = \frac{n^2}{2} r^2 K_S^2 + (2rs - D^2) + (-n r^2 K_S)\Bigl(-\frac{1}{2} K_S\Bigr) + r^2 \chi(\mathcal{O}_S),$$
which simplifies to the stated quadratic polynomial in $n$. (Its value at $n = -1$ equals its value at $n = 0$, matching Serre duality $\chi(S, \mathcal{E} \otimes \omega_S) = \chi(S, \mathcal{E}^\vee) = \chi(S, \mathcal{E})$.)

(3) By Proposition 1.2(3), this polynomial in $n$ vanishes identically for all $n \in \mathbb{Z}$, so both its leading coefficient $\frac{1}{2} r^2 K_S^2$ and its constant term $r^2 \chi(\mathcal{O}_S) + 2rs - D^2$ vanish. If $K_S^2 \neq 0$, then $r = 0$, and substituting $r = 0$ into the constant term gives $-c_1(X)^2 = 0$. ∎

> **Crucial subtlety on $c_1(X)^2 = 0$:** When $\operatorname{rk}(X) = 0$ and $\operatorname{Supp}(X) = \bigcup_{i=1}^t C_i$ is a $1$-dimensional subscheme, $c_1(X) = \sum_{i=1}^t m_i [C_i]$ has coefficients $m_i = \sum_{p \in \mathbb{Z}} (-1)^p \ell_{\mathcal{O}_{S,\eta_i}}(\mathcal{H}^p(X)_{\eta_i}) \in \mathbb{Z}$ given by **alternating** generic lengths at the generic points $\eta_i \in C_i$. Thus $m_i$ can vanish even when $C_i \subseteq \operatorname{Supp}(X)$ (for instance, on the cone of a morphism between two sheaves of equal generic multiplicity on $C_i$, as in Remark 9.6(2)). Consequently, negative definiteness of $(C_i \cdot C_j)$ forces $c_1(X) = 0$, **not** $X = 0$; genuine vanishing of $X$ must pass through amplitude/ampleness or base-locus arguments as in Lemma 1.4 and Lemma 2.2 below.

---

### Lemma 2.2 (Numerical Ampleness Criterion on Singular/Reducible Curve Supports)
Let $Z = \bigcup_{i=1}^t C_i \subset S$ be a reduced $1$-dimensional closed subscheme of a smooth projective surface $S$, with irreducible components $C_1, \dots, C_t$. For any line bundle $\mathcal{L}$ on $S$, if $\mathcal{L} \cdot C_i > 0$ for every $i = 1, \dots, t$, then $\mathcal{L}|_Z$ is **ample** on $Z$.

Consequently, if $X \neq 0$ in $D^b(\operatorname{coh} S)$ satisfies `(9.1)` and $Z_0 = \bigcup_{i=1}^t C_i$ is any connected component of $\operatorname{Supp}(X)$, then the intersection numbers $K_S \cdot C_1, \dots, K_S \cdot C_t$ **cannot all be strictly positive** and **cannot all be strictly negative**.

*Proof.* Let $\nu : \widetilde{Z} = \bigsqcup_{i=1}^t \widetilde{C}_i \to Z$ be the normalization of the reduced curve $Z$. On each smooth projective curve $\widetilde{C}_i$, $\deg_{\widetilde{C}_i}(\nu^*(\mathcal{L}|_Z)) = \mathcal{L} \cdot C_i > 0$, so $\nu^*(\mathcal{L}|_Z)$ is ample on $\widetilde{Z}$. For any coherent $\mathcal{O}_Z$-module $\mathcal{G}$, the canonical map $\mathcal{G} \to \nu_* \nu^* \mathcal{G}$ has $0$-dimensional kernel $\mathcal{K}$ and $0$-dimensional cokernel $\mathcal{Q}$. Twisting by $\mathcal{L}^n$ ($n \gg 0$), $H^{>0}(Z, \mathcal{K} \otimes \mathcal{L}^n) = H^{>0}(Z, \mathcal{Q} \otimes \mathcal{L}^n) = 0$ for dimension reasons, while $H^1(Z, (\nu_* \nu^* \mathcal{G}) \otimes \mathcal{L}^n) \cong H^1(\widetilde{Z}, \nu^* \mathcal{G} \otimes \nu^* \mathcal{L}^n) = 0$ for $n \gg 0$ by Serre vanishing on $\widetilde{Z}$ (since $\nu$ is finite). The exact sequences $0 \to \mathcal{K} \to \mathcal{G} \to \mathcal{I} \to 0$ and $0 \to \mathcal{I} \to \nu_* \nu^* \mathcal{G} \to \mathcal{Q} \to 0$ give $H^1(Z, \mathcal{G} \otimes \mathcal{L}^n) = 0$ (and $H^{\ge 2} = 0$ as $\dim Z = 1$) for all $n \gg 0$. By Serre's cohomological criterion of ampleness, $\mathcal{L}|_Z$ is ample on $Z$. The second statement follows from Lemma 1.3(1)–(2) and Lemma 1.4 applied to $\mathcal{L} = \omega_S$ and $\mathcal{L} = \omega_S^{-1}$. ∎

---

### Theorem 2.3 (Surface Classes Where No Witness Exists and `ARC` Holds for $T(B)$)
Let $S$ be a smooth projective surface over $k$. No nonzero $X \in D^b(\operatorname{coh} S)$ satisfies `(9.1)` — and hence `ARC` holds for $T(B) = B \ltimes DB$ whenever $S$ admits a tilting object $\mathcal{T}$ with $B = \operatorname{End}_S(\mathcal{T})$ — in each of the following cases:
1. **All Hirzebruch surfaces $\mathbb{F}_e = \mathbb{P}(\mathcal{O}_{\mathbb{P}^1} \oplus \mathcal{O}_{\mathbb{P}^1}(-e))$ for every integer $e \ge 0$.**
2. **All weak del Pezzo surfaces** (any smooth projective surface with $-K_S$ nef and big).
3. **All blowups $S_n = \operatorname{Bl}_{p_1,\dots,p_n}(\mathbb{P}^2)$ at $n \le 8$ distinct points $p_1, \dots, p_n \in \mathbb{P}^2$ in completely arbitrary position** (including collinear configurations, points on conics, and singular/reducible anticanonical linear systems; note $S_n$ always carries the explicit tilting bundle $\mathcal{O} \oplus \bigoplus_{i=1}^n \mathcal{O}(E_i) \oplus \mathcal{O}(H) \oplus \mathcal{O}(2H)$).
4. **All blowups $S_n = \operatorname{Bl}_{p_1,\dots,p_n}(\mathbb{P}^2)$ for $n \ge 10$ at $n$ distinct smooth points of any irreducible plane cubic $\overline{C} \subset \mathbb{P}^2$ (smooth, nodal, or cuspidal).**
5. **All minimal surfaces $S_{\min}$ of Kodaira dimension $\kappa(S_{\min}) \ge 0$, and all blowups $S = \operatorname{Bl}_{p_1,\dots,p_r}(S_{\min})$ at any $r \ge 0$ distinct points.**

*Proof.*
**(1) Hirzebruch surfaces $\mathbb{F}_e$ ($e \ge 0$).** Let $C_0$ be the section with $C_0^2 = -e$ and $f$ a fiber ($f^2 = 0, C_0 \cdot f = 1$). Then $-K_{\mathbb{F}_e} = 2 C_0 + (e + 2) f$.
- Both $\mathcal{O}(f)$ and $\mathcal{O}(C_0 + ef)$ are globally generated on $\mathbb{F}_e$ for every $e \ge 0$: indeed, $\pi : \mathbb{F}_e \to \mathbb{P}^1$ gives $|f|$ basepoint-free, and $\mathcal{O}_{\mathbb{F}_e}(1) = \mathcal{O}(C_0 + ef)$ is a quotient of $\pi^*(\mathcal{O}_{\mathbb{P}^1} \oplus \mathcal{O}_{\mathbb{P}^1}(e))$, which is globally generated since $e \ge 0$.
- For $e \in \{0, 1\}$, $-K_{\mathbb{F}_e}$ is ample; for $e = 2$, $-K_{\mathbb{F}_2} = 2(C_0 + 2f)$ is globally generated, so Theorem 1.5(2b) applies.
- For $e \ge 3$, write $-K_{\mathbb{F}_e} = C_0 + (C_0 + ef) + 2f$. Since $(C_0 + ef) + 2f$ is globally generated, multiplying its sections by the canonical section of $\mathcal{O}(C_0)$ shows $\operatorname{Bs}|{-K_{\mathbb{F}_e}}| \subseteq C_0$. On $C_0 \cong \mathbb{P}^1$,
  $$K_{\mathbb{F}_e} \cdot C_0 = -\bigl(2 C_0 + (e+2)f\bigr) \cdot C_0 = 2e - (e + 2) = e - 2 \ge 1 > 0,$$
  so $\omega_{\mathbb{F}_e}|_{C_0}$ is ample. Theorem 1.5(2d) (with $B_0 = C_0$) gives $X = 0$.

**(2) Weak del Pezzo surfaces.** On any smooth projective surface with $-K_S$ nef and big (over an algebraically closed field of any characteristic), $|{-m K_S}|$ is basepoint-free for $m \ge 3$ (Demazure 1980; Hidaka–Watanabe 1981, Theorem 4.3). Apply Theorem 1.5(2b).

**(3) Arbitrary $n \le 8$ distinct points $p_1, \dots, p_n \in \mathbb{P}^2$.** Let $\pi : S_n \to \mathbb{P}^2$ be the blowup, with hyperplane class $H$ and exceptional divisors $E_1, \dots, E_n$ ($E_i^2 = -1$, $K_{S_n} = -3H + \sum_{i=1}^n E_i$). Since $n \le 8$,
$$h^0(S_n, -K_{S_n}) = h^0\Bigl(S_n, 3H - \sum_{i=1}^n E_i\Bigr) \ge \binom{3+2}{2} - n = 10 - n \ge 2.$$
Write $|{-K_{S_n}}| = |M| + F$, where $F \ge 0$ is the fixed effective divisor (1-dimensional part of $\operatorname{Bs}|{-K_{S_n}}|$) and $|M|$ has no fixed curves ($\dim \operatorname{Bs}|M| \le 0$, $h^0(S_n, M) = h^0(S_n, -K_{S_n}) \ge 2$). Note $\pi_* M$ cannot be $0$ (otherwise $M = \sum b_i E_i \ge 0$ would have $h^0(S_n, M) = 1 < 2$), so $d_M := \deg(\pi_* M) \in \{1, 2, 3\}$ and $d_F := \deg(\pi_* F) = 3 - d_M \in \{0, 1, 2\}$. We analyze the three possibilities for $d_F$:

- **Case $d_F = 0$:** Every irreducible component of $F$ (if any) is an exceptional curve $E_i$, on which $K_{S_n} \cdot E_i = -1 < 0$. Here $\operatorname{Bs}|{-K_{S_n}}| = \operatorname{Supp}(F) \cup \operatorname{Bs}|M|$ with $\dim \operatorname{Bs}|M| \le 0$; on every connected 1-dimensional component of $\operatorname{Bs}|{-K_{S_n}}|$ (which is a single $E_i$, since $E_i \cdot E_j = 0$ for $i \neq j$), $\omega_{S_n}^{-1}|_{E_i}$ is ample. Theorem 1.5(2d) gives $X = 0$.

- **Case $d_F = 1$:** Here $\pi_* F = \overline{L}$ is a single line in $\mathbb{P}^2$. Let $k = |\{i : p_i \in \overline{L}\}|$ be the number of blown-up points on $\overline{L}$, and $\widetilde{L} = H - \sum_{p_i \in \overline{L}} E_i$ its strict transform. Since $\widetilde{L} \le F$, we have $M \le -K_{S_n} - \widetilde{L} = 2H - \sum_{p_j \notin \overline{L}} E_j$, and $|M|$ has no fixed curves ($d_F = 1$).
  - First, we claim **$k \ge 4$**: suppose toward a contradiction that $k \le 3$, and put $r := n - k$. No $4$ of the $r$ points outside $\overline{L}$ can be collinear (otherwise that line would also be fixed in $|2H - \sum_{p_j \notin \overline{L}} E_j|$, contradicting $d_F = 1$). If $r = 5$ (forcing $k = 3, n = 8$), $5$ points with no $4$ collinear impose $5$ independent conditions on plane conics, giving $h^0(2H - \sum_{p_j \notin \overline{L}} E_j) = 6 - 5 = 1 < 2 \le h^0(M)$, impossible. If $r \le 4$: pick a line $L'$ transverse to $\overline{L}$ passing through $\min(k, 2)$ of the points on $\overline{L}$, leaving at most $1$ point on $\overline{L}$ and $r \le 4$ points outside $\overline{L}$; because $r \le 4$ points outside $\overline{L}$ admit a conic avoiding two chosen general points of $\overline{L}$, there is a conic $Q'$ through these $\le 5$ points not containing $\overline{L}$. Thus $L' + Q' \in |3H - \sum_{i=1}^n E_i|$ does not contain $\overline{L}$, proving **$k \ge 4$** in all cases, and hence $r = n - k \le 8 - 4 = 4$.
  - Next, we claim **$F = \widetilde{L}$** (no $E_i$ lies in $\operatorname{Supp}(F)$): write $W = \{p_j : p_j \notin \overline{L}\}$ ($|W| = r \le 4$, not all $4$ collinear since $d_F = 1$). For any $p_j \in W$, partition $W$ into $\{p_j, q_1\}$ (possibly just $\{p_j\}$) and $W \setminus \{p_j, q_1\}$ ($\le 2$ points); a line $M_1$ through $\{p_j, q_1\}$ and a line $M_2$ through $W \setminus \{p_j, q_1\}$ avoiding $p_j$ give a conic $M_1 + M_2$ through $W$ smooth at $p_j$, so $E_j \not\le F$. For any $p_i \in \overline{L}$, the only way two lines covering $W$ must pass through $p_i$ is if $3$ points of $W$ lie on a single line $L''$ containing $p_i$; then $L''$ contains $3 + 1 = 4$ blown-up points, so by Bézout $L''$ is also a fixed component of $|{-K_{S_n}}|$, contradicting $d_F = 1$. Hence for every $p_i \in \overline{L}$ there is a conic $Q_i$ through $W$ avoiding $p_i$, so $\overline{L} + Q_i$ has multiplicity $1$ at $p_i$ and $E_i \not\le F$.
  - Therefore $F = \widetilde{L}$, and $K_{S_n} \cdot \widetilde{L} = -3 + k \ge 1 > 0$, so $\omega_{S_n}|_{\widetilde{L}}$ is ample and Theorem 1.5(2d) gives $X = 0$.

- **Case $d_F = 2$:** Here $d_M = 1$ and $h^0(S_n, M) \ge 2$. On $S_n$, a divisor $M$ of plane degree $1$ with $h^0(S_n, M) \ge 2$ must be either $M = H$ ($h^0 = 3$, basepoint-free) or $M = H - E_{i_0}$ for a single point $p_{i_0}$ ($h^0 = 2$, basepoint-free on $S_n$). Either $\pi_* F = \overline{Q}$ is an irreducible (hence smooth) conic, or $\pi_* F = \overline{L}_1 + \overline{L}_2$ is two distinct lines:
  - *Subcase $\pi_* F = \overline{Q}$ (smooth conic):* Since $-K_{S_n} - \widetilde{Q} = H - \sum_{p_j \notin \overline{Q}} E_j \ge M$, at most one point $p_{i_0}$ lies outside $\overline{Q}$, and $F = \widetilde{Q}$ (no $E_i \le F$, because if $p_i \in \overline{Q}$ had $E_i \le F$, then $M \le H - \sum_{p_j \notin \overline{Q}} E_j - E_i$, forcing all $n$ points to lie on $\overline{Q}$ and $M = H - E_i$, absurd since $-K_{S_n} = \widetilde{Q} + H$ then has $M = H$). Moreover, $k = |\{i : p_i \in \overline{Q}\}| \ge 7$ (if $k \le 6$, pick $4$ points on $\overline{Q}$ together with the $\le 1$ outside point to span a conic $Q' \neq \overline{Q}$, plus a line through the remaining $\le 2$ points on $\overline{Q}$, showing $\overline{Q}$ is not fixed). Thus $K_{S_n} \cdot \widetilde{Q} = -6 + k \ge 1 > 0$, $\omega_{S_n}|_{\widetilde{Q}}$ is ample, and $X = 0$.
  - *Subcase $\pi_* F = \overline{L}_1 + \overline{L}_2$ (two distinct lines):* Each $\overline{L}_\alpha$ is fixed only if $k_\alpha := |\{i : p_i \in \overline{L}_\alpha\}| \ge 4$ (if $k_1 \le 3$, take $\overline{L}_2$ plus a conic through the $k_1 \le 3$ points of $\overline{L}_1 \setminus \overline{L}_2$ and the $\le 1$ point outside $\overline{L}_1 \cup \overline{L}_2$ avoiding a fourth point of $\overline{L}_1$, so $\overline{L}_1$ is not fixed). Since $k_1 \ge 4$, $k_2 \ge 4$, and $n \le 8$:
    - If $\overline{L}_1 \cap \overline{L}_2 \notin \{p_1,\dots,p_n\}$, then $k_1 = k_2 = 4$, $n = 8$, all $8$ points lie on $\overline{L}_1 \sqcup \overline{L}_2$, $-K_{S_8} = \widetilde{L}_1 + \widetilde{L}_2 + H$, so $\operatorname{Bs}|{-K_{S_8}}| = \widetilde{L}_1 \sqcup \widetilde{L}_2$ (disjoint) with $K_{S_8} \cdot \widetilde{L}_1 = K_{S_8} \cdot \widetilde{L}_2 = +1 > 0$; Theorem 1.5(2d) gives $X = 0$.
    - **The critical intersection case $p_1 = \overline{L}_1 \cap \overline{L}_2$:** Relabel so $p_1 = \overline{L}_1 \cap \overline{L}_2$, with $a = k_1 - 1 \ge 3$ points on $\overline{L}_1 \setminus \{p_1\}$, $b = k_2 - 1 \ge 3$ points on $\overline{L}_2 \setminus \{p_1\}$, and $r \in \{0, 1\}$ points outside $\overline{L}_1 \cup \overline{L}_2$, where $1 + a + b + r = n \le 8$, so $a + b + r \le 7$. Here $\widetilde{L}_1 + \widetilde{L}_2 = 2H - 2E_1 - \sum_{i=2}^{n-r} E_i$, so $-K_{S_n} = \widetilde{L}_1 + \widetilde{L}_2 + E_1 + M$ (with $M = H$ if $r = 0$, $M = H - E_8$ if $r = 1$), and **$\operatorname{Bs}|{-K_{S_n}}| = \widetilde{L}_1 \cup E_1 \cup \widetilde{L}_2$ genuinely contains the $(-1)$-curve $E_1$**.
      Now intersect with $\operatorname{Bs}|{-2K_{S_n}}| = \operatorname{Bs}|6H - 2\sum_{i=1}^n E_i|$:
      - If $r = 0$, then $\{a, b\} \in \{\{3,3\}, \{3,4\}\}$. Note $\overline{L}_1 + \overline{L}_2$ has degree $2$ and already provides multiplicity $2$ at $p_1$ and multiplicity $1$ at every point of $(\overline{L}_1 \cup \overline{L}_2) \setminus \{p_1\}$. Pairing $3$ points of $\overline{L}_1 \setminus \{p_1\}$ bijectively with $3$ points of $L_2 \setminus \{p_1\}$ gives $3$ lines $M_1, M_2, M_3$ (none passing through $p_1 = \overline{L}_1 \cap \overline{L}_2$), and choosing a general line $M_4$ avoiding $p_1$ (and passing through the single remaining point when $a + b = 7$) yields $C_6 := \overline{L}_1 + \overline{L}_2 + M_1 + M_2 + M_3 + M_4$ of multiplicity exactly $2$ at $p_1$ and multiplicity $\ge 2$ at all $p_2, \dots, p_n$.
      - If $r = 1$, then $a = b = 3$ ($p_2, p_3, p_4 \in \overline{L}_1 \setminus \{p_1\}$, $p_5, p_6, p_7 \in \overline{L}_2 \setminus \{p_1\}$, and $p_8 \notin \overline{L}_1 \cup \overline{L}_2$). Take $M_1 = \overline{p_2 p_5}$, $M_2 = \overline{p_3 p_6}$, $M_3 = \overline{p_4 p_8}$, and $M_4 = \overline{p_7 p_8}$. None of $M_1, M_2, M_3, M_4$ passes through $p_1$ (since $p_8 \notin \overline{L}_1 \cup \overline{L}_2$), and $C_6 := \overline{L}_1 + \overline{L}_2 + M_1 + M_2 + M_3 + M_4$ has multiplicity $2$ at $p_1$ and multiplicity $2$ at $p_2,\dots,p_8$.
      In both cases, the corresponding effective divisor in $|{-2K_{S_n}}|$ **does not contain $E_1$** (and moving $M_4$ or the pairing shows no points of $E_1 \setminus (\widetilde{L}_1 \cup \widetilde{L}_2)$ remain in $\operatorname{Bs}|{-2K_{S_n}}|$). Therefore:
      $$\mathbf{B}(\omega_{S_n}^{-1}) \subseteq \operatorname{Bs}|{-K_{S_n}}| \cap \operatorname{Bs}|{-2K_{S_n}}| \subseteq (\widetilde{L}_1 \cup E_1 \cup \widetilde{L}_2) \setminus (E_1 \setminus (\widetilde{L}_1 \cup \widetilde{L}_2)) = \widetilde{L}_1 \sqcup \widetilde{L}_2.$$
      Since $\widetilde{L}_1 \cap \widetilde{L}_2 = \emptyset$ on $S_n$ (blowing up $p_1 = \overline{L}_1 \cap \overline{L}_2$ separated $\widetilde{L}_1$ and $\widetilde{L}_2$) and $K_{S_n} \cdot \widetilde{L}_\alpha = k_\alpha - 3 \ge 1 > 0$ ($\alpha = 1, 2$), $\omega_{S_n}$ is ample on both connected components $\widetilde{L}_1, \widetilde{L}_2$. Theorem 1.5(2d) gives $X = 0$.

**(4) $n \ge 10$ smooth points on an irreducible plane cubic $\overline{C}$.** Since $p_1, \dots, p_n \in \overline{C}_{\mathrm{sm}}$, the strict transform $C = 3H - \sum_{i=1}^n E_i \in |{-K_{S_n}}|$ is an irreducible curve (in fact $|{-K_{S_n}}| = \{C\}$ since $C \cdot (-K_{S_n}) = 9 - n \le -1 < 0$ and $C$ is irreducible). Thus $\operatorname{Bs}|{-K_{S_n}}| = C$. Now $K_{S_n} \cdot C = n - 9 \ge 1 > 0$, so by Lemma 2.2 $\omega_{S_n}|_C$ is ample on $C$ (regardless of whether $\overline{C}$ has a node or cusp away from $p_1,\dots,p_n$). Theorem 1.5(2d) gives $X = 0$.

**(5) Blowups of minimal surfaces with $\kappa(S_{\min}) \ge 0$.** Let $S_{\min}$ be a minimal smooth projective surface with $\kappa(S_{\min}) \ge 0$. By the abundance theorem for surfaces in all characteristics (Bombieri–Mumford for $\kappa = 0, 1$; Bombieri and Ekedahl 1988 for $\kappa = 2$), $\omega_{S_{\min}}$ is semi-ample: $|m K_{S_{\min}}|$ is basepoint-free for some $m \ge 1$. On $S = \operatorname{Bl}_{p_1,\dots,p_r}(S_{\min})$ ($r \ge 0$ distinct points, $\pi : S \to S_{\min}$), $K_S = \pi^* K_{S_{\min}} + \sum_{i=1}^r E_i$. Since $|m \pi^* K_{S_{\min}}|$ is basepoint-free, multiplying its sections by $m \sum_{i=1}^r E_i$ yields $\mathbf{B}(\omega_S) \subseteq \operatorname{Bs}|m K_S| = \bigsqcup_{i=1}^r E_i$. The exceptional curves $E_1, \dots, E_r$ are pairwise disjoint, and on each $E_i \cong \mathbb{P}^1$, $K_S \cdot E_i = -1 < 0$ so $\omega_S^{-1}|_{E_i} \cong \mathcal{O}_{\mathbb{P}^1}(1)$ is ample. Theorem 1.5(2d) gives $X = 0$. ∎

---

## 3. Sharp Diagnosis of Open 9.4 ($S_n$ for $n \ge 10$) and Remark 9.6(3)

Combining Sections 1 and 2 clarifies both what is ruled out in Remark 9.6(3) of [2026-12-06-165933](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) and why $S_{10} = \operatorname{Bl}_{p_1,\dots,p_{10}}(\mathbb{P}^2)$ (for $10$ points in general position) is the genuine geometric threshold for Open 9.4:

1. **Why ruling fibers with $(-3)$-curves and $(-1)$-curves do not suffice when $\kappa(S, -K_S) \ge 0$:**
   Remark 9.6(3) suggested testing a surface containing a fiber of a ruling composed of a $(-3)$-curve ($K \cdot C = +1$) together with $(-1)$-curves ($K \cdot E = -1$). The simplest rational surfaces with this exact curve configuration and an explicit tilting bundle are $S_n$ ($4 \le n \le 8$) where $4$ blown-up points lie on a line $\overline{L}_1$ ($\widetilde{L}_1^2 = -3$, $K \cdot \widetilde{L}_1 = +1$, meeting $E_1,\dots,E_4$ with $K \cdot E_i = -1$, and in the two-line configuration of Theorem 2.3(3) even inside $\operatorname{Bs}|{-K_{S_8}}|$). Theorem 2.3(3) proves that **no witness can exist on any such $S_n$ ($n \le 8$)**: even when $E_1 \subseteq \operatorname{Bs}|{-K_{S_8}}|$, pluri-anticanonical sections in $|{-2K_{S_8}}|$ peel $E_1$ off the stable base locus, leaving only positive-canonical components.

2. **Why $S_{10}$ (general position) simultaneously carries a tilting bundle, has $\kappa(S, \pm K_S) = -\infty$, and possesses mixed-sign connected curves:**
   Let $p_1, \dots, p_{10} \in \mathbb{P}^2$ be $10$ distinct points.
   - First, $S_{10}$ carries the full strong exceptional collection $\mathcal{O}, \mathcal{O}(E_1), \dots, \mathcal{O}(E_{10}), \mathcal{O}(H), \mathcal{O}(2H)$ ([2026-12-06-165933](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md), §9), so $B_{10}$ ($13$ simples, $\operatorname{gl.dim} B_{10} < \infty$) exists unconditionally.
   - Second, consider the divisor class $D_{13} := 13 H - 4 \sum_{i=1}^{10} E_i$ on $S_{10}$. Since $\dim H^0(\mathbb{P}^2, \mathcal{O}(13)) = \binom{15}{2} = 105$ and multiplicity $\ge 4$ at $10$ points imposes at most $10 \times \binom{5}{2} = 100$ linear conditions, **$h^0(S_{10}, D_{13}) \ge 5 > 0$ unconditionally**. Because
     $$K_{S_{10}} \cdot D_{13} = (-3)(13) + 10(4) = -39 + 40 = +1 > 0,$$
     every effective divisor in $|D_{13}|$ has at least one irreducible component $C_+$ satisfying $K_{S_{10}} \cdot C_+ > 0$. Writing $C_+ \sim d H - \sum_{i=1}^{10} m_i E_i$, $K_{S_{10}} \cdot C_+ = -3d + \sum_{i=1}^{10} m_i > 0$ forces $m_{i_0} \ge 1$ for some $i_0$, so $C_+ \cdot E_{i_0} = m_{i_0} \ge 1$. Thus **$C_+ \cup E_{i_0} \subset S_{10}$ is a connected curve on which $K_{S_{10}}$ takes both strict signs** ($K_{S_{10}} \cdot C_+ > 0$ and $K_{S_{10}} \cdot E_{i_0} = -1 < 0$).
   - Third, when $p_1, \dots, p_{10}$ are very general, $H^0(S_{10}, \omega_{S_{10}}^m) = 0$ for all $m \ge 1$ (since $K_{S_{10}} \cdot H = -3 < 0$ and $H$ is nef) and $H^0(S_{10}, \omega_{S_{10}}^{-m}) = 0$ for all $m \ge 1$ ($D_{13}$ is irreducible of self-intersection $D_{13}^2 = 169 - 160 = +9 > 0$, hence nef with $(-K_{S_{10}}) \cdot D_{13} = -1 < 0$, so $-K_{S_{10}}$ is not even pseudo-effective).

3. **Exact remaining profile of any witness $X \neq 0$ on $S_n$ ($n \ge 10$, very general):**
   By Lemma 1.3, Proposition 1.2, Proposition 2.1, Lemma 2.2, and Proposition 9.5 of [2026-12-06-165933](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md), any indecomposable $X \neq 0$ satisfying `(9.1)` on $S_n$ ($n \ge 10$, very general) must satisfy $a(X) \ge 1$, $\operatorname{Ext}^j_S(X, X) = 0$ for $j \notin \{-1, 0\}$, $\dim_k \operatorname{Ext}^{-1}_S(X, X) = \dim_k \operatorname{End}_S(X) \ge 1$, $\operatorname{rk}(X) = 0$, $c_1(X)^2 = 0$, and $Z = \operatorname{Supp}(X) = \bigcup_{i=1}^t C_i$ is a connected reduced curve carrying components of both signs $K_{S_n} \cdot C_+ > 0$ and $K_{S_n} \cdot C_- < 0$.

---

## Canonical implications

- Add a `proved/agent` claim to `threads/auslander-reiten-counterexample/CLAIMS.md` recording Two-Sided Serre Symmetry, Pluricanonical / Pluri-Anticanonical Stable Base-Locus Confinement ($\operatorname{Supp}(X) \subseteq \mathbf{B}(\omega_S^{\pm 1})$), the HRR surface constraint ($\operatorname{rk}(X) = 0, c_1(X)^2 = 0$ whenever $K_S^2 \neq 0$), and unconditional `ARC` for $T(B) = B \ltimes DB$ across all smooth projective curves, all semi-ample / $0$-dimensional base-locus / sign-separated base-locus varieties ($d \ge 1$), all Hirzebruch surfaces $\mathbb{F}_e$ ($e \ge 0$), all weak del Pezzo surfaces, all blowups $S_n = \operatorname{Bl}_{p_1,\dots,p_n}(\mathbb{P}^2)$ at $n \le 8$ distinct points in arbitrary position, all blowups $S_n$ ($n \ge 10$) at smooth points of any irreducible plane cubic, and all blowups of minimal surfaces with $\kappa \ge 0$.
