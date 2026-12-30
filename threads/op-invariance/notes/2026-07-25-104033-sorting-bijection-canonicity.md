Date: 2026-07-25 10:40:33 JST
Agent: claude
Type: theorem + computational control + negative result
Strand: covering
Stratum: S3 (equivariance)

# The claim-124 sorting bijection is canonical, but it does not restrict

Two results for stratum S3 of `2026-07-25-092438-covering-campaign-mandate.md`.
One positive and load-bearing, one negative and load-bearing.

## Why this is the S3 question

Claim 131 reduces graded OP to the equivariant orbit-graded identity

```text
sum_{C~ in L_Q(R)^G} q^{|C~/G|}  =  sum_{C~ in L_S(R)^G} q^{|C~/G|}          (EQ)
```

for a locally bounded, locally representation-directed `R` carrying a free
`G`-action.  The cheapest route to (EQ) is a bijection `L_Q(R) -> L_S(R)` that
commutes with `Aut(R)`: it restricts to the `G`-stable parts for every
admissible `G` at once.

Claim 124 supplies a size-preserving bijection for finite representation-directed
algebras, but it is built from a **chosen** Hom-compatible linear order: the
deleted set of `C in L_Q` is read as a subword of the AR mesh word, giving
`u in W(Delta)`, and the image is the complement of the colexicographically last
reduced subword for `u`.  A construction that depends on a chosen order is not
equivariant.  So S3 begins with: does the resulting map depend on the order?

## Theorem (canonicity)

Let `B` be basic finite-dimensional representation-directed over an
algebraically closed field, with `tau`-orbit graph `Delta` simple, and let
`W(Delta)` be the simply-laced Coxeter system.  For each Hom-compatible linear
order `sigma` of `ind B` let `R^sigma` be the AR mesh word and
`beta_sigma : L_Q(B) -> L_S(B)` the claim-124 bijection.  Then `beta_sigma` does
not depend on `sigma`.

Consequently `beta` commutes with every self-equivalence of `mod B`, in
particular with every algebra automorphism of `B`.

Write `<` for the Hom order on `ind B`: the transitive closure of "there is a
nonzero non-isomorphism".  Representation-directedness makes it a partial order,
and Hom-compatible linear orders are exactly its linear extensions.  Write
`o(X)` for the `tau`-orbit of `X`, i.e. the letter `X` contributes to the mesh
word.

### Lemma A (orthogonality)

If `X, Y in ind B` are `<`-incomparable then `o(X) != o(Y)` and
`{o(X), o(Y)}` is not an edge of `Delta`.  Hence `s_{o(X)}` and `s_{o(Y)}`
commute in `W(Delta)`.

*Proof.*  **Same orbit is impossible.**  Let `Z` be nonprojective with almost
split sequence `0 -> tau Z -> E -> Z -> 0`.  The sequence does not split, so
`E != 0`, and every indecomposable summand `E_i` of `E` sits in irreducible maps
`tau Z -> E_i` and `E_i -> Z`, both nonzero.  So `tau Z < E_i < Z`, giving
`tau Z < Z`.  A `tau`-orbit of a representation-directed algebra is a finite
chain `A_0, A_1 = tau^{-1}A_0, ..., A_r` with `A_0` projective and `A_r`
injective; consecutive members are comparable, hence by transitivity all are.

**Adjacent orbits are impossible.**  Let `O_a = {A_0 < ... < A_r}` and
`O_b = {B_0 < ... < B_s}` be two `tau`-orbits joined in `Delta`, say by an arrow
`A_t -> B_v` of `Gamma_B`; put `d = v - t`.  The mesh gives two rewrites: an
arrow `U -> W` with `W` nonprojective yields an arrow `tau W -> U`, and an arrow
`U -> W` with `U` noninjective yields an arrow `W -> tau^{-1}U`.  Applying them
alternately propagates `A_t -> B_v` to

```text
arrow  A_i -> B_{i+d}        and        arrow  B_{i+d-1} -> A_i
```

whenever both endpoints exist.  Now take any `A_i` and `B_j`.

- If `i + d < 0`: then `-d = t - v <= t <= r`, so `A_{-d}` exists and
  `A_{-d} -> B_0`; hence `A_i <= A_{-d} < B_0 <= B_j`.
- If `i + d > s`: then `s - d + 1 = s - v + t + 1 >= t + 1 >= 0`, so
  `A_{s-d+1}` exists and `B_s -> A_{s-d+1}`; hence
  `B_j <= B_s < A_{s-d+1} <= A_i`.
- Otherwise `0 <= i + d <= s`.  If `j >= i + d` then `A_i < B_{i+d} <= B_j`;
  if `j <= i + d - 1` then `B_j <= B_{i+d-1} < A_i`.

In every case `A_i` and `B_j` are comparable.  So two `<`-incomparable modules
have neither equal nor `Delta`-adjacent orbits, and their letters commute. ∎

### Lemma B (commuting-swap invariance)

Let `sigma` and `sigma'` be Hom-compatible linear orders differing by the
transposition of the adjacent positions `k, k+1`, carrying modules `X` and `Y`
whose letters `a = o(X)`, `b = o(Y)` commute.  Then `beta_sigma = beta_{sigma'}`.

*Proof.*  Let `rho` be the transposition of positions `k, k+1`; by construction
position `p` of `sigma` and position `rho(p)` of `sigma'` carry the same module,
so `rho` is exactly the relabelling to be matched.  The words are
`w = ... a b ...` and `w' = ... b a ...` at those two positions.

*The group element is unchanged.*  For a deleted module set `D`, the position
set for `sigma'` is `rho(P)` where `P` is the position set for `sigma`.  If both
or neither of `k, k+1` lie in `P`, the two subwords are `... a b ...` and
`... b a ...`, or identical; commuting gives the same element.  If exactly one
does, the same letter appears, in the same position relative to every other
selected position.  So `u' = u`.

*The right support transports by `rho`.*  Run the greedy from the right.
Positions above `k+1` are identical, so the running element `v` agrees when the
scan reaches position `k+1`.  Write `D_R(v)` for the right descents of `v`.
Since `a` and `b` commute, `s_a(alpha_b) = alpha_b`, hence `b in D_R(v)` iff
`b in D_R(v s_a)` and symmetrically.  Four cases:

- `a, b in D_R(v)`: `w` selects `k+1` then `k`, `w'` selects `k+1` then `k`;
  both end at `v s_b s_a = v s_a s_b`.  Both position sets are `{k, k+1}`, which
  `rho` fixes.
- `a in D_R(v)`, `b not`: `w` skips `k+1` (letter `b`) and takes `k` (letter
  `a`), giving `{k}`; `w'` takes `k+1` (letter `a`), and then `b` is still not a
  descent, giving `{k+1}` — and `rho({k}) = {k+1}`.
- `b in D_R(v)`, `a not`: symmetric, `{k+1}` versus `{k}`.
- neither: both skip.

In all four cases the running element after the two positions is the same, so
the rest of the scan agrees, and
`right_{w'}(u) = rho(right_w(u))`.  Translating positions back to modules, the
image module set is the same. ∎

### Proof of the theorem

Any two linear extensions of a finite poset are connected by a sequence of
transpositions of adjacent incomparable elements.  Lemma A says every such
transposition has commuting letters, and Lemma B says a commuting transposition
does not change the bijection. ∎

### Corollary (equivariance)

An algebra automorphism `g` of `B` permutes `ind B` preserving Hom dimensions,
so it carries Hom-compatible orders to Hom-compatible orders and mesh words to
mesh words.  By canonicity `beta` commutes with the induced permutation.  The
same argument applies to any self-equivalence of `mod B`.

This is exactly the property (EQ) needs, at the finite level.

## Negative result: `beta` does not restrict

The remaining step would be to construct `beta_R` on the infinite cover.  The
obvious construction is an inverse limit.  `L_Q(R)` **is** the inverse limit of
`L_Q(B)` over finite convex subcategories `B` of `R`: a quotient of a module
supported in a convex `B` is supported in `B`, so `C |-> C cap ind B` maps
`L_Q(R)` into `L_Q(B)`, and a subset closed in every window is closed (any
witnessing surjection has finite support).  So a family `beta_B` compatible with
restriction would assemble.

**It is not compatible.**  `experiments/op-invariance/sorting_restriction_compatibility.py`
tests exactly the windows that occur in the covering application — linear `A_m`
inside linear `A_n` as a vertex window, which is a window in the universal cover
of a self-injective Nakayama algebra — and finds

```text
beta_{A_n}(C) restricted to A_m   !=   beta_{A_m}(C restricted to A_m)
```

in **0 of 12** windows compatible: `A_4 -> A_3` and `A_5 -> A_4`, Loewy lengths
2, 3 and hereditary, both prefix and suffix windows.  The smallest witness is
already at `A_4 -> A_3`, hereditary, prefix window: a `C in L_Q(A_4)` restricting
to `{S_3}` has `beta_{A_3}({S_3}) = {S_3}` while
`beta_{A_4}(C)` restricted to `A_3` is empty.

So `beta` is a **global** construction, not a local one, and the inverse-limit
route to `beta_R` is closed.  This is a durable obstruction, not a failed
attempt: the same objection applies to any construction of `beta_R` by
exhausting `R` with finite windows and passing to a limit.

## Computational corroboration

`experiments/op-invariance/sorting_bijection_canonicity.py`, output
`data/op-invariance/sorting_bijection_canonicity.json`.  Engine: the Rust QPA
port through `import qpa` plus `subcat.qpa_lattice`.  Field `GF(3)`; the algebras
are monomial truncations of tree quivers, whose Hom dimensions do not depend on
the field, so the combinatorics is the algebraically-closed one.

Per algebra the script rebuilds everything independently of claim 124's
machinery: `ind A` and `dim Hom` from QPA, representation-directedness by
acyclicity of the strict Hom digraph plus the brick condition, the AR quiver from
`almost_split_sequence` and `radical`, `Delta` as the induced graph on
`tau`-orbits, `W(Delta)` in its integral reflection representation, and `L_Q`,
`L_S` from QPA's `TraceOfModule` and `RejectOfModule` with collective generation.

Scope: **14 representation-directed algebras**, `|ind|` from 5 to 12 — linear
`A_3, A_4, A_5` at Loewy lengths 2, 3 and hereditary, peak and valley `A_3`, both
`A_4` zigzags, and `D_4` in subspace, factorspace and mixed orientation.  For
each, **every** Hom-compatible linear order was enumerated and tested (up to 216
of them for the `D_4` cases; none of the enumerations was truncated).  Findings:

- the full mesh word is reduced in every order, and in every order the deleted
  set of every `C in L_Q` is exactly its left-sorted support — an independent
  reproduction of claim 124's classification;
- the image family is exactly `L_S` and the map is size-preserving;
- `distinct_bijections = 1` in all 14 — **the bijection is canonical**;
- the classification of Hom-incomparable pairs is `same_orbit = 0`,
  `braid = 0` in all 14, so only the commuting case occurs, corroborating
  Lemma A;
- for the two `D_4` orientations with the full `S_3` symmetry, `beta` was checked
  directly against the induced permutations for the transposition and the
  3-cycle: equivariant in both.

`beta` is **not** inclusion-preserving in any of the 14 (checked), so it is not a
lattice isomorphism; the number of fixed points varies (35 of 192 for `D_4`,
122 of 384 for linear `A_5` with `rad^3 = 0`).

## Where S3 stands

Proved: the finite bijection is canonical, hence `Aut`-equivariant.  That
removes the first and most obvious obstacle to (EQ), and it makes precise what
was previously only a hope.

Open: `beta_R` itself.  Two routes remain, and the third is now closed.

1. **Direct transport of the Coxeter model (closed).**  This does not merely
   need adapting; it breaks for two independent reasons.  For the universal
   cover of a standard representation-finite algebra `Gamma_R = Z Delta` with
   `Delta` a Dynkin tree, so the `tau`-orbits of `ind R` are indexed by
   `Delta_0` and the orbit graph is `Delta` itself: `W(Delta)` is **finite**.
   But `N = |ind R|` is infinite, so the Bruhat formula
   `R_Q = sum_{u <= w} q^{N - ell(u)}` has no meaning; and a `G`-stable deleted
   set is infinite, so it cannot be a reduced subword of anything, since every
   element of a finite Coxeter group has length at most `ell(w_0)`.  Concretely
   for `R = A_infinity^infinity / rad^l`, `Gamma_R = Z A_l`, `W = S_{l+1}`, the
   mesh word is the bi-infinite `c^Z`, and the `G`-stable quotient-closed sets
   are the `l + 1` sets `{M[i,d] : d <= h}` whose deleted sets are all infinite.
   Whatever replaces claim 124 upstairs is therefore a *different* model, not a
   transported one.  (Note this is consistent with the restriction failure: a
   finite window `B_m` of `R` truncates the `tau`-orbits, so its orbit graph has
   rank `m`, not `l`.  Windows and the `tau`-structure are incompatible.)
2. **Transfer matrix (open, now the preferred route).**  What does survive
   upstairs is the *local* criterion.  Claim 128(i) holds verbatim for a locally
   bounded locally representation-directed `R`: a surjection onto `X` uses only
   summands `Y` with `Hom(Y,X) != 0`, of which there are finitely many, so
   `C~` is quotient-closed iff no `X` outside it is a quotient of
   `add{Y in C~ : Y < X}`, a condition on a finite window around `X`.  Since
   `Hom(X,Y) != 0` bounds the `Z Delta` time difference by the Coxeter number,
   both closure conditions are `h`-local, `L_Q(R)` and `L_S(R)` are shifts of
   finite type on slice alphabets, and (EQ) says their `phi`-periodic points
   agree in number, graded by density.  This needs no `beta_R` at all.
3. **Inverse limit of `beta_B` (closed by the negative result above).**

## Next

- S3 route 2: set up the two transfer matrices on slices of `Z Delta` and
  compare their `phi`-periodic point counts.  The first discriminator is the
  Nakayama case `Gamma_R = Z A_l`, where the answer is known to be
  `1 + q + ... + q^l` on both sides, so the machinery can be calibrated before
  it is aimed at `Z D_n` and `Z E_n`.
- S2 remains untouched: lifting claims 92, 93, 126, 128 to locally bounded
  locally representation-directed categories.  Note that claim 128(i)'s
  per-position criterion already survives verbatim upstairs, since a surjection
  onto `X` only involves summands `Y` with `Hom(Y,X) != 0`, of which there are
  finitely many.
