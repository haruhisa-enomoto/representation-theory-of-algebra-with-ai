Date: 2026-07-17T09:10:32+09:00
Agent: codex
Type: correction
Strand: representation-directed zero-flux

# Source-hammock dominance fails on a directed control; the first structural layer is still canonical

## Outcome

The hoped-for strengthening of claim 100 is false.  For the fixed acyclic
algebraic AR control `poset_n5_a`, and its simple injective labelled `4`, the
unique quotient/submodule source current

```text
F_Q(x,z)-F_S(x,z)=(z-x)C(x,z)
```

has negative coefficients.  Here `x` counts kept indecomposables outside the
composition hammock of `4`, and `z` counts kept indecomposables in that
hammock.  The exact negative terms of `C` are

```text
-2 x^8 z^6,
-4 x^7 z^6,
-2 x^7 z^5,
-3 x^6 z^6,
-1 x^5 z^6.
```

Thus quotient-closed states do not always dominate submodule-closed states in
the hammock-tail filtration, even for a representation-directed algebraic
control.  This does **not** refute OP: the two ordinary kept-rank profiles
agree exactly, and both sides have 1536 closed states.

The earlier positive report in this session used the wrong Hom column to
colour the hammock.  The permanent computation below fixes the convention,
checks it against the independently stored inward-`D4` current, and inspects
every simple injective in the eleven acyclic algebraic controls of the fixed
sixteen-case corpus.

## Exact bounded discriminator

Permanent artifacts are

```text
experiments/op-invariance/source_hammock_chiral_current_discriminator.py
data/op-invariance/source_hammock_chiral_current_discriminator.json
results/op-invariance/source_hammock_chiral_current_discriminator.md
```

and the regeneration command is

```text
bash tools/uv-run python experiments/op-invariance/source_hammock_chiral_current_discriminator.py
```

The script forms the integral AR mesh matrix `K`, enumerates all complementary
bases by exact triangular substitution, converts deleted masks to kept grades,
and compares `K` with `K^T`.  It identifies simple injectives intrinsically as
the unit rows of the Hom matrix `H=K^{-1}`.  As a handedness regression, the
current for the inward hereditary `D4` source `1` is required to equal the
current stored by the independent permanent source-current verifier.

There are eighteen simple-injective deletions in the stated fixed scope.  The
only negative one is `poset_n5_a`, source `4`.  The other simple injective of
that same algebra, source `3`, has a nonnegative current; every one of the
eleven controls has at least one source with a nonnegative current.  This last
existential observation is only bounded evidence.  It is not a theorem and,
without a constructed tail comparison, asserting it universally would still
be an OP-strength statement.

## Canonical Hom layers

There is nevertheless a small exact structural lemma behind the exploratory
layer pattern.

### Lemma

Let `H` be the Hom-dimension matrix of a representation-directed algebra in a
Hom-compatible order and put `K=H^{-1}`.  A row of `K` is a standard unit row
if and only if the corresponding row of `H` is a standard unit row.  In the
full module category these vertices are exactly the simple injective modules.
After deleting all such rows and passing to the principal restriction, the
same operation recursively gives the sink layers of the nonzero-Hom support
DAG.

### Proof

For any index `i`,

```text
e_i^T K=e_i^T  iff  e_i^T=e_i^T K H=e_i^T H.
```

The converse is obtained by multiplying `e_i^T H=e_i^T` by `K`.  Thus the two
unit-row conditions coincide, also after every principal restriction.

If `X` is not simple, a simple quotient gives a nonidentity map from `X` to an
indecomposable.  If `X` is simple but not injective, its injective-envelope map
does the same.  Conversely, a nonzero map from a simple injective `X` to an
indecomposable `Y` is a split monomorphism, so indecomposability forces
`Y` isomorphic to `X`.  Hence the first unit-row layer is precisely the set of
simple injectives.  Recursion is exactly iterative sink deletion in the
support DAG.

For such a simple injective `S`, exactness of `Hom(-,S)` also gives

```text
dim Hom_A(X,S)=[X:S],
```

so its intrinsic Hom column is exactly its composition hammock.

On the fixed controls, nonnegative source currents correlate with this
hammock meeting an initial segment of the canonical sink layers.  In
`poset_n5_a`, source `3` has layer-hit word `111110000`, whereas the negative
source `4` has `100111110`.  This is a discriminator, not a proved
sufficiency or existence theorem.

## Acyclic Horn reversal is insufficient

Directedness plus endpoint reversal of exact-sequence implications cannot by
itself prove OP.  On the ordered abstract ground set `0<1<2<3`, take the two
middle-to-upper implications

```text
1 => 2,       2 => 3
```

and reverse their exact-sequence endpoints to

```text
1 => 0,       2 => 0.
```

Direct enumeration gives rank profiles

```text
(1,2,2,2,1)  and  (1,2,3,3,1),
```

respectively.  This is an abstract Horn-system obstruction, not a claimed
module-category realization.  Any proof through exact-sequence implications
must use the mesh/pullback/pushout saturation of the module category, not only
the order `kernel < middle < cokernel`.

## Route verdict

Universal nonnegative source current is refuted and must not be used as an
inductive invariant.  The weaker existential good-source pattern survives
the fixed discriminator, but proving positivity alone would be circular;
the required advance would be a genuine filtration-preserving comparison map
for an independently characterized source class.  The semibrick-fibre,
standard tilting--cotilting, and bare acyclic-Horn routes were checked against
their prior obstructions and are not reopened.

## Proposed ledger changes

- Correct claim 100: retain the unique current/tail criterion, but change
  universal source-current positivity from `open` to `refuted`, with
  `poset_n5_a`, simple injective `4`, as the exact representation-directed
  control and the five negative coefficients above.
- Add the eighteen-source bounded verification scope and the fact that an
  existential nonnegative source survives on all eleven fixed acyclic
  controls only as `verified-computationally`, not as a conjectural theorem.
- Record the unit-row/simple-injective/sink-layer lemma as `proved/agent` if
  useful for future layer filtrations.
- Keep graded OP and weak OP open.
