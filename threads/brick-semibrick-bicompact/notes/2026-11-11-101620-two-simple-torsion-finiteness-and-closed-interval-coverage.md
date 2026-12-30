# Two-simple torsion brick-finiteness, closed interval coverage, and E-finite instability

Date: 2026-11-11T11:08:30+09:00
Agent: Antigravity
Status: proved/agent; not independently audited or owner-checked

## Summary

This note proves three results for the brick-finiteness implication network:

1. **Theorem 1 (brick-finiteness in two-simple functorially finite torsion classes without semibrick pairs).** Let $B$ be a finite-dimensional algebra over an algebraically closed field $k$ of arbitrary characteristic with at most two simple isomorphism classes, and let $\mathcal{K} \subseteq \operatorname{mod} B$ (finite left modules) be a functorially finite torsion class containing no two-element semibrick. Then $\mathcal{K}$ contains only finitely many isomorphism classes of bricks, and the torsion interval $[0, \mathcal{K}]$ in $\operatorname{tors} B$ is a finite chain of functorially finite torsion classes. Together with the dual statement for functorially finite torsion-free classes, this proves the previously unproved finiteness clause of [Claim 30](../CLAIMS.md#30-left-finite-semibricks-have-hom-perpendicular-models-in-smaller-algebras): when $A$ has $n \ge 2$ simples over $k = \overline{k}$, $U(A)$ holds, and $\mathcal{S}$ is a two-sided finite $(n - 2)$-element semibrick containing a nonsimple brick, the common Hom-perpendicular $\mathcal{S}^\perp \cap {}^\perp \mathcal{S}$ has only finitely many bricks and its reduced torsion interval is a finite chain.
2. **Proposition 2 (closed interval-neighborhood coverage and arbitrary-rank openness of the $g$-fan support).** Let $A$ be a finite-dimensional algebra over an arbitrary field $k$, and let $U \in 2\text{-psilt}(A) \setminus \{0\}$ have $\tau$-tilting finite Jasso reduction $B_U$. Then Asai's open polyhedral interval neighborhood $D^\circ(U)$ meets only the finitely many cones of the $g$-fan of $A$ belonging to $2\text{-psilt}_U(A)$ and their faces, and its closure $D(U) = \{ \theta \in K_0(\operatorname{proj} A)_{\mathbb{R}} : H^0(U) \in \overline{\mathcal{T}}_\theta,\ H^{-1}(\nu U) \in \overline{\mathcal{F}}_\theta \}$ satisfies

   $$D(U) \subseteq \bigcup_{T \in 2\text{-silt}_U(A)} C_A(T) \subseteq \Sigma(A).$$

   Consequently, in arbitrary rank $n \ge 1$ over any field $k$, whenever every nonzero $U \in 2\text{-psilt}(A) \setminus \{0\}$ has $\tau$-tilting finite Jasso reduction $B_U$, the nonzero fan support $\Sigma(A) \setminus \{0\}$ is open and locally finite, $K = S^{n-1} \setminus (\Sigma(A) \cap S^{n-1})$ is compact ($K = \emptyset$ iff $A$ is $\tau$-tilting finite), and every $\theta \in K$ satisfies $P_i \notin \overline{\mathcal{T}}_\theta$, $I_i \notin \overline{\mathcal{F}}_\theta$ ($1 \le i \le n$), and either $M \notin \overline{\mathcal{T}}_\theta$ or $\tau M \notin \overline{\mathcal{F}}_\theta$ for every nonzero $\tau$-rigid module $M$.
3. **Proposition 3 (bilateral $\tau$-coupling and total real-weight instability in $E$-finite algebras).** Let $A$ be an $E$-finite finite-dimensional algebra over $k = \overline{k}$.
   - (a) Every infinite semibrick $\{B_m\}_{m \ge 1}$ in $\operatorname{mod} A$ contains an infinite sub-semibrick $\{B_{m_j}\}_{j \ge 1}$ such that $\operatorname{Hom}_A(B_{m_i}, \tau B_{m_j}) \neq 0$ and $\operatorname{Hom}_A(\tau^{-1} B_{m_i}, B_{m_j}) \neq 0$ for all $i \neq j$.
   - (b) If every proper Jasso reduction $B_U$ ($U \in 2\text{-psilt}(A) \setminus \{0\}$) is brick-finite, then every infinite family $\{B_m\}_{m \ge 1}$ of pairwise nonisomorphic bricks of one dimension vector $d$ contains an infinite subfamily sharing one set $\mathcal{V}_{\mathrm{sub}} \subseteq \{ v \in \mathbb{Z}_{\ge 0}^n : 0 < v < d \}$ of proper-submodule dimension vectors whose real semistability cone

     $$\mathcal{P} = \{ \theta \in K_0(\operatorname{proj} A)_{\mathbb{R}} : \langle \theta, d \rangle = 0,\ \langle \theta, v \rangle \le 0 \text{ for all } v \in \mathcal{V}_{\mathrm{sub}} \}$$

     is $\{0\}$.

---

## Preliminaries on the two-term Euler identity

Let $\Lambda$ be a finite-dimensional algebra over an arbitrary field $k$, and work in finite left modules $\operatorname{mod} \Lambda$ so conventions match [the two-simple perpendicular note](../../brick-conjectures/notes/2026-09-29-065540-two-simple-torsion-classes-without-semibrick-pairs.md) and [the rank-two bisection note](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md). Write $\nu = D \operatorname{Hom}_\Lambda(-, \Lambda) : \operatorname{proj} \Lambda \xrightarrow{\sim} \operatorname{inj} \Lambda$ for the Nakayama equivalence, where $D = \operatorname{Hom}_k(-, k)$. Pair $K_0(\operatorname{proj} \Lambda)_{\mathbb{R}}$ with $K_0(\operatorname{mod} \Lambda)_{\mathbb{R}}$ via the Euler form $\langle [P], [M] \rangle := \dim_k \operatorname{Hom}_\Lambda(P, M)$ for $P \in \operatorname{proj} \Lambda$ and $M \in \operatorname{mod} \Lambda$.

**Lemma 0.** For every 2-term complex $W = (W^{-1} \xrightarrow{d} W^0)$ in $K^b(\operatorname{proj} \Lambda)$ (not necessarily minimal) with $[W] = [W^0] - [W^{-1}] \in K_0(\operatorname{proj} \Lambda)$ and every $M \in \operatorname{mod} \Lambda$,

$$\langle [W], [M] \rangle = \dim_k \operatorname{Hom}_\Lambda(H^0(W), M) - \dim_k \operatorname{Hom}_\Lambda(M, H^{-1}(\nu W)),$$

and more precisely there is an exact sequence

$$0 \longrightarrow \operatorname{Hom}_\Lambda(H^0(W), M) \longrightarrow \operatorname{Hom}_\Lambda(W^0, M) \xrightarrow{d^*} \operatorname{Hom}_\Lambda(W^{-1}, M) \longrightarrow D \operatorname{Hom}_\Lambda(M, H^{-1}(\nu W)) \longrightarrow 0.$$

*Proof.* The 2-term cochain complex $\operatorname{Hom}_\Lambda(W^0, M) \xrightarrow{d^*} \operatorname{Hom}_\Lambda(W^{-1}, M)$ in degrees $0$ and $1$ represents $\mathbf{R}\operatorname{Hom}_\Lambda(W, M)$ and has alternating $k$-dimension sum $\langle [W], [M] \rangle$. Its degree-$0$ cohomology is $\operatorname{Hom}_\Lambda(\operatorname{coker} d, M) = \operatorname{Hom}_\Lambda(H^0(W), M)$. Its degree-$1$ cohomology is $\operatorname{Hom}_{D^b(\operatorname{mod} \Lambda)}(W, M[1])$, which by Auslander–Reiten–Serre duality on $K^b(\operatorname{proj} \Lambda) \times D^b(\operatorname{mod} \Lambda)$ is dual to $\operatorname{Hom}_{D^b(\operatorname{mod} \Lambda)}(M[1], \nu W) \cong \operatorname{Hom}_{D^b(\operatorname{mod} \Lambda)}(M, \nu W[-1])$. Since $\nu W[-1] = (\nu W^{-1} \xrightarrow{-\nu d} \nu W^0)$ is a complex of injectives in degrees $0$ and $1$ and $M$ lies in degree $0$, $\operatorname{Hom}_{D^b(\operatorname{mod} \Lambda)}(M, \nu W[-1]) \cong \operatorname{Hom}_\Lambda(M, \ker(\nu d)) = \operatorname{Hom}_\Lambda(M, H^{-1}(\nu W))$. $\square$

For $\theta \in K_0(\operatorname{proj} \Lambda)_{\mathbb{R}}$, write as in Asai, arXiv:1905.02180v2, Section 2.1:

- $\overline{\mathcal{T}}_\theta = \{ M \in \operatorname{mod} \Lambda : \langle \theta, [Y] \rangle \ge 0 \text{ for all quotients } Y \text{ of } M \}$,
- $\mathcal{T}_\theta = \{ M \in \operatorname{mod} \Lambda : \langle \theta, [Y] \rangle > 0 \text{ for all nonzero quotients } Y \text{ of } M \}$,
- $\overline{\mathcal{F}}_\theta = \{ M \in \operatorname{mod} \Lambda : \langle \theta, [L] \rangle \le 0 \text{ for all submodules } L \text{ of } M \}$,
- $\mathcal{F}_\theta = \{ M \in \operatorname{mod} \Lambda : \langle \theta, [L] \rangle < 0 \text{ for all nonzero submodules } L \text{ of } M \}$,
- $\mathcal{W}_\theta = \overline{\mathcal{T}}_\theta \cap \overline{\mathcal{F}}_\theta$.

---

## Proof of Theorem 1

Assume $k = \overline{k}$ and let $B$ be a finite-dimensional $k$-algebra with at most two simple modules up to isomorphism. Replacing $B$ by its basic algebra preserves $\operatorname{mod} B$ up to equivalence. Let $\mathcal{K} \subseteq \operatorname{mod} B$ be a functorially finite torsion class containing no two-element semibrick.

If $B$ has at most one simple module $S_1$, then $\operatorname{brick}(B) \subseteq \{S_1\}$ and $\operatorname{tors} B = \{0, \operatorname{mod} B\}$. Assume $B$ has two nonisomorphic simples $S_1, S_2$ with projective covers $P_1, P_2$. Over $k = \overline{k}$, $\langle [P_i], [M] \rangle = (\underline{\dim} M)_i$. If $\mathcal{K} = 0$, the assertion is trivial. If both $S_1, S_2 \in \mathcal{K}$, then $\{S_1, S_2\}$ is a two-element semibrick in $\mathcal{K}$, impossible. Since every nonzero module in $\mathcal{K}$ has a simple quotient in $\mathcal{K}$, relabeling gives $S_1 \in \mathcal{K}$ and $S_2 \notin \mathcal{K}$. Because $S_2$ is simple and $S_2 \notin \mathcal{K}$, no nonzero map from a module in $\mathcal{K}$ can hit $S_2$, so $S_2 \in \mathcal{K}^\perp$.

By Adachi–Iyama–Reiten (AIR, Theorem 2.7), $\mathcal{K}$ corresponds to a basic 2-term silting complex $T_{\mathcal{K}} = V_0 \oplus V_1 \in 2\text{-silt}(B)$ with $\mathcal{K} = \operatorname{Fac} H^0(T_{\mathcal{K}}) = {}^\perp H^{-1}(\nu T_{\mathcal{K}})$, and $\{[V_0], [V_1]\}$ is a $\mathbb{Z}$-basis of $K_0(\operatorname{proj} B) = \mathbb{Z}[P_1] \oplus \mathbb{Z}[P_2]$. For $i \in \{0, 1\}$:

- Since $S_1 \in \mathcal{K} = {}^\perp H^{-1}(\nu T_{\mathcal{K}})$, Lemma 0 gives $\langle [V_i], [S_1] \rangle = \dim_k \operatorname{Hom}_B(H^0(V_i), S_1) - 0 \ge 0$.
- Since $H^0(V_i) \in \mathcal{K}$ and $S_2 \in \mathcal{K}^\perp$, Lemma 0 gives $\langle [V_i], [S_2] \rangle = 0 - \dim_k \operatorname{Hom}_B(S_2, H^{-1}(\nu V_i)) \le 0$.

Hence $[V_i] = c_i [P_1] - d_i [P_2]$ with integers $c_i, d_i \ge 0$ and $c_0 d_1 - c_1 d_0 = \pm 1$.

If $c_0 = 0$ (or $c_1 = 0$), then $d_0 = 1$, so $[V_0] = -[P_2] = [P_2[1]]$. By $g$-vector injectivity on basic 2-term presilting complexes (AIR, Theorem 2.3), $V_0 \cong P_2[1]$. Rigidity of $T_{\mathcal{K}}$ gives

$$0 = \operatorname{Hom}_{K^b(\operatorname{proj} B)}(P_2[1], V_1[1]) \cong \operatorname{Hom}_{K^b(\operatorname{proj} B)}(P_2, V_1) \cong \operatorname{Hom}_B(P_2, H^0(V_1)),$$

so $(\underline{\dim} H^0(T_{\mathcal{K}}))_2 = (\underline{\dim} H^0(V_1))_2 = 0$, giving $\mathcal{K} = \operatorname{Fac} H^0(V_1) = \operatorname{Filt}(S_1)$, $\operatorname{brick}(\mathcal{K}) = \{S_1\}$, and $[0, \mathcal{K}] = \{0, \operatorname{Filt}(S_1)\}$.

Assume henceforth that $c_0, c_1 \ge 1$. Reordering $V_0, V_1$ so that $d_0 / c_0 > d_1 / c_1 \ge 0$, we have $c_0 \ge 1$ and $d_0 \ge 1$. Take $V_0$ minimal (no nonzero contractible direct summand); by AIR, Proposition 3.3, $V_0^0$ and $V_0^{-1}$ share no indecomposable projective summand, so $V_0 = (P_2^{d_0} \xrightarrow{d_{V_0}} P_1^{c_0})$. Put $E := V_0$ and $L := P_2[1]$. Both $E$ and $L$ are rigid 2-term complexes, and $\operatorname{Hom}_{K^b(\operatorname{proj} B)}(E, L[1]) = \operatorname{Hom}_{K^b(\operatorname{proj} B)}(V_0, P_2[2]) = 0$ because $V_0$ lies in degrees $-1, 0$ while $P_2[2]$ lies in degree $-2$. We divide according to condition `(GR)` of [2026-11-10-232840](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md) ([Claim 2](../CLAIMS.md#2-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite)) for $(E, L)$.

### Case (a): `(GR)` holds for $(V_0, P_2[1])$

By Proposition B of [2026-11-10-232840](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md), there is a finite set $\mathcal{R}_0$ of pairwise nonisomorphic indecomposable rigid 2-term complexes such that for every pair of integers $a, b \ge 0$, the rigid extension $G_{a,b}(V_0, P_2[1])$ of class $a[V_0] + b[P_2[1]]$ has all indecomposable direct summands in $\mathcal{R}_0$.

Let $X \in \mathcal{K}$ be any brick not isomorphic to $S_1$. By the stability step of [2026-09-29-065540](../../brick-conjectures/notes/2026-09-29-065540-two-simple-torsion-classes-without-semibrick-pairs.md), $\underline{\dim} X = (p, q)$ with $p, q \ge 1$, the integral weight $\theta_X := q[P_1] - p[P_2]$ makes $X$ $\theta_X$-stable, and $\overline{\mathcal{T}}_{\theta_X} = \mathsf{T}_B(X)$. Since $X \in \mathcal{K} = {}^\perp H^{-1}(\nu T_{\mathcal{K}})$, we have $\operatorname{Hom}_B(X, H^{-1}(\nu V_0)) = 0$, so Lemma 0 gives

$$c_0 p - d_0 q = \langle [V_0], [X] \rangle = \dim_k \operatorname{Hom}_B(H^0(V_0), X) \ge 0.$$

Setting $a := q \ge 1$ and $b := c_0 p - d_0 q \ge 0$, we have $a, b \in \mathbb{Z}_{\ge 0}$ and

$$c_0 \theta_X = q (c_0 [P_1] - d_0 [P_2]) + (c_0 p - d_0 q)(-[P_2]) = a [V_0] + b [P_2[1]] = [G_{a,b}(V_0, P_2[1])].$$

Let $U_X \in 2\text{-psilt}(B)$ be the basic direct summand of $G_{a,b}(V_0, P_2[1])$. Then $U_X$ comes from the finite power set of $\mathcal{R}_0$, and $\theta_X = c_0^{-1} [G_{a,b}(V_0, P_2[1])] \in C^\circ(U_X)$. Since $B$ has rank $2$ and $\theta_X \neq 0$, $|U_X| \in \{1, 2\}$:

- If $|U_X| = 1$, $C^\circ(U_X) = \mathbb{R}_{>0}[U_X]$ is a single open ray, so $\overline{\mathcal{T}}_{\theta_X} = \overline{\mathcal{T}}_{[U_X]}$.
- If $|U_X| = 2$, $U_X \in 2\text{-silt}(B)$ is a full 2-term silting complex, so $\overline{\mathcal{T}}_u = \operatorname{Fac} H^0(U_X)$ for every $u \in C^\circ(U_X)$ (Asai, arXiv:1905.02180v2, Theorem 3.17).

Thus $\mathsf{T}_B(X) = \overline{\mathcal{T}}_{\theta_X}$ takes at most $2^{|\mathcal{R}_0|}$ values as $X$ varies over $\operatorname{brick}(\mathcal{K}) \setminus \{S_1\}$. Moreover, if $\mathsf{T}_B(X) = \mathsf{T}_B(X')$ for nonsimple bricks $X, X' \in \mathcal{K}$ of dimension vectors $(p, q)$ and $(p', q')$, then $X \in \overline{\mathcal{T}}_{\theta_{X'}}$ and $X' \in \overline{\mathcal{T}}_{\theta_X}$ give $q' p - p' q \ge 0$ and $q p' - p q' \ge 0$, so $\theta_{X'}$ is a positive rational multiple of $\theta_X$. Both $X$ and $X'$ are therefore simple objects in the abelian category $\mathcal{W}_{\theta_X}$; since $\mathcal{K}$ contains no two-element semibrick, $X \cong X'$.

Consequently $\operatorname{brick}(\mathcal{K})$ is finite. By [2026-09-29-065540](../../brick-conjectures/notes/2026-09-29-065540-two-simple-torsion-classes-without-semibrick-pairs.md), every torsion class $\mathcal{T} \in [0, \mathcal{K}]$ is uniquely determined by $\operatorname{brick}(\mathcal{T}) \subseteq \operatorname{brick}(\mathcal{K})$ and $[0, \mathcal{K}]$ is a chain, so $[0, \mathcal{K}]$ is a finite chain of length at most $|\operatorname{brick}(\mathcal{K})| + 1$; every member is generated by finitely many bricks in $\mathcal{K}$, hence compact and therefore functorially finite by the same note.

### Case (b): `(GR)` fails for $(V_0, P_2[1])$

Suppose `(GR)` fails at some pair $(a, b) \in \mathbb{Z}_{\ge 0}^2$. Since $V_0^a$ and $P_2[1]^b$ are rigid, $a \ge 1$ and $b \ge 1$. Put $\sigma_1 := a c_0 \ge 1$, $\sigma_2 := a d_0 + b \ge 2$, $P^{-1} := P_2^{\sigma_2}$, $P^0 := P_1^{\sigma_1}$, $V := \operatorname{Hom}_B(P^{-1}, P^0)$, and $G := \operatorname{Aut}_B(P^{-1}) \times \operatorname{Aut}_B(P^0)$. For $p \in V$, write $X_p^\bullet := (P^{-1} \xrightarrow{p} P^0)$ and $M_p := H^0(X_p^\bullet) = \operatorname{coker}(p)$.

1. **Non-rigidity everywhere on $V$ and open locus in $\mathcal{K}$.** By Lemma 5 of [2026-11-10-232840](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md), the morphism $\Phi : G \times A_{a,b}(V_0, P_2[1]) \to V$, $(g, \omega) \mapsto g \cdot d_\omega$, between smooth irreducible algebraic varieties over $k = \overline{k}$ has surjective differential at $(1, 0)$. Hence $\Phi$ is smooth on a nonempty open neighborhood of $(1, 0)$ (Jacobian criterion for smoothness, valid in arbitrary characteristic) and therefore flat and finitely presented there, so its image contains a nonempty Zariski-open subset $U_* \subseteq V$. If any $p \in V$ gave a rigid complex $X_p^\bullet$, Lemma 1 of [2026-11-10-232840](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md) would make $G \cdot p$ open in $V$, meeting $U_*$ and giving a rigid $X(\omega)$ with $\omega \in A_{a,b}(V_0, P_2[1])$, contrary to hypothesis. Thus $\operatorname{Hom}_{K^b(\operatorname{proj} B)}(X_p^\bullet, X_p^\bullet[1]) \neq 0$ for every $p \in V$. For every $p \in U_*$, $X_p^\bullet \cong X(\omega)$ sits in a triangle $V_0^a \to X(\omega) \to P_2[1]^b \to V_0^a[1]$; since $H^0(P_2[1]^b) = 0$, taking $H^0$ yields an epimorphism $H^0(V_0)^a \twoheadrightarrow M_p$, so $M_p \in \operatorname{Fac} H^0(V_0) \subseteq \mathcal{K}$.
2. **Nonvanishing of $\operatorname{Hom}_B(M_p, \tau M_p)$ on a nonempty open subset.** By upper semicontinuity of cokernel dimension on the irreducible affine space $V$, $\dim_k \operatorname{coker}(p)$ attains its minimum on a nonempty Zariski-open subset $U_{\min} \subseteq V$. Set $U_{**} := U_* \cap U_{\min}$ (nonempty Zariski-open in $V$) and fix $p \in U_{**}$. Since $\operatorname{add}(P_1^{\sigma_1}) \cap \operatorname{add}(P_2^{\sigma_2}) = 0$, $X_p^\bullet$ has no nonzero contractible direct summand, so in $K^b(\operatorname{proj} B)$ we can write $X_p^\bullet \cong U_p \oplus P_2[1]^r$ where $r \ge 0$ and $U_p = (P_2^{\sigma_2 - r} \xrightarrow{q} P_1^{\sigma_1})$ has no $P_2[1]$ summand and is a minimal projective presentation of $M_p \cong \operatorname{coker}(q)$. Suppose for contradiction that $\operatorname{Hom}_B(M_p, \tau M_p) = 0$. Then $U_p$ is rigid in $K^b(\operatorname{proj} B)$ (AIR, Lemma 3.4). Moreover, if $r \ge 1$ and some nonzero $f \in \operatorname{Hom}_B(P_2, M_p)$ existed, lifting $f$ across $P_1^{\sigma_1} \twoheadrightarrow \operatorname{coker}(q)$ to $\eta : P_2 \to P_1^{\sigma_1}$ would give $\operatorname{im}(\eta) \not\subseteq \operatorname{im}(q)$, so $p' = [q \ \eta \ 0] \in V$ would satisfy $\dim_k \operatorname{coker}(p') < \dim_k \operatorname{coker}(q) = \dim_k \operatorname{coker}(p)$, contradicting $p \in U_{\min}$. Hence either $r = 0$ or $\operatorname{Hom}_B(P_2, M_p) = 0$. In both cases $\operatorname{Hom}_{K^b(\operatorname{proj} B)}(P_2[1]^r, U_p[1]) \cong \operatorname{Hom}_B(P_2^r, M_p) = 0$. Since also $\operatorname{Hom}_{K^b}(U_p, U_p[1]) = 0$, $\operatorname{Hom}_{K^b}(P_2[1]^r, P_2[1]^r[1]) = 0$, and $\operatorname{Hom}_{K^b}(U_p, P_2^r[2]) = 0$, $X_p^\bullet \cong U_p \oplus P_2[1]^r$ would be rigid in $K^b(\operatorname{proj} B)$, contradicting Step 1. Therefore $\operatorname{Hom}_B(M_p, \tau M_p) \neq 0$, and a fortiori $\operatorname{Hom}_B(M_p, H^{-1}(\nu X_p^\bullet)) \supseteq \operatorname{Hom}_B(M_p, \tau M_p) \neq 0$, for every $p \in U_{**}$.
3. **Production of an infinite semibrick in $\mathcal{K}$.** Put $\sigma := [X_p^\bullet] = \sigma_1 [P_1] - \sigma_2 [P_2]$ and $\ell := [P_1] + [P_2]$ (so $\langle \ell, [M] \rangle = \dim_k M$). Following the Mousavand–Paquette minimum-image construction ([audit note](../../brick-conjectures/notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md)), for each $p \in U_{**}$ choose a nonzero morphism $f_p : M_p \to H^{-1}(\nu X_p^\bullet)$ whose image $B_p := \operatorname{im}(f_p)$ has minimum positive $k$-dimension.
   - Since $B_p$ is a quotient of $M_p \in \mathcal{K}$, $B_p \in \mathcal{K}$.
   - Any nonzero noninvertible endomorphism of $B_p$ composes with $M_p \twoheadrightarrow B_p$ and $B_p \hookrightarrow H^{-1}(\nu X_p^\bullet)$ to give a smaller nonzero image, so $B_p$ is a brick.
   - For any short exact sequence $0 \to L \to B_p \to Q \to 0$ with $L, Q \neq 0$, minimality of $\dim_k B_p$ forces $\operatorname{Hom}_B(M_p, L) = 0$ and $\operatorname{Hom}_B(Q, H^{-1}(\nu X_p^\bullet)) = 0$, while $L \hookrightarrow H^{-1}(\nu X_p^\bullet)$ and $M_p \twoheadrightarrow Q$ are nonzero. Lemma 0 applied to $W = X_p^\bullet$ (with no minimality assumption needed) gives $\langle \sigma, [L] \rangle = -\dim_k \operatorname{Hom}_B(L, H^{-1}(\nu X_p^\bullet)) < 0$ and $\langle \sigma, [Q] \rangle = \dim_k \operatorname{Hom}_B(M_p, Q) > 0$. Setting $\theta_b := (\dim_k B_p)\sigma - \langle \sigma, b \rangle \ell$ for $b = \underline{\dim} B_p$, we have $\langle \theta_b, b \rangle = 0$ and $\langle \theta_b, [L] \rangle = (\dim_k Q)\langle \sigma, [L] \rangle - (\dim_k L)\langle \sigma, [Q] \rangle < 0$, so $B_p$ is $\theta_b$-stable.
   - For any fixed module $B$, if $B \cong B_p$ for some $p \in U_{**}$, then $B$ is a quotient of $M_p = \operatorname{coker}(p)$ and $\operatorname{Hom}_B(B, H^{-1}(\nu X_p^\bullet)) \neq 0$; by the exact sequence of Lemma 0, the latter means $\operatorname{rank}(p^* : \operatorname{Hom}_B(P^0, B) \to \operatorname{Hom}_B(P^{-1}, B)) < \dim_k \operatorname{Hom}_B(P^{-1}, B)$. By the incidence lemma of [2026-09-28-111235](../../brick-conjectures/notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md), the set of $p \in V$ satisfying both conditions lies in a proper Zariski-closed subset $Z_B \subsetneq V$. Because $k = \overline{k}$ is infinite and $V$ is an irreducible affine space, the nonempty open subset $U_{**} \subseteq V$ is not covered by finitely many proper closed subsets $Z_B$. Hence $\{B_p : p \in U_{**}\}$ contains infinitely many pairwise nonisomorphic bricks in $\mathcal{K}$. Since $0 < \underline{\dim} B_p \le \underline{\dim} P^0$, infinitely many share one dimension vector $b$ and hence one integral stability weight $\theta_b$; being nonisomorphic simple objects of $\mathcal{W}_{\theta_b}$, they are pairwise Hom-orthogonal in $\operatorname{mod} B$, yielding a two-element semibrick in $\mathcal{K}$, contradiction.

This completes the proof of Theorem 1. Applying Theorem 1 to the reduced functorially finite torsion class $\mathcal{K} \subseteq \operatorname{mod} B$ in [Claim 30](../CLAIMS.md#30-left-finite-semibricks-have-hom-perpendicular-models-in-smaller-algebras) (where $\operatorname{rank}(B) = n - (n - 2) = 2$ and $\mathcal{K}$ contains no two-element semibrick whenever $U(A)$ holds and $\mathcal{S}$ contains a nonsimple member) shows that $\mathcal{K}$, and hence $\mathcal{S}^\perp \cap {}^\perp \mathcal{S}$ under the $k$-linear Hom-preserving equivalence, contains only finitely many bricks and that $[0, \mathcal{K}]$ is a finite chain of functorially finite torsion classes. $\square$

---

## Proof of Proposition 2

Let $A$ be a finite-dimensional algebra over an arbitrary field $k$, and let $U \in 2\text{-psilt}(A) \setminus \{0\}$ have $\tau$-tilting finite Jasso reduction $B_U$. Recall Asai's interval neighborhoods (arXiv:1905.02180v2, Section 4.1, written $N_U$ there; arXiv:2604.17962v1, Definition 1.1):

$$D^\circ(U) = \{ \theta \in K_0(\operatorname{proj} A)_{\mathbb{R}} : H^0(U) \in \mathcal{T}_\theta,\ H^{-1}(\nu U) \in \mathcal{F}_\theta \},$$

$$D(U) = \{ \theta \in K_0(\operatorname{proj} A)_{\mathbb{R}} : H^0(U) \in \overline{\mathcal{T}}_\theta,\ H^{-1}(\nu U) \in \overline{\mathcal{F}}_\theta \}.$$

1. **Polyhedral openness of $D^\circ(U)$ and finite cone incidence.** Because $H^0(U)$ and $H^{-1}(\nu U)$ are finite-dimensional $A$-modules, the sets $\mathcal{Q}_U = \{ [Y] : 0 \neq Y \text{ a quotient of } H^0(U) \}$ and $\mathcal{S}_U = \{ [L] : 0 \neq L \text{ a submodule of } H^{-1}(\nu U) \}$ in $K_0(\operatorname{mod} A)$ are finite. Hence

   $$D^\circ(U) = \{ \theta \in K_0(\operatorname{proj} A)_{\mathbb{R}} : \langle \theta, q \rangle > 0\ \forall q \in \mathcal{Q}_U,\ \langle \theta, \ell \rangle < 0\ \forall \ell \in \mathcal{S}_U \}$$

   is a finite intersection of open half-spaces, and $C^\circ(U) \subseteq D^\circ(U)$ (immediate from Lemma 0 and $\operatorname{Fac} H^0(U) \subseteq {}^\perp H^{-1}(\nu U)$). Since $B_U$ is $\tau$-tilting finite, $|2\text{-psilt}_U(A)| = |2\text{-psilt}(B_U)| < \infty$ and $K_0(\operatorname{proj} B_U)_{\mathbb{R}} = \bigcup_{S \in 2\text{-silt}(B_U)} C_{B_U}(S)$ (Asai, arXiv:1905.02180v2, Theorem 4.7). By Theorem 4.5(2)–(3) of the same source, the reduction projection $\pi : D^\circ(U) \to K_0(\operatorname{proj} B_U)_{\mathbb{R}}$ bijectively matches TF equivalence classes in $D^\circ(U)$ with those in $K_0(\operatorname{proj} B_U)_{\mathbb{R}}$, identifying $C^\circ_A(V)$ ($V \in 2\text{-psilt}_U(A)$) with $C^\circ_{B_U}(\operatorname{red}(V))$. Therefore

   $$D^\circ(U) = \bigsqcup_{V \in 2\text{-psilt}_U(A)} C^\circ_A(V) \subseteq \bigcup_{T \in 2\text{-silt}_U(A)} C_A(T) \subseteq \Sigma(A).$$

   If any cone $C_A(W)$ ($W \in 2\text{-psilt}(A)$) meets the open set $D^\circ(U)$, its dense relative interior $C^\circ_A(W)$ meets $D^\circ(U)$; since $C^\circ_A(W)$ is a single TF equivalence class, $C^\circ_A(W) = C^\circ_A(V)$ for some $V \in 2\text{-psilt}_U(A)$, so $W \cong V$ (or, before passing to a subface meeting $D^\circ(U)$, every face of $C_A(W)$ meeting $D^\circ(U)$ belongs to $2\text{-psilt}_U(A)$? More precisely: $C_A(W) \cap D^\circ(U) \neq \emptyset$ implies $C^\circ_A(W) \cap D^\circ(U) \neq \emptyset$ because $D^\circ(U)$ is open and $C^\circ_A(W)$ is dense in $C_A(W)$, so $W \in 2\text{-psilt}_U(A)$ directly!). Thus only the finitely many cones $C_A(W)$ with $W \in 2\text{-psilt}_U(A)$ intersect $D^\circ(U)$.
2. **Inclusion $D(U) \subseteq \Sigma(A)$.** Let $\theta \in D(U)$ and $\varepsilon > 0$, and put $\theta_\varepsilon := \theta + \varepsilon [U]$.
   - For every nonzero quotient $Y$ of $H^0(U)$, $Y \in \operatorname{Fac} H^0(U) \subseteq {}^\perp H^{-1}(\nu U)$ satisfies $\operatorname{Hom}_A(Y, H^{-1}(\nu U)) = 0$ and $\operatorname{Hom}_A(H^0(U), Y) \neq 0$, so Lemma 0 gives $\langle [U], [Y] \rangle = \dim_k \operatorname{Hom}_A(H^0(U), Y) \ge 1$. Since $\theta \in D(U)$ gives $\langle \theta, [Y] \rangle \ge 0$, we get $\langle \theta_\varepsilon, [Y] \rangle \ge \varepsilon > 0$.
   - Dually, for every nonzero submodule $L$ of $H^{-1}(\nu U)$, $L \in \operatorname{Sub} H^{-1}(\nu U) \subseteq H^0(U)^\perp$ satisfies $\operatorname{Hom}_A(H^0(U), L) = 0$ and $\operatorname{Hom}_A(L, H^{-1}(\nu U)) \neq 0$, so Lemma 0 gives $\langle [U], [L] \rangle = -\dim_k \operatorname{Hom}_A(L, H^{-1}(\nu U)) \le -1$. Since $\theta \in D(U)$ gives $\langle \theta, [L] \rangle \le 0$, we get $\langle \theta_\varepsilon, [L] \rangle \le -\varepsilon < 0$.

   Hence $\theta_\varepsilon \in D^\circ(U) \subseteq \bigcup_{T \in 2\text{-silt}_U(A)} C_A(T)$ for all $\varepsilon > 0$. Because $2\text{-silt}_U(A)$ is finite and each $C_A(T)$ is closed in $K_0(\operatorname{proj} A)_{\mathbb{R}}$, the union $\bigcup_{T \in 2\text{-silt}_U(A)} C_A(T)$ is closed; letting $\varepsilon \to 0^+$ yields $\theta \in \bigcup_{T \in 2\text{-silt}_U(A)} C_A(T) \subseteq \Sigma(A)$.
3. **Arbitrary-rank consequences.** Suppose every nonzero $U \in 2\text{-psilt}(A) \setminus \{0\}$ has $\tau$-tilting finite Jasso reduction $B_U$. Every $x \in \Sigma(A) \setminus \{0\}$ belongs to $C^\circ_A(U)$ for a unique $U \in 2\text{-psilt}(A) \setminus \{0\}$, and $D^\circ(U)$ is an open neighborhood of $x$ contained in $\Sigma(A) \setminus \{0\}$ meeting only finitely many cones of the $g$-fan. Hence $\Sigma(A) \setminus \{0\}$ is open and locally finite, and $K = S^{n-1} \setminus (\Sigma(A) \cap S^{n-1})$ is compact. If $K = \emptyset$, the open cover $\{ D^\circ(U) \cap S^{n-1} : U \in 2\text{-psilt}(A) \setminus \{0\} \}$ of the compact sphere $S^{n-1}$ admits a finite subcover, and since each $D^\circ(U)$ meets only finitely many cones of the $g$-fan, $2\text{-silt}(A)$ is finite. Finally, for any $\theta \in K$, $\theta \notin D(U)$ for every $U \in 2\text{-psilt}(A) \setminus \{0\}$:
   - Taking $U = P_i$ ($H^0(P_i) = P_i$, $H^{-1}(\nu P_i) = 0$) gives $P_i \notin \overline{\mathcal{T}}_\theta$.
   - Taking $U = P_i[1]$ ($H^0(P_i[1]) = 0$, $H^{-1}(\nu P_i[1]) = \nu P_i = I_i$) gives $I_i \notin \overline{\mathcal{F}}_\theta$.
   - Taking $U$ to be the minimal projective presentation of any nonzero $\tau$-rigid module $M$ ($H^0(U) = M$, $H^{-1}(\nu U) = \tau M$) gives either $M \notin \overline{\mathcal{T}}_\theta$ or $\tau M \notin \overline{\mathcal{F}}_\theta$. $\square$

---

## Proof of Proposition 3

Assume $k = \overline{k}$ and $A$ is $E$-finite with $n$ simple isomorphism classes.

### Part (a): bilateral $\tau$-coupling of infinite semibricks

Let $\{B_m\}_{m \ge 1}$ be an infinite semibrick in $\operatorname{mod} A$, and let $\sigma_m : P_m^{-1} \to P_m^0$ be a minimal projective presentation of $B_m$. For any subset $I \subseteq \mathbb{Z}_{\ge 1}$, the subcategory

$$\mathcal{W}_I := \bigcap_{m \in I} (B_m^\perp \cap {}^\perp(\tau B_m)) = \{ X \in \operatorname{mod} A : \operatorname{Hom}_A(\sigma_m, X) \text{ is bijective for all } m \in I \}$$

is a $\tau$-perpendicular wide subcategory of $\operatorname{mod} A$ ([Claim 18](../CLAIMS.md#18-e-finiteness-makes-every-universal-localization-finite-and-finitely-determined)). By [Claim 19](../CLAIMS.md#19-e-finiteness-gives-presilting-generators-and-finite-height-for-two-term-thick-subcategories), every chain of $\tau$-perpendicular wide subcategories in $\operatorname{mod} A$ (ascending or descending) has at most $n$ strict inclusions.

Color each two-element subset $\{r, s\} \subseteq \mathbb{Z}_{\ge 1}$ ($r < s$) by $(\mathbf{1}[\operatorname{Hom}_A(B_r, \tau B_s) = 0],\, \mathbf{1}[\operatorname{Hom}_A(B_s, \tau B_r) = 0]) \in \{0, 1\}^2$. By Ramsey's theorem, an infinite subsequence (relabeled $\{B_m\}_{m \ge 1}$) is monochromatic:

- If $\operatorname{Hom}_A(B_r, \tau B_s) = 0$ for all $1 \le r < s$: since $\{B_m\}$ is a semibrick, $\operatorname{Hom}_A(B_s, B_r) = 0$? Note carefully the order of arguments in $B_r^\perp \cap {}^\perp(\tau B_r) = \{ X : \operatorname{Hom}_A(B_r, X) = 0 = \operatorname{Hom}_A(X, \tau B_r) \}$:
  - Suppose $\operatorname{Hom}_A(B_s, \tau B_r) = 0$ for all $1 \le r < s$. Since $\operatorname{Hom}_A(B_r, B_s) = 0$, we have $B_s \in B_r^\perp \cap {}^\perp(\tau B_r)$ for all $1 \le r < s$. The descending chain $\mathcal{W}_{\{1, \dots, k\}}$ ($k \ge 1$) stabilizes at some $k_0$: $\mathcal{W}_{\{1, \dots, k_0\}} = \mathcal{W}_{\mathbb{Z}_{\ge 1}}$. For $s = k_0 + 1$, $B_s \in \mathcal{W}_{\{1, \dots, k_0\}} = \mathcal{W}_{\mathbb{Z}_{\ge 1}} \subseteq B_s^\perp$, forcing $\operatorname{Hom}_A(B_s, B_s) = 0$ and $B_s = 0$, impossible.
  - Suppose $\operatorname{Hom}_A(B_r, \tau B_s) = 0$ for all $1 \le r < s$. Since $\operatorname{Hom}_A(B_s, B_r) = 0$, we have $B_r \in B_s^\perp \cap {}^\perp(\tau B_s)$ for all $1 \le r < s$. The ascending chain $\mathcal{W}_{\{s : s \ge k\}}$ ($k \ge 1$) stabilizes at some $k_0$: $\mathcal{W}_{\{s : s \ge k_0\}} = \mathcal{W}_{\{s : s \ge k_0 + 1\}}$. Then $B_{k_0} \in \mathcal{W}_{\{s : s \ge k_0 + 1\}} = \mathcal{W}_{\{s : s \ge k_0\}} \subseteq B_{k_0}^\perp$, forcing $B_{k_0} = 0$, impossible.

Hence on the monochromatic subsequence, $\operatorname{Hom}_A(B_r, \tau B_s) \neq 0$ and $\operatorname{Hom}_A(B_s, \tau B_r) \neq 0$ for all $r \neq s$. Passing once more to an infinite subsequence via the dual $E$-finite algebra $A^{\mathrm{op}}$ and the infinite semibrick $\{D B_m\}$ (where $D \operatorname{Hom}_{A^{\mathrm{op}}}(D B_j, \tau_{A^{\mathrm{op}}} D B_i) \cong \operatorname{Hom}_A(\tau^{-1} B_i, B_j)$) yields an infinite sub-semibrick satisfying both $\operatorname{Hom}_A(B_{m_i}, \tau B_{m_j}) \neq 0$ and $\operatorname{Hom}_A(\tau^{-1} B_{m_i}, B_{m_j}) \neq 0$ for all $i \neq j$.

### Part (b): total real-weight instability of fixed-dimension infinite brick families

Assume further that every proper Jasso reduction $B_U$ ($U \in 2\text{-psilt}(A) \setminus \{0\}$) is brick-finite, and let $\{B_m\}_{m \ge 1}$ be pairwise nonisomorphic bricks of one fixed dimension vector $d \in \mathbb{Z}_{\ge 0}^n \setminus \{0\}$. For each $m$, let

$$\mathcal{V}_{\mathrm{sub}}(B_m) := \{ \underline{\dim} L : 0 \neq L \subsetneq B_m \} \subseteq \{ v \in \mathbb{Z}_{\ge 0}^n : 0 < v < d \}.$$

Because $\{ v \in \mathbb{Z}_{\ge 0}^n : 0 < v < d \}$ is finite, its power set is finite, so an infinite subfamily (relabeled $\{B_m\}_{m \ge 1}$) shares one subset $\mathcal{V}_{\mathrm{sub}}$. Its real semistability cone

$$\mathcal{P} = \{ \theta \in K_0(\operatorname{proj} A)_{\mathbb{R}} : \langle \theta, d \rangle = 0,\ \langle \theta, v \rangle \le 0 \text{ for all } v \in \mathcal{V}_{\mathrm{sub}} \}$$

is defined by homogeneous linear equations and inequalities with integer coefficients. If $\mathcal{P} \neq \{0\}$, then $\mathcal{P}$ contains a nonzero rational vector and hence a nonzero integral vector $\theta_0 \in K_0(\operatorname{proj} A) \setminus \{0\}$. By $E$-finiteness of $A$, $\theta_0 = [W]$ for a nonzero rigid 2-term complex $W$, so $\theta_0 \in C^\circ_A(U)$ for a basic $U \in 2\text{-psilt}(A) \setminus \{0\}$. Every $B_m$ satisfies $\langle \theta_0, \underline{\dim} B_m \rangle = 0$ and $\langle \theta_0, \underline{\dim} L \rangle \le 0$ for all submodules $L \subseteq B_m$, so $B_m \in \mathcal{W}_{\theta_0} = \mathcal{W}_U \simeq \operatorname{mod} B_U$ (Asai, arXiv:1905.02180v2, Theorem 3.17). Because $\mathcal{W}_U \hookrightarrow \operatorname{mod} A$ is full and exact, $\{B_m\}_{m \ge 1}$ gives infinitely many pairwise nonisomorphic bricks in $\operatorname{mod} B_U$, contradicting brick-finiteness of $B_U$. Thus $\mathcal{P} = \{0\}$. $\square$
