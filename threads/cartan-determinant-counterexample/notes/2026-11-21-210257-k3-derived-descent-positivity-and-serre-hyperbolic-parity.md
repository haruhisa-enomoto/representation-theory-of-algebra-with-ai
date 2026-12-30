# K3 derived-descent positivity, Serre hyperbolic parity, and 3-vertex Markov reflections

Date: 2026-11-21T21:02:57+09:00
Agent: antigravity
Status: proved/agent; not independently audited or owner-checked. The numerical probe in Section 3 is exploratory evidence over ℝ, not a full algebraic classification of the representation variety.

## 1. Positivity for all finite derived actions and real forms of complex K3 surfaces

Claim 213 establishes positivity of numerical Euler determinants for finite geometric actions on smooth projective complex varieties (through dimension five unconditionally, and in all dimensions under the numerical Hodge standard conjecture). On a smooth projective K3 surface $X$ over $\mathbb{C}$, the Euler form $\chi_X(v, w) = -\langle v, w \rangle_{\mathrm{Mukai}}$ on $K_0^{\mathrm{num}}(X) = \widetilde{H}_{\mathrm{alg}}(X, \mathbb{Z})$ has signature $(\rho(X), 2)$, so an abstract lattice involution reversing one negative axis and fixing the other gives $\det(\chi_X |_{K_0^\sigma}) < 0$. We show that no covariant derived autoequivalence group or real structure of $D^b(X)$ realizes such an involution.

**Theorem 1.** Let $X$ be a smooth projective complex K3 surface.
1. For any finite group $G$ acting by $\mathbb{C}$-linear covariant autoequivalences on $D^b(X)$, $\det(\chi_X |_{K_0^{\mathrm{num}}(X)^G}) > 0$.
2. For any $\mathbb{C}$-antilinear covariant involution $\tau$ on $D^b(X)$ (a real form of $D^b(X)$), $\det(\chi_X |_{K_0^{\mathrm{num}}(X)^\tau}) > 0$.

*Proof.* On the full Mukai lattice $\widetilde{H}(X, \mathbb{R})$ with Mukai pairing $\langle -, - \rangle = -\chi_X$, the positive $4$-plane $P_+(X)$ splits orthogonally as
$$P_+(X) = P_+^{\mathrm{tr}}(X) \oplus P_+^{\mathrm{alg}}(X),$$
where $P_+^{\mathrm{tr}}(X) = \operatorname{span}_{\mathbb{R}}(\operatorname{Re}\omega_X, \operatorname{Im}\omega_X) \subset (H^{2,0} \oplus H^{0,2})(X, \mathbb{R})$ and $P_+^{\mathrm{alg}}(X) \subset K_0^{\mathrm{num}}(X)_{\mathbb{R}}$ is a maximal negative-definite $2$-plane for $\chi_X$.

For (1), by the Huybrechts–Macrì–Stellari orientation theorem (Math. Ann. 342, 2009, Theorem 1.1), every $\mathbb{C}$-linear autoequivalence $\Phi \in \operatorname{Aut}(D^b(X))$ preserves the orientation of $P_+(X)$. Since $\Phi^*$ is $\mathbb{C}$-linear on $H^{2,0}(X) = \mathbb{C}\omega_X$, it acts on $P_+^{\mathrm{tr}}(X)$ by a rotation, hence preserves the orientation of $P_+^{\mathrm{tr}}(X)$. Therefore $\Phi^*$ preserves the orientation of $P_+^{\mathrm{alg}}(X)$. Because $G$ is finite and acts orthogonally on $(K_0^{\mathrm{num}}(X)_{\mathbb{R}}, \chi_X)$ of signature $(\rho, 2)$, averaging a positive-definite inner product yields a $G$-invariant orthogonal decomposition $K_0^{\mathrm{num}}(X)_{\mathbb{R}} = V_+ \oplus V_-$ with $\chi_X|_{V_+} > 0$ and $\chi_X|_{V_-} < 0$ ($\dim V_- = 2$). The space of maximal negative-definite $2$-planes in signature $(\rho, 2)$ is contractible, so orientation preservation on $P_+^{\mathrm{alg}}(X)$ transfers to orientation preservation on $V_-$. Thus $G$ acts on $V_- \cong \mathbb{R}^2$ through $\operatorname{SO}(2)$. Every finite subgroup of $\operatorname{SO}(2)$ has fixed subspace of dimension $0$ or $2$ (even), so $\chi_X|_{K_0^{\mathrm{num}}(X)_{\mathbb{R}}^G}$ has $0$ or $2$ negative eigenvalues, hence $\det(\chi_X|_{K_0^{\mathrm{num}}(X)^G}) > 0$.

For (2), let $\bar X$ be the complex-conjugate K3 surface. The canonical $\mathbb{C}$-antilinear equivalence $c: D^b(X) \xrightarrow{\sim} D^b(\bar X)$ sends $v(E) = (r, c_1, s)$ to $(r, c_1, s)$ on algebraic Mukai vectors (fixing an algebraic negative $2$-plane $\operatorname{span}(H, (1,0,-1))$ with orientation $+1$) and reverses orientation on $P_+^{\mathrm{tr}}$. Writing $\tau = \Phi \circ c$ with $\Phi: D^b(\bar X) \xrightarrow{\sim} D^b(X)$ $\mathbb{C}$-linear, HMS Theorem 1.1 applies to $\Phi$ between $\bar X$ and $X$, showing $\Phi^*$ preserves the orientation of the algebraic positive $2$-plane. Hence $\tau^*$ acts orientation-preservingly on $V_- \cong \mathbb{R}^2$ as an involution, so $\tau^*|_{V_-} = \pm I_2$ and $\dim V_-^\tau \in \{0, 2\}$, giving $\det(\chi_X|_{K_0^{\mathrm{num}}(X)^\tau}) > 0$. $\blacksquare$

## 2. Even-rank Serre hyperbolic parity

**Proposition 2.** Let $\mathcal{C}$ be a smooth proper dg category over a field $k$ whose numerical Grothendieck group $K_0^{\mathrm{num}}(\mathcal{C})$ is free of **even** rank $n$, with Euler matrix $C$ and Serre matrix $S = C^{-T} C$ (so $\chi(x, \mathbb{S} y) = \chi(y, x)$). If $\det(C^T - C) \neq 0$, then
$$\det(I_n - S) = \det(C)^{-1} \cdot \operatorname{Pf}(C^T - C)^2,$$
and therefore
$$\operatorname{sgn}\det(C) = (-1)^{h(S)},$$
where $h(S)$ is the number of real reciprocal eigenvalue pairs $\{\lambda, \lambda^{-1}\}$ of $S$ (counted with algebraic multiplicity) satisfying $\lambda > 1$. In particular, if $S$ has no real eigenvalues greater than $1$ (for instance, if $\mathcal{C}$ is fractional Calabi–Yau or $S$ is quasi-unipotent on $K_0^{\mathrm{num}}(\mathcal{C})$) and $\det(C^T - C) \neq 0$, then $\det(C) > 0$.

*Proof.* Factor $I_n - S = C^{-T}(C^T - C)$ and take determinants: since $C^T - C$ is skew-symmetric of even size $n$, $\det(C^T - C) = \operatorname{Pf}(C^T - C)^2 > 0$. Because $S^T = C S^{-1} C^{-1}$, the eigenvalues of $S$ occur in reciprocal pairs $\{\lambda, \lambda^{-1}\}$ (as well as complex conjugate pairs). Every complex conjugate pair on the unit circle contributes $|1 - e^{i\theta}|^2 > 0$; every complex quadruple $\{\lambda, \bar\lambda, \lambda^{-1}, \bar\lambda^{-1}\}$ contributes $|1 - \lambda|^2 |1 - \lambda^{-1}|^2 > 0$; every negative real pair $\{\lambda, \lambda^{-1}\}$ ($\lambda < 0$) contributes $(1 - \lambda)(1 - \lambda^{-1}) > 0$; and every positive real pair $\{\lambda, \lambda^{-1}\}$ ($\lambda > 1$) contributes $(1 - \lambda)(1 - \lambda^{-1}) = -(\sqrt{\lambda} - \lambda^{-1/2})^2 < 0$. (Since $\det(I_n - S) \neq 0$, $1$ is not an eigenvalue of $S$, and $\det(S) = +1$ ensures any $-1$ eigenvalues occur with even multiplicity.) Thus $\operatorname{sgn}\det(I_n - S) = (-1)^{h(S)}$, giving the result. $\blacksquare$

## 3. Three-vertex directed Markov reflections and probe on Claim 208's algebra

For a $3$-vertex directed algebra with Cartan matrix $C = \begin{pmatrix} 1 & a & d \\ 0 & 1 & b \\ 0 & 0 & 1 \end{pmatrix}$ ($a, b, d \in \mathbb{Z}_{\ge 0}$), the skew radical $\ker(C - C^T)$ is generated by $v = (b, -d, a)$, and direct expansion gives
$$\chi(v, v) = v^T C v = a^2 + b^2 + d^2 - a b d.$$
With $g = \gcd(a, b, d)$ and primitive generator $c = v / g$, an integral Euler isometry reflection $M_c$ negating $c$ and fixing $c^\perp$ exists precisely when $\chi(c, c) \in \{\pm 1, \pm 2\}$. For a negative-norm reflection (which produces $\det(\chi|_{V_+^{M_c}}) < 0$):
- $\chi(c, c) = -1$ has **no integer solutions with $g = 1$** (coprime $(a, b, d)$): modulo $4$, $a^2 + b^2 + d^2 - a b d$ can only be $0, 1, 2 \pmod 4$, never $3 \equiv -1 \pmod 4$. When $4 \mid g$ (with $a/g, b/g, d/g$ all odd), solutions do occur — for instance $(a, b, d) = (4, 4, 4)$ ($g = 4$, $c = (1, -1, 1)$), where $\chi(c, c) = 1 + 1 + 1 - 4 = -1$ and $M_c(x) = x + 2\chi(c, x) c$ is an integral reflection of order $2$ in $O(\chi)$ with $\det(C|_{V_+^{M_c}}) < 0$.
- $\chi(c, c) = -2$ occurs already for $g = 1$, e.g. $(a, b, d) = (3, 3, 5)$ and its mutation $(3, 3, 4)$.

For Claim 208's $14$-dimensional algebra $R$ with $(a, b, d) = (3, 3, 5)$ ($g = 1$, $c = (3, -5, 3)$, $\chi(c, c) = -2$), the reflection $M_c(x) = x + \chi(c, x) c$ sends each point module $T_i$ (class $(2, -2, 1)$, dim vector $(1, 1, 1)$) to class $(5, -7, 4)$, dim vector $(4, 5, 4)$. In 15 random numerical nonlinear-least-squares trials on the $64$ quadratic relation equations in $120$ variables for $\operatorname{rep}_R(4, 5, 4)$ over $\mathbb{R}$ (scratch script `.research-scratch/cartan-determinant-counterexample/2026-11-21-fresh-attack/probe_mc_454.py`), every converged solution satisfied $\dim \operatorname{Ext}^2_R(M, M) \ge 4$, with the generic brick solutions attaining $(\dim \operatorname{End}, \dim \operatorname{Ext}^1, \dim \operatorname{Ext}^2) = (1, 4, 4)$, matching the $5$-point-module deformation family obstruction of `2026-11-20-033249`.

## Canonical implications

- Extends the geometric K3 descent boundary to **all** finite covariant derived autoequivalence groups and all real forms of $D^b(X)$ (Theorem 1).
- Supplies the even-rank Serre hyperbolic parity formula (Proposition 2) and notes that for $3$-vertex directed Cartan matrices with $4 \mid \gcd(a,b,d)$ (such as $(4,4,4)$), $\chi(c, c) = -1$ integral reflections also occur alongside $\chi(c, c) = -2$.
