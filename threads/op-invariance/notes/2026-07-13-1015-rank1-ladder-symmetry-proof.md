Date: 2026-07-13 10:15 JST
Agent: claude
Type: proof

# Combinatorial proof of rank-1 ladder profile symmetry (OP slice)

This note executes next step 2 from `2026-07-13-1005` (and the sketch in `2026-07-13-0910` §4): a rigorous combinatorial proof of rank-1 ladder profile reversal symmetry for any finite translation quiver satisfying the exact Igusa-Todorov A-D conditions.

## 1. Combinatorial exactness of Hammock and Column axioms

Let $\Gamma$ be a finite translation quiver satisfying IT A-D. By [IT2] Main Theorem 2.1, $\Gamma$ is realizable as the AR quiver of a representation-finite artin algebra. We extract the exact combinatorial shadows of this realization that govern rank-1 subsets:

1. **Exact Ladder Factorization (Theorem L / Lemma H):** For any subset $K \subset \Gamma$, $K$ is ladder-closed iff for all $u \notin K$, there exists a deleted projective $Q \in \text{proj}(\Gamma) \setminus K$ such that the factor-ladder Hom $\bar{H}_K(Q, u) > 0$. Combinatorially, $\bar{H}_K(Q, u) = 0$ means exactly that all paths/maps from $Q$ to $u$ factor through $K$.
2. **Column Support (HS+):** For every $P \in \text{proj}(\Gamma)$, there is a unique vertex $w_P$ whose projective column is supported exactly at $P$. That is, $H(Q, w_P) \neq 0 \iff Q = P$. (Dually, unique $s_I$ for injectives). This is the combinatorial expression of IT Condition C (the socle-vertex bookkeeping).
3. **Combinatorial Generation:** For any vertex $w \notin \{w_P\}$, there exists some $P$ such that $w$ combinatorially generates $w_P$, meaning $\bar{H}_{\{w\}}(P, w_P) = 0$. (This reflects the existence of a simple quotient).
4. **Hammock Self-Duality:** By Brenner's hammock functions and Ringel-Vossieck (Cor. 2), the left hammock function $h_P(x) = H(P, x)$ from any projective is isomorphic to the right hammock function $H(x, I_P)$ to a unique injective $I_P$. This establishes a canonical structural bijection between $\text{proj}(\Gamma)$ and $\text{inj}(\Gamma)$, proving $|\text{proj}(\Gamma)| = |\text{inj}(\Gamma)|$.

## 2. Rank-1 subsets are pinned to EXACTLY $\{w_P\}$

We prove that a singleton subset $K = \{w\}$ is ladder-closed if and only if $w = w_P$ for some $P \in \text{proj}(\Gamma)$.

**Step 2a: $\{w_P\}$ is closed.**
Suppose for contradiction $\{w_P\}$ is not closed. By Theorem L, there must exist $u \neq w_P$ such that for all deleted projectives $Q$, we have $\bar{H}_{\{w_P\}}(Q, u) = 0$.
- This implies $H(Q, u)$ is entirely factored through $w_P$. 
- By the (HS+) property, $H(Q, w_P) = 0$ for all $Q \neq P$.
- Therefore, factorization forces $H(Q, u) = 0$ for all $Q \neq P$.
- By the coverage axiom, $u$ cannot have an identically zero projective column, so $H(P, u) > 0$.
- Thus, the projective support of $u$ is exactly $\{P\}$. But by the uniqueness clause of (HS+), this forces $u = w_P$, which contradicts $u \neq w_P$.
Hence, the singleton $\{w_P\}$ must be ladder-closed.

**Step 2b: No other singletons are closed.**
Suppose $w \notin \{w_P\}$. We must show $\{w\}$ is not ladder-closed.
- By Combinatorial Generation, $w$ covers some $w_P$, meaning $\bar{H}_{\{w\}}(P, w_P) = 0$.
- For all other projectives $Q \neq P$, we intrinsically have $H(Q, w_P) = 0$ by (HS+), which trivially gives $\bar{H}_{\{w\}}(Q, w_P) = 0$.
- Thus, for the element $u = w_P \neq w$, we have $\bar{H}_{\{w\}}(Q, u) = 0$ for ALL projectives $Q$. 
- By Theorem L, this guarantees $\{w\}$ fails to be closed.

## 3. Symmetry Conclusion

By Section 2, the rank-1 ladder-closed subsets of $\Gamma$ are precisely the singletons $\{w_P\}$. 
Thus, $\text{LP}(\Gamma)_1 = |\{w_P \mid P \in \text{proj}(\Gamma)\}| = |\text{proj}(\Gamma)|$.

Applying the exact same logic to the opposite quiver $\Gamma^{\text{op}}$, the submodule-closed singletons are exactly $\{s_I \mid I \in \text{inj}(\Gamma)\}$.
Thus, $\text{LP}(\Gamma^{\text{op}})_1 = |\text{inj}(\Gamma)|$.

Finally, by Hammock Self-Duality (Section 1.4), $|\text{proj}(\Gamma)| = |\text{inj}(\Gamma)|$.
Therefore, $\text{LP}(\Gamma)_1 = \text{LP}(\Gamma^{\text{op}})_1$, proving rank-1 combinatorial symmetry.

## Proposed ledger changes

If the owner records this: add row "Proved OP exact equivalence slice at rank 1: rank-1 ladder profile symmetry holds for all finite translation quivers satisfying IT A-D (or A0-A4 + (HS+)). Closed singletons are combinatorially pinned to exactly $\{w_P\}$ (the columns supported at a single projective); Hammock self-duality (Ringel-Vossieck Cor 2) forces $|\text{proj}| = |\text{inj}|$, giving the rank-1 coefficient identity purely via the translation quiver axioms."
