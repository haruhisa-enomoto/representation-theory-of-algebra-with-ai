Date: 2026-07-11 23:20 JST
Agent: codex
Type: proof

# The 2-SMC map is a kappa shift and complement, not a mirror-fiber routing map

Campaign subtask: determine the exact order-theoretic role of the
rank-reversing 2-SMC bijection `phi` on semibricks, and test whether it can
join the Boolean core fibers of T1-stuck deviant cores for `n >= 4`.  The
verbatim simple-free lift from `n=3` is already refuted in
`2026-07-12-0230-claude-n45-census-smc-law-refuted.md`; it is not used here.

The outcome is an exact obstruction.  The map `phi` is the inverse extended-
kappa shift in torsion coordinates and gives a canonical lattice complement,
but it is not in general an anti-automorphism of `wide(A)`.  More strongly,
there are no useful comparabilities from a T1-stuck core to the Boolean fiber
containing its `phi`-mate.  Thus the proposed direct Hall routing between the
two fibers is impossible.  A route which retains `phi` as a numerical guide
must pass through at least one third core fiber.

## 1. Definitions and the exact kappa relation

Let `A` be a finite-dimensional algebra with `n` simple modules and finite
torsion lattice (representation-finite is more than enough).  For a semibrick
`S`, write

- `W(S) = Filt(S)`;
- `T(S)` for the smallest torsion class containing `S`;
- `F(S)` for the smallest torsion-free class containing `S`.

The 2-SMC bijection used by the owner applet is characterized by

    F(phi(S)) = T(S)^perp = S^perp.

Equivalently, the associated 2-term simple-minded collection has positive
part `S` and negative part `phi(S)[1]`.  Its inverse satisfies

    T(phi^{-1}(S)) = ^perp F(S) = ^perp S.                 (1)

The last equality follows because left Hom-orthogonality to `S` is unchanged
on passing to subobjects, extensions, and hence `F(S)`.

Let `beta(S) = T(S)`, and let `bar-kappa` be the extended kappa map on
`tors(A)`.  Enomoto's categorical formula

    bar-kappa(T(S)) = ^perp S

combined with (1) gives the exact identity

    beta(phi^{-1}(S)) = bar-kappa(beta(S)).                (2)

Thus `phi` corresponds to `bar-kappa^{-1}`, not to an order reversal.  The
kappa-order description of wide inclusion becomes

    W(S) subset W(R)
      iff beta(S) subset beta(R)
          and beta(phi^{-1}(S)) supset beta(phi^{-1}(R)).  (3)

Formula (3) explains the limitation exactly: applying `phi` shifts the two
torsion coordinates; it does not swap them.  One of the two inequalities
needed for a new kappa comparison is consequently uncontrolled.

This independently rederives the relevant content of the extended-kappa
diagram rather than treating the empirical rank-reversal as an order map.

## 2. Independent proof that `phi` gives complements

Define

    K(W(S)) := W(phi(S)).

**Proposition 2.1 (canonical complement).**  In the lattice `wide(A)`,

    W(S) meet K(W(S)) = 0,
    W(S) join K(W(S)) = mod A.                             (4)

**Proof.**  The first wide lies in `T(S)`, while the second lies in
`F(phi(S)) = T(S)^perp`; hence their intersection is zero, proving the meet
statement.  The classes of the objects in the 2-SMC
`S union phi(S)[1]` form a `Z`-basis of `K_0(D^b(mod A))`.  Any wide
subcategory containing both semibricks therefore has Grothendieck rank at
least `n`; a wide subcategory has rank at most `n`, and the unique rank-`n`
wide is `mod A`.  This proves the join statement.  ∎

In particular, except at `0` and `mod A`, a wide and its `phi`-mate are
incomparable.  This is an independent check of the complementedness argument
recorded at ledger row 24; no `proved/agent` input from that row is assumed.

## 3. No-mirror-fiber theorem

For a semibrick `R`, delete every ambient simple member `S_i` whose vertex is
absent from the support of every other member.  The remaining semibrick is its
core `c(R)`.  The fiber over a core `D` is the Boolean family

    Fib(D) = { W(D union J) : J subset [n] minus supp(D) },

where `J` denotes the corresponding set of ambient simples.  Every member of
`Fib(D)` contains `W(D)` and lies below its fiber top `U_D`.

A core `S` is T1-stuck when no ambient simple outside `S` can be added as a
semibrick member.

**Lemma 3.1 (stuck implies full support).**  A T1-stuck core has support all
`n` vertices, so its own Boolean fiber is the singleton `{W(S)}`.

**Proof.**  If vertex `i` were outside the support, then `S_i` would be
Hom-orthogonal in both directions to every member of `S`, and could be added.
This contradicts T1-stuckness.  With no outside support vertex, the core fiber
has no free-simple coordinate.  ∎

**Theorem 3.2 (no direct mirror-fiber routing).**  Let `S` be a T1-stuck core,
put `W = W(S)`, `K = W(phi(S))`, and `D = c(phi(S))`.

1. If `D` is nonempty, `W` is incomparable with every element of `Fib(D)`.
2. If `D` is empty, the only element of `Fib(D)` lying above `W` is the
   global top `mod A`.

**Proof.**  Suppose first that `D` is nonempty, and take `X in Fib(D)`.  If
`X subset W`, then

    0 != W(D) subset X meet K subset W meet K = 0,

contradiction.  If `W subset X`, Proposition 2.1 gives

    mod A = W join K subset X join K subset U_D.

But `U_D != mod A`: the former has nonempty core `D`, whereas the semibrick
of the latter is the set of all ambient simples and has empty core.  This is
again a contradiction.

If `D` is empty, `Fib(D)` is exactly the Boolean lattice of Serre
subcategories `Serre(J)` on subsets of the ambient simples.  If
`W subset Serre(J)`, then `supp(W) subset J`.  Lemma 3.1 says
`supp(W) = [n]`, so `J = [n]` and `Serre(J) = mod A`.  ∎

The theorem is stronger than failure of the naive statement
"`phi(S)` or `phi^{-1}(S)` is simple-free."  Even after stripping the free
simples and allowing the *entire* target Boolean fiber, there is no transverse
comparison at all when the target core is nonzero.  In the zero-core case,
all stuck cores compete for the one global top, so no disjoint Hall routing can
result.

## 4. Rank-minimal anti-automorphism counterexample (`n=4`)

The failure of order reversal occurs already for the connected radical-square-
zero string algebra

    A = kQ/(ab, cb),
    Q: 1 -a-> 2 -b-> 3,   4 -c-> 2.

This is case 1019 of `data/wide-sperner/sb_zoo_sweep_v1.json`; the owner's
FD applet independently returned HTTP 201 at `/rf-algebra`, classified it as
representation-finite string of global dimension 2, and enumerated 32 wides.
Use applet walk names `a`, `b`, and `a*!c` for the indicated thin strings.
For

    S = {S_1},             R = {S_1,S_2},

the exact applet output gives

    W(S) = {S_1}
      proper subset W(R) = {S_1,S_2,M_a},

    phi(S) = {S_3,S_4,M_a},
    W(phi(S)) = {S_3,S_4,M_a,M_{a c^{-1}}},

    phi(R) = {S_4,M_b},
    W(phi(R)) = {S_4,M_b}.

If `phi` were an anti-automorphism, the first strict inclusion would force
`W(phi(R)) subset W(phi(S))`.  This fails because `M_b` is not in
`W(phi(S))`.  All four wide-member lists above were fetched directly from
`/subcat/wide`; the two 2-SMC pairs were fetched from `/pair/2_smc`.

This also refutes any general principal-interval transport
`[0,W] -> [K(W),1]` induced elementwise by `phi`: take `S` as an element of
the lower interval of `W(R)`.

## 5. Small direct mirror-fiber certificate

Take the hereditary Dynkin algebra

    H = k(1 -a-> 2 <-b- 3 -c-> 4).

The sincere thin brick `M = M_{a b^{-1} c}` (applet name `a*!b*c`) has top
support `{1,3}` and socle support `{2,4}`.  Hence every ambient simple has a
nonzero Hom in one direction with `M`; `{M}` is T1-stuck, has full support,
and deviation `1 - 4/2 = -1`.  The owner applet returns

    phi({M}) = {S_4, M_a, M_{b^{-1}}},
    c(phi({M})) = {M_a,M_{b^{-1}}}.

The target Boolean fiber consists of exactly

    {M_a,M_{b^{-1}}},
    {S_4,M_a,M_{b^{-1}}}.

Their generated wides have member lists

    {M_a,M_{b^{-1}}},
    {S_4,M_a,M_{b^{-1}},M_{b^{-1}c}},

whereas `W({M}) = {M}`.  Neither fiber element is comparable with `W({M})`.
This is the smallest-rank first-contact instance of Theorem 3.2 and also
explains why hereditary anti-self-duality (which does hold in this A4 control)
does not help the desired direct fiber merge: complements themselves do not
give comparison edges.

## 6. Contact with the existing `n=4,5` census

A direct post-processing of the 2,327 T1-stuck entries in
`data/wide-sperner/n4n5_deviant_core_census_v1.json` gives the following split
according to whether `c(phi(S))` is empty (equivalently here, every member of
`phi(S)` is an ambient simple):

| scope | nonzero mirror core | zero mirror core |
|---|---:|---:|
| `n=4`, rank-1 stuck | 549 | 0 |
| `n=5`, rank-1 stuck | 64 | 0 |
| `n=5`, rank-2 stuck | 1,568 | 146 |
| total | 2,181 | 146 |

Thus Theorem 3.2 gives *zero* direct comparabilities for 2,181 of the 2,327
recorded stuck cores.  For the remaining 146 it permits only the single global
top as an upward target.  As an independent edge-case check, census case 17537
has

    S = {!e*f, d},       phi(S) = {S_1,S_3,S_5},

so the target is the 32-element zero-core Boolean fiber.  A fresh owner-applet
run enumerated all 114 wides and found exactly two fiber elements comparable
with `W(S)`: the global bottom below it and the global top above it.  In
particular, the top is indeed the only upward comparison, as the theorem says.

The numerical deviation-mirror observations in the census can remain useful
bookkeeping, but `phi` cannot supply the chain edge or a direct two-fiber Hall
graph.  Any surviving chain-profile construction must introduce bridge wides
from other core fibers (at least a two-hop route) and prove a new disjointness
theorem for those bridges.

## Proposed ledger changes

- Add as `proved/agent`: under the semibrick--torsion bijection,
  `phi^{-1}` is exactly extended kappa, equation (2); `phi` supplies canonical
  complements but is not a wide-order anti-automorphism.
- Add the 32-wide algebra `k(1->2->3,4->2)/(ab,cb)` as a certified minimal-
  rank counterexample to anti-monotonicity / principal-interval transport.
- Add to Dead ends: direct Hall routing between a T1-stuck core fiber and the
  Boolean fiber containing its 2-SMC mate.  Theorem 3.2 blocks it universally;
  any repaired `phi` route must use third-fiber bridge elements.
