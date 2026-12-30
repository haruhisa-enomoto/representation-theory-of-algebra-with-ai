# Round 54: the Ω-finite reduction, caps, and the exact remaining gap

Date: 2026-09-02T13:27:41+09:00
Agent: claude

Owner direction (2026-09-02): pursue the Ω-finite theorem only, by proof;
no further computational strata.  This note records what is proved
towards it and states the gap precisely.

Conventions.  `A` finite-dimensional elementary; right modules, paths
composed left to right; `e = e_v`, `P = eA`, `S = P/eJ`, `x` a loop at `v`
with nilpotency index `n`; `f = 1-e`, `L = A/AfA` the local quotient (as
a right module `L_A = eA/eAfA`); `^⊥S = {N : Ext_A^*(N,S) = 0}`.  A module
`N` is marked when `Hom_A(N,S) != 0`.  `S` is Ω-finite when the set `V`
of isomorphism classes of indecomposable nonprojective summands of the
modules `Ω^i S` (`i >= 0`) is finite.  The syzygy graph has vertex set `V`
and an edge `N -> N'` when `N' | ΩN`; `p(N)` denotes the multiplicity of
`P = eA` as a summand of `ΩN` and `w(N) = [top N : S]`.

Target (Ω-finite EC): if `S` is Ω-finite and `Ext^1(S,S) != 0`, then
`Ext^i(S,S) != 0` for infinitely many `i`.

## 1. Reduction to the finite graph (proved)

Lemma 1.  For `i >= 1`, `dim Ext_A^i(S,S) = Σ_{N | Ω^iS} w(N) + (multiplicity
of P in Ω^iS)`, the sum over indecomposable summands with multiplicity.
Hence, writing `m_i in ℕ^V` for the multiplicity vector of `Ω^iS` and
`Ω` for the transition matrix (`Ω_{N,N'} = multiplicity of N' in ΩN`),
`m_{i+1} = m_i Ω` and `dim Ext^i(S,S) = m_i·w + m_{i-1}·p` for `i >= 2`.

Proof.  `Ext^i(S,S) = Hom(P_i,S)` counts the copies of `P` in the
projective cover of `Ω^iS`, which is additive over summands; a
projective summand `P` of `Ω^iS` is its own cover.  ∎

Theorem 1 (finite-graph form).  Let `S` be Ω-finite.  Then EC fails at
`v` iff every vertex reachable from a cycle of the syzygy graph is
unmarked and has `p = 0`, iff the union `Z` of the strongly connected
components reachable from `S` is contained in `^⊥S`.  In that case the
marked vertices are all transient, and `Ext^i(S,S) = 0` for every
`i > |V| - |Z|`.

Proof.  Supports of `m_i` are eventually periodic and eventually equal
to the set of vertices reachable from cycles; a marked vertex reachable
from a cycle recurs, giving the round-53 theorem.  Conversely if all
those vertices are unmarked with `p = 0`, then `m_i·w + m_{i-1}·p = 0`
for large `i`.  A vertex not reachable from any cycle is reached from `S`
only along paths through transient vertices, of length at most
`|V| - |Z|`.  A forward-closed set of unmarked vertices with `p = 0` lies
in `^⊥S` because `Ext^j(N,S)` is computed along its orbit.  ∎

So for Ω-finite `S`, EC is the statement that a marked vertex lies on or
after a cycle; equivalently, that the finite Ω-closed set `Z` cannot
absorb the orbit.

## 2. Caps and the local quotient (proved)

Lemma 2.  For every module `N`: `N in ^⊥S` iff `L ⊗^L_A N = 0`.

Proof.  `L ⊗_A P_•(N)` is a minimal complex of free `L`-modules with
ranks `[P_i(N) : P] = dim Ext^i(N,S)` (round 52, Lemma 1 applied to `N`),
and a minimal bounded-below complex over the local artinian `L` is exact
only if it is zero.  ∎

Definition.  A cap is an indecomposable nonprojective module `M` with
`Hom(M,S) != 0` and `ΩM in add(^⊥S ∪ {projectives})`.

Lemma 3.  `M` is a cap iff `L ⊗^L_A M` is a nonzero free `L`-module
concentrated in degree `0`; then its rank is `w(M) = [top M : S]`.  In
particular `Tor_i^A(L,M) = 0` for `i >= 1` and `M/AfM ≅ L^{w(M)}`.

Proof.  Apply `L ⊗^L_A -` to `0 -> ΩM -> P(M) -> M -> 0` and use Lemma 2:
if `ΩM in ^⊥S` (projective summands of `ΩM` contribute free summands to
`P(M)` and cancel), then `L ⊗^L_A M ≅ L ⊗_A P(M) = L^{w(M)}`.  Conversely
if `L ⊗^L_A M ≅ L^b` then the surjection `L^{w(M)} = L ⊗_A P(M) -> L ⊗_A M`
between free modules of equal rank (`b = w(M)` by counting tops) is an
isomorphism, so `L ⊗^L_A ΩM = 0`.  ∎

Corollary 3.1 (round-49 (a) re-proved, and `extension-conjecture-proof:4`).
`ΩS = eJ` is never a cap: `eJ/AfeJ = rad(L)` is not free.  Hence
`Ext^2(S,S) != 0`.

Theorem 2.  EC fails at `v` iff for some `N >= 1` every marked summand of
`Ω^N S` is a cap and every unmarked summand lies in `^⊥S`; equivalently
iff `L ⊗^L_A Ω^N S` is a nonzero free `L`-module for some `N >= 1`.

Proof.  Lemma 2 and Lemma 3 with the decomposition of `Ω^N S` into
indecomposables; freeness of a direct sum is freeness of the summands.  ∎

For Ω-finite `S`, Theorem 1 sharpens this: the caps involved are among
finitely many candidates, each transient, and EC is the assertion that no
syzygy of `S` decomposes into caps and members of `Z`.

## 3. The two cycle mechanisms of the examples (proved as submodule statements)

Lemma 4 (loop-power modules).  For `1 <= j <= n-1` put `X_j = x^jA ⊆ P`.
Then `top X_j = S`, `P -> X_j` (`c |-> x^jc`) is the projective cover, and
`ΩX_j = K_j := {c in P : x^jc = 0} ⊇ X_{n-j}`.  If `K_j = X_{n-j}` and
`K_{n-j} = X_j`, then `X_j -> X_{n-j} -> X_j` is a cycle of marked
vertices, and EC holds as soon as some `X_j` is a summand of some
`Ω^pS`.  The element `(x^{n-1}$ in the loop coordinate) of `Ω^2S ⊆ ⊕_α P_{t(α)}`
generates a copy of `X_{n-1}`, and it is a minimal generator of `Ω^2 S`
exactly when `x^n` is a minimal relation (round 49).

Lemma 5 (bridge modules).  Let `a: v -> w` and `b: w -> v` be arrows with
`xa = 0` and `x^2 = ab`.  Then `x^3 = 0`, `(a,0) in Ω^2S` generates a copy
of `aA`, and left multiplication by `b` maps `ΩS = eJ` into
`Ω(aA) = {d in e_wA : ad = 0}`, injectively whenever
`{c in eJ : bc = 0} = 0`.  If moreover `aA` is a direct summand of `Ω^2S`
and `b·eJ` a direct summand of `Ω(aA)`, then `ΩS -> aA -> ΩS` is a
2-cycle of the syzygy graph with `ΩS` marked, so EC holds in all odd
degrees, and `Ω(ΩS) ⊇ P` gives the even degrees.

Proof of the submodule statements.  `x^3 = x(ab) = (xa)b = 0`; `(a,0)` is
a relation since `xa = 0`; for `c in eJ`, `a(bc) = x^2c = 0` because
`x^2 x = x^3 = 0` and `x^2 a = x(xa) = 0`.  ∎

In `E3`, `H2`, `H3` (round 51 and 53 data) both direct-summand
hypotheses of Lemma 5 hold; in the `(x^2+ab, x^3)` family Lemma 4 applies
with `j = 1, 2`.  The 86 syzygy graphs computed before the owner's stop
order all have a marked vertex on a cycle, and that vertex is always
`S`, `ΩS`, or `Ω^2S`.

## 4. The gap, stated exactly

What is missing is a reason, valid for every Ω-finite `S`, that some
marked vertex is reachable from a cycle.  Equivalently (Theorem 2 with
Theorem 1): no syzygy `Ω^N S` is a direct sum of caps and modules of the
finite Ω-closed set `Z ⊆ ^⊥S`.  The direct-summand hypotheses in Lemma 5
are the concrete form of this gap: the submodules are always there, but
their splitting off is what puts the marked module on a cycle.

Two facts constrain a hypothetical failure and will guide the next
attempt.  First, for `N in ^⊥S` and any `n' in Ne_v` with `n'x = 0`, the
map `T = τ^{-1}S -> N` defined by `n'` factors through the projective
cover of `N` (Auslander--Reiten formula `Ext^1(N,S) ≅ D\underline{Hom}(T,N)`),
so every `x`-torsion element of the `v`-part of a module in `^⊥S` lifts to
an element `p` of the incoming bridge `fAe` with `px` in the span of the
other incoming arrows; in particular when `x` is the only arrow into `v`,
`^⊥S` consists of modules with zero `v`-part and EC is immediate.
Second, a cap `M | Ω^N S` has `M/AfM` free over `L`, so its marked
generators generate free `L`-modules modulo the bridge-generated part,
while `M` itself sits inside `rad(P_{N-1})`.

## Canonical implications

- Ledger: round 54; Ω-finite EC reduced to a finite-graph statement
  (Theorem 1) with the quantitative bound `Ext^i(S,S) = 0` for
  `i > |V| - |Z|` in any failure; caps characterized by freeness of the
  derived restriction to the local quotient (Lemma 3), giving a one-line
  proof of `Ext^2(S,S) != 0`; the two observed cycle mechanisms proved at
  the submodule level with the splitting condition isolated as the gap.
