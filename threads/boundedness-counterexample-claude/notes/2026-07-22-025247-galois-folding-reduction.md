# Galois-folding reduction: merging simples by descent

Date: 2026-07-22T02:52:47+09:00
Agent: claude

This is the mirror of the tensor-splitting reduction (claim 6): instead of
splitting summands by scalar extension, it merges simples by twisted
descent, and it applies to Artin algebras that are not split — which the
boundedness conjecture allows.

## Setting and theorem

Let `k` be a finite field of odd characteristic, `ℓ/k` the quadratic
extension, `A_0` a split finite-dimensional `k`-algebra, and `σ` an
algebra automorphism of `A_0` of order 2 (for quiver algebras: induced by
a quiver automorphism preserving the relations).  Let

```text
B  =  { a ∈ A_0 ⊗_k ℓ  :  (σ ⊗ Frob)(a) = a }
```

be the `ℓ/k`-twisted form of `A_0` along `σ`.  Then:

1. `B` is an Artin `k`-algebra with `B ⊗_k ℓ ≅ A_0 ⊗_k ℓ`, and the simple
   `B`-modules correspond to the `σ`-orbits of simple `A_0`-modules; an
   orbit of size 2 contributes one simple with endomorphism field `ℓ`.
   Hence `|B| = |A_0| - s`, where `s` is the number of swapped simple
   pairs.
2. If `M` is an indecomposable `A_0`-module with `M^σ ≅ M` (pullback along
   `σ`), then `M` carries a descent datum to a `B`-module `M^B`: the
   obstruction lies in a cohomology set of `Z/2` with coefficients in
   `1 + rad End(M)`, a `p`-group with `p = char k` odd, so it vanishes.
   `M^B` is indecomposable (its endomorphism ring is the twisted fixed
   ring, still local), and non-isomorphic `σ`-stable modules descend to
   non-isomorphic `B`-modules.
3. Ext is compatible with the construction:
   `Ext_B^i(M^B, N^B) ⊗_k ℓ ≅ Ext_{A_0}^i(M, N) ⊗_k ℓ` for all `i`, so
   self-orthogonality passes between `U = ⊕ U_r` (all summands
   `σ`-stable) and `U^B = ⊕ U_r^B`.

**Consequence (folding count).**  For a basic self-orthogonal `U` with
all summands `σ`-stable,

```text
|U^B| - |B|  =  |U| - (|A_0| - s).
```

In particular, over a 2-simple `A_0` whose `σ` swaps the two simples
(`s = 1`), any `σ`-stable self-orthogonal pair `U_1 ⊕ U_2` descends to a
boundedness-conjecture counterexample: `|U^B| = 2 > 1 = |B|`.

The split side sees no violation: `U ⊗ ℓ` has 2 summands over the
2-simple `A_0 ⊗ ℓ`.  The counting asymmetry lives entirely in the
descent, which is why none of the campaign's split-side walls applies.
For `char k = 2` the obstruction group in (2) need not vanish and the
descent of each module must be checked; odd characteristic is the clean
setting.

## Search specification

Hosts: two-vertex quivers with a vertex-swapping involution (equal arrow
multiplicities in both directions) and `σ`-closed relation ideals.
Search: certified self-orthogonal modules `M` with `M^σ ≅ M` (machine
test: construct the pullback by permuting vertex components and arrow
matrices, test isomorphism), then `σ`-stable mutually-orthogonal pairs.
A hit plus this note's descent argument is a complete counterexample
certificate with all computations on the split side.

Sanity anchor, machine-verified: on the fully-killed symmetric mask
(radical-square-zero), the folded algebra is local radical-square-zero,
where `proj-inj:9` proves BC; correspondingly the sweep found zero
`σ`-stable certified modules there.

## First sweep results (2026-07-22T02:58)

- `GF(3)`, all sixteen monomial `σ`-closed masks at cubic cutoff on the
  swap-symmetric `(2,2)`-arrow quiver, modules through total dimension 5
  (through 6 at `GF(2)`, running): every certifying mask has exactly four
  certified modules, all `σ`-asymmetric (swapped in pairs); **no
  `σ`-stable certified module exists anywhere in the family**, hence no
  folded witness from monomial masks.  The sanity anchor held: the
  radical-square-zero mask, whose folded algebra is protected by
  `proj-inj:9`, indeed has none.
- Structural lesson: `σ`-stable modules have symmetric dimension
  vectors; the certified supply of the monomial masks consists of
  directional (asymmetric) modules only.  The hunt continues in
  `σ`-closed **non-monomial** ideals (parameter relations paired with
  their `σ`-images) and deeper cutoffs, where symmetric-dimvec certified
  modules can exist.

## Second sweep results (2026-07-22T03:29)

- Non-monomial `σ`-closed ideals at cubic cutoff over `GF(3)`: all 36
  one- and two-relation configurations from the curated generator list;
  certified supply present in the two-relation configurations (four
  modules each), `σ`-stable certified modules: **zero everywhere**.
- Quartic-cutoff probes (cross-killed, diagonal-killed, and mixed
  configurations, dimensions 8-14): zero `σ`-stable certified modules
  through module dimension 5.
- Joint structural explanation of the dryness at these depths: symmetric
  dimension vectors at small cutoffs belong to band-type families
  (never rigid, the campaign's first wall), while certified modules are
  always directional (the chain walls).  The `σ`-stable-and-certified
  intersection needs modules that are both symmetric under the swap and
  rigid — the recorded open ground: deeper cutoffs and module
  dimensions, swap-symmetric quivers with symmetric loops, and a theory
  pass on when swap-equivariant rigidity is possible at all.

## Cross-characteristic confirmation (2026-07-22T03:41)

The `GF(2)` monomial sweep completed through module dimension 6 (one
dimension deeper than the `GF(3)` run, up to 1519 indecomposables on the
relation-free mask): all sixteen masks, `σ`-stable certified modules
zero in every one.  The first-strata closure of the folding family holds
at both characteristics with the deeper scope at `GF(2)`.

## Correction and equivalence (2026-07-22T03:57): folding relocates, it
does not escape

Skew-group-algebra analysis closes the question of where `σ`-stable
rigidity can live.  In odd characteristic, `A_0 ⋊ ⟨σ⟩ ≅ M_2(Λ')` with
`Λ'` the *plain-folded* split local algebra (orbit quiver: one vertex,
one loop per arrow orbit), and restriction-induction gives

```text
Ext_{A_0}(M, M) ≅ Ext_{Λ'}(m, m) ⊕ Ext_{Λ'}(m, m ⊗ sign)
```

for `M` the `σ`-stable module corresponding to the `Λ'`-module `m`.
Hence a `σ`-stable all-degree self-orthogonal `A_0`-module is equivalent
data to an all-degree self-orthogonal pair `{m, m ⊗ sign}` over the
split local algebra `Λ'` — which is itself already a boundedness witness
in the classical split sense whenever the two are non-isomorphic.  The
folding reduction (claim 9) therefore does not open new territory: it is
an equivalence between twisted-descent witnesses over one-simple Artin
algebras and split-local pair witnesses over their plain folds.  The
"no wall applies" framing in this note's first section is withdrawn;
the split-local walls apply in full through this equivalence, and the
folded locals of the swept masks are exactly the two-loop
radical-cube-zero local families that the sibling thread's claims 4 and
8 emptied — forcing the observed dryness.

What survives: the equivalence itself is a usable translation theorem
(any split-local self-orthogonal pair found by anyone yields a
one-simple non-split witness by twisting, and conversely), and the
search for split-local pairs remains the deepest single formulation of
the problem in the campaign's map.

## Canonical implications

- New search target with no known wall: `σ`-stable self-orthogonal pairs
  over swap-symmetric split algebras, preferably in odd characteristic.
- Recorded as claim 9.
